# ECG 專案助理上架 Teams：每人獨立對話部署紀錄

> 適用版本：OpenClaw 2026.11.13
> 部署日期：2026-12-14
> 狀態：**開發測試中**。ECG 專案助理已經可以在 Teams 私聊使用，回覆會以 Adaptive Card 顯示，有真正的表格和產品照片。
> 尚未完成的項目：兩個帳號的暗號測試、開放給全公司、換成 IT 提供的正式網址（見第 6 節）。
> 建立第二個 Bot 的操作步驟與疑難排解，見 [ecg-kb-teams-bot-sop.md](ecg-kb-teams-bot-sop.md)。

## 1. 目標與決策

**目標**：讓全公司的人都能在 Teams 上私聊 ECG 專案助理（agent id `ecg-kb`），詢問產品細節。每個人看到的對話和歷史紀錄都是獨立的。

| 項目 | 決定 | 理由 |
|---|---|---|
| 使用對象 | 全公司 | 新 Bot 帳號設 `dmPolicy: "open"` 加 `allowFrom: ["*"]` |
| 長期記憶 | **方案 A：不寫入共用記憶** | 產品知識來自唯讀知識庫，個人記憶只靠各自的對話歷史 |
| Teams Bot | **方案 3：另外建立第二個 Bot** | 現有 Bot（`msteams:default`）繼續給產品小幫手（`product-watch`）用 |
| 對外入口 | 先用 devtunnel 開發測試 | 等 IT 提供正式 HTTPS 網址後再替換 |
| 回覆呈現 | Adaptive Card | Teams 的文字訊息不支援表格，條列也常被擠成一段 |

## 2. 「每人獨立」怎麼做到

隔離分成三層，OpenClaw 各層的行為不同：

| 層級 | OpenClaw 預設 | 本案做法 |
|---|---|---|
| ① 畫面 | Teams 1 對 1 私聊本來就只有本人看得到 | Bot manifest 只開 `personal` scope，`groupPolicy: "disabled"`，不在群組或頻道回應 |
| ② 對話歷史（session） | `dmScope: "main"`：**所有人的私聊共用同一個 session** | 改成 `dmScope: "per-channel-peer"`，每個人一個 session |
| ③ 長期記憶（`MEMORY.md`、`memory/*.md`） | 以 agent workspace 為單位，**所有使用者共用** | `ecg-kb` 已禁用 `write`、`edit`、`apply_patch`，無法寫入記憶 |

- 每個人的 session key 是 `agent:ecg-kb:msteams:direct:<使用者 AAD ID>`（已在實際對話中確認）。
- 使用者可以輸入 `/new` 或 `/reset` 自行清除對話；閒置 7 天也會自動重新開始。

> ⚠️ 官方文件提醒：session 隔離是「對話情境的邊界」，**不是安全邊界**。如果使用者之間需要互相防範，要依信任邊界拆成不同的 Gateway。
> 對話紀錄存放在主機上，管理者看得到。ECG 專案助理會在第一次對話時告知使用者。

**對話紀錄放在哪、怎麼看（需登入主機的 `advantech` 帳號）：**

| 方式 | 做法 | 看得到什麼 |
|---|---|---|
| 儲存位置 | `~/.openclaw/agents/ecg-kb/agent/openclaw-agent.sqlite`（權限 600） | 所有 session 和完整逐字紀錄（`transcript_events` 等資料表） |
| 列出誰用過 | `openclaw sessions --agent ecg-kb`（加 `--json` 可看 `createdActor.label` 的 Teams 名字） | 每個使用者一筆 session、最後活動時間 |
| 看對話內容 | `openclaw dashboard`，開啟 Control UI → Sessions，點選 session | 雙方的完整對話 |
| 看執行過程 | `openclaw sessions tail --agent ecg-kb --session-key <key>` | 只有執行事件（模型呼叫、結束），沒有對話文字 |

另外，對話也存在 Teams 端（使用者自己的聊天視窗，以及公司 M365 的保留/eDiscovery，由 IT 管理）。

## 3. 架構

```
Teams 使用者（私聊）
   │
   ▼
Azure Bot（Single Tenant）── messaging endpoint ──►  devtunnel（之後換成 IT 提供的正式網址）
                                                       https://t52mfsmk-18790.jpe1.devtunnels.ms
                                                              │
                                                              ▼
                                       openclaw-teams-proxy.service（127.0.0.1:18790）
                                       只放行 POST /api/messages、/api/messages/ecg-kb
                                                              │
                                                              ▼
                                          OpenClaw Gateway（127.0.0.1:18789）
                    ┌─────────────────────────────────────────┴─────────────────────────┐
     /api/messages → msteams:default                        /api/messages/ecg-kb → msteams:ecg-kb
                   → product-watch（產品小幫手）                                   → ecg-kb（ECG 專案助理）
                     dmPolicy: pairing                                               dmPolicy: open
                                                                                     │
                                                         回覆送出前：ecg-teams-render 外掛
                                                         Markdown → Adaptive Card（表格、圖片）
```

- 兩個 Bot 共用同一個 Gateway port，靠 **不同的 webhook 路徑** 區分。
- 一個 Bot 帳號只能綁一個 agent。

| 項目 | 值 |
|---|---|
| ECG Bot 的 Entra App ID | `21948923-bca4-43b0-9234-b2e8df445e2a` |
| Teams App ID（安裝包） | `1435871b-e8aa-4623-b611-afd9e11ccd1c`（存在 `ecg-kb-tools/teams-app/teams_app_id.txt`） |
| 憑證 | `~/.openclaw/.env`（權限 600）：`ECG_TEAMS_APP_ID`、`ECG_TEAMS_APP_PASSWORD`；tenant 沿用 `MSTEAMS_TENANT_ID` |

## 4. 目前的設定

### 4.1 `~/.openclaw/openclaw.json`

```json5
"session": {
  "dmScope": "per-channel-peer",                         // 全域：產品小幫手也一起套用
  "reset": { "mode": "idle", "idleMinutes": 10080 }
},
"agents": { "defaults": {
  "blockStreamingBreak": "message_end"                   // 一則回覆一次送出；只影響有開區塊傳送的通道（目前只有 msteams:ecg-kb）
}},
"channels": { "msteams": { "accounts": { "ecg-kb": {
  "appId": "${ECG_TEAMS_APP_ID}",
  "appPassword": "${ECG_TEAMS_APP_PASSWORD}",
  "tenantId": "${MSTEAMS_TENANT_ID}",                    // 一定要寫，否則狀態是 not configured
  "webhook": { "path": "/api/messages/ecg-kb" },
  "dmPolicy": "open",
  "allowFrom": ["*"],
  "groupPolicy": "disabled",
  "promptStarters": [                                    // 歡迎卡片上的建議問題
    "AIMB-588 的主要規格是什麼？",
    "比較 AIMB-279 和 AIMB-219 的規格",
    "SOM-6886 有 EOL 或 PCN 通知嗎？",
    "ARK-2252 的產品路線與替代型號",
    "最近有哪些 NPI 新品與 MP 時程？",
    "AIMB 產品線的 PM 窗口是誰？"
  ],
  "streaming": { "mode": "off", "block": { "enabled": true } },  // 答案寫完先送出（見 5.2）
  "markdown": { "tables": "bullets" }                    // 備援：沒轉成卡片時，表格改成條列
}}}},
"bindings": [
  { "agentId": "product-watch", "match": { "channel": "msteams", "accountId": "default" } },
  { "agentId": "ecg-kb",        "match": { "channel": "msteams", "accountId": "ecg-kb" } }
],
"plugins": {
  "load": { "paths": [ "...", "/home/advantech/.openclaw/plugins-local/ecg-teams-render" ] },
  "entries": { "ecg-teams-render": { "enabled": true } }
}
```

### 4.2 Proxy

`~/.config/systemd/user/openclaw-teams-proxy.service`：

```
Environment=PW_PROXY_PATHS=/api/messages,/api/messages/ecg-kb
```

### 4.3 ECG 專案助理的行為（`~/.openclaw/workspace-ecg-kb/AGENTS.md`）

| 規則 | 內容 |
|---|---|
| 使用情境 | 直接回答 Teams 私聊的同仁；也可以被主 agent 當成 sub-agent 呼叫 |
| 第一次對話 | 說明只回答 ECG 產品知識、對話紀錄會存在主機上、輸入 `/new` 可以清除對話 |
| 不寫思考過程 | 不寫「The user is asking…」「讓我查詢…」這類內容，只寫給使用者看的繁體中文 |
| 完成檢查 | 收到「Continue unfinished work…」系統訊息時只回 `NO_REPLY`（原因見 5.2） |
| 寫法 | 不用「結論：」「總結建議」這類 AI 套話；用 `###` 小標題分段；屬性用「**屬性**：內容」條列；兩個以上型號比較用 Markdown 表格 |
| 出處 | 一定要有行號，但集中放在最後一行「資料來源」，不夾在每一句話裡 |
| 產品照片 | 用 `![型號](網址)` 單獨一行放在最前面；簡報投影片只放連結 |
| 唯讀 | tools 繼續禁用 `write`、`edit`、`apply_patch`（方案 A） |

### 4.4 Teams 回覆轉成 Adaptive Card

| 元件 | 位置 | 作用 |
|---|---|---|
| 本機外掛 `ecg-teams-render` | `~/.openclaw/plugins-local/ecg-teams-render/`（`index.ts`、`render.mjs`） | 透過 `reply_payload_sending` hook，只處理 `agent:ecg-kb:msteams:*` 的回覆，把標題、條列、表格、圖片轉成 presentation。`NO_REPLY` 和附件不處理；卡片超過約 24KB 就保留原本的文字 |
| msteams 外掛修補 v3 | [ecg-kb-tools/teams-app/patch_msteams_tables.py](ecg-kb-tools/teams-app/patch_msteams_tables.py) | 原版的卡片轉換器沒有實作表格。修補後：表格轉成 Adaptive Card 1.5 的 `Table`；內容剛好是 `![說明](https://…)` 的區塊轉成 `Image`（`size: "Auto"`）；卡片寬度設成全寬 |

> ⚠️ **`openclaw update` 或重新安裝 msteams 外掛之後，修補會被覆蓋。** 覆蓋後表格會退回成條列文字，照片也不會顯示，但不會出錯。更新後請執行：
> ```bash
> python3 -I ~/workspace/advantech-project-update-3/ecg-kb-tools/teams-app/patch_msteams_tables.py --check
> python3 -I ~/workspace/advantech-project-update-3/ecg-kb-tools/teams-app/patch_msteams_tables.py
> openclaw gateway restart
> ```
> 如果腳本回報「外掛程式碼和預期不同」，代表新版外掛的結構改了，要重新檢查修補方式；這時腳本不會修改任何檔案。

### 4.5 Teams App 安裝包

- 產生方式：`python3 -I ecg-kb-tools/teams-app/build_teams_package.py 21948923-bca4-43b0-9234-b2e8df445e2a`
- 輸出：`ecg-kb-tools/teams-app/ecg-kb-teams-app.zip`。目前版本是 1.0.2，每次重新打包會自動 +1。
- 內容：只開放 `personal` scope；`commandLists` 裡放了和 `promptStarters` 相同的 6 個建議問題，給指令選單和手機版使用。
- 圖示目前沿用產品小幫手的 `color.png`（192×192）和 `outline.png`（32×32），可以直接替換。

## 5. 部署過程中遇到的問題

| # | 問題 | 原因 | 處理方式 |
|---|---|---|---|
| 5.1 | `teams app create` 失敗：`Failed to create AAD app: 403` | Teams CLI 建立 Entra App 時被租戶的權限設定擋下 | 改用和第一個 Bot 相同的方式：在 Entra 手動註冊 App，再建立 Azure Bot（見 SOP 第 1、2 步） |
| 5.2 | 比較表沒出現，Teams 反而收到一段英文推理 | OpenClaw 內建的完成檢查（`openclaw.plan-completion-check`）在「這輪有用工具，而且回覆還沒送出」時會追加一則提示；串流關閉時 Teams 只送最後一段文字，正確答案被蓋掉。這個檢查沒有設定可以關閉 | 開啟區塊傳送，讓答案先送出；`AGENTS.md` 規定收到檢查訊息只回 `NO_REPLY`。如果規定成「再輸出一次答案」，使用者會收到兩份 |
| 5.3 | 新帳號狀態是 `not configured` | 新帳號的 `tenantId` 只會從根層設定繼承，但根層設定沒有寫；現有 Bot 的 tenant 是從環境變數讀的，而環境變數只給 default 帳號用 | 在帳號裡寫明 `"tenantId": "${MSTEAMS_TENANT_ID}"` |
| 5.4 | 歡迎卡片的建議問題是英文預設值 | 卡片是 OpenClaw msteams 外掛送的，沒設定時使用預設的三個英文問題 | 設定 `accounts.ecg-kb.promptStarters`。卡片只在第一次加入時送出，已安裝的人要移除再重新加入才看得到 |
| 5.5 | 表格變成等寬字區塊、條列被擠成一段 | Teams 的文字訊息不支援表格；msteams 外掛的卡片轉換器也沒實作表格 | 用 `ecg-teams-render` 外掛轉成卡片，再修補 msteams 外掛（見 4.4） |
| 5.6 | 回答太像 AI 報告（「結論：」「總結建議」、出處夾在每一句） | 原本的回答規則要求「先給結論」、每個事實都附出處 | 改寫 `AGENTS.md` 的回答規則（見 4.3） |
| 5.7 | 產品照片顯示得太小 | 修補 v2 把圖片設成 `size: "Large"`，在 Teams 裡是固定的小尺寸 | 修補 v3 改成 `size: "Auto"`：以原尺寸顯示，超過卡片寬度時自動縮小 |
| 5.8 | log 不斷出現 memory embeddings 重試警告 | 設定的 OpenAI 帳號已經失效（`429 billing_not_active`），所有 agent 都受影響 | **尚未處理**。目前記憶搜尋只用關鍵字比對，還可以運作。可以考慮設定 `memory.search.provider: "none"` |

## 6. 待辦

### 6.1 暗號測試（需要兩個 Teams 帳號）

1. 同事先安裝 `ecg-kb-teams-app.zip`：在 Teams 依序點 **Apps → Manage your apps → Upload an app → Upload a custom app**。
2. A 輸入 `/new`，然後說一個不可能猜到的暗號，例如「請記住這個專案代號：藍色鳳梨 7742」。再問「我剛剛說的專案代號是什麼？」，確認 Bot 記得。
3. B 在自己的私聊問「有人跟你說過專案代號嗎？」。**通過標準**：B 得到的回答是不知道，而且完全沒有出現暗號。
4. A、B 角色對調，再測一次。
5. 主機端執行 `openclaw sessions --agent ecg-kb`，確認有兩個不同的 `agent:ecg-kb:msteams:direct:<ID>`。
6. 確認產品小幫手照常回覆，並執行 `openclaw security audit` 和 `openclaw doctor`。

### 6.2 開放給全公司（需要 Teams 管理員）

1. 到 Teams Admin Center → **Teams apps → Manage apps**，上傳 `ecg-kb-teams-app.zip`，並把狀態設成 Allowed。
2. 視需要用 **Setup policies**，替所有人預先安裝或釘選這個 App。

### 6.3 換成正式網址（等 IT）

1. IT 提供固定的 HTTPS 網址，例如公司網域的反向代理，轉發到本機的 `127.0.0.1:18790`。
2. 兩個 Azure Bot 的 messaging endpoint 都改成新網址：`https://<正式網域>/api/messages` 和 `https://<正式網域>/api/messages/ecg-kb`。
3. 停用 devtunnel。**OpenClaw、proxy、安裝包都不用改。**

> 在那之前，devtunnel 必須一直開著：`devtunnel host advantech-pw-bot-1211.jpe1`。終端機一關就會斷線，建議用 `tmux` 或改成 systemd 服務。devtunnel 是匿名存取，30 天就過期。

### 6.4 其他

- Client secret 到期前要更換：在 Entra 建新的 secret，更新 `.env`，執行 `openclaw gateway restart`，再刪掉舊的 secret。
- 知識庫原文有筆誤，例如 08 檔 L2651 的「運運等級」，下次更新知識庫時一起修正。
- 決定是否處理 5.8 的 embeddings 警告。
- 主機端測試留下 `agent:ecg-kb:test-ark2252`、`agent:ecg-kb:test-ark2252-v2` 兩個 session，可以清掉。

## 7. 回滾

所有修改前都有備份。設定檔的備份放在 `~/.openclaw/`，依時間順序：

| 備份檔 | 修改前的狀態 |
|---|---|
| `openclaw.json.bak-before-dmscope-20261214-161548` | 還沒有每人獨立 session |
| `openclaw.json.bak-before-ecg-teams-20261214-164817` | 還沒有 ECG 的 Teams 帳號 |
| `openclaw.json.bak-before-ecg-starters-20261214-165921` | 還沒設定建議問題 |
| `openclaw.json.bak-before-ecg-block-20261214-170830` | 還沒開區塊傳送 |
| `openclaw.json.bak-before-ecg-tables-20261214-172219` | 還沒設定表格備援 |
| `openclaw.json.bak-before-ecg-render-20261214-173436` | 還沒載入卡片外掛 |

還原設定檔：

```bash
openclaw gateway stop --force
cp ~/.openclaw/<備份檔> ~/.openclaw/openclaw.json
openclaw gateway start
```

其他元件：

| 元件 | 怎麼還原 |
|---|---|
| `AGENTS.md` | `~/.openclaw/workspace-ecg-kb/` 下有三個備份：`AGENTS.md.bak-before-teams-*`、`AGENTS.md.bak-before-teams-format-*`、`AGENTS.md.bak-before-card-style-*` |
| msteams 外掛修補 | `python3 -I ecg-kb-tools/teams-app/patch_msteams_tables.py --revert`，再重啟 Gateway |
| 卡片外掛 | 從 `plugins.load.paths` 和 `plugins.entries` 移除 `ecg-teams-render`，再重啟 Gateway |
| Proxy 路徑 | 把 `PW_PROXY_PATHS` 改回 `/api/messages`，執行 `systemctl --user daemon-reload` 和 `systemctl --user restart openclaw-teams-proxy` |
| 整個 ECG Bot | 刪掉 `channels.msteams.accounts.ecg-kb` 和對應的 binding，重啟 Gateway；不再使用的話，到 Azure 刪除 Azure Bot、到 Entra 刪除 App registration |

## 8. 參考資料

- [Session 與 dmScope](https://docs.openclaw.ai/concepts/session)
- [Session 設定](https://docs.openclaw.ai/gateway/config-agents/sessions.md)
- [Memory](https://docs.openclaw.ai/concepts/memory)、[Memory provenance](https://docs.openclaw.ai/concepts/memory-provenance)
- [Access control](https://docs.openclaw.ai/gateway/security/access-control.md)
- [MS Teams 設定（含多帳號）](https://docs.openclaw.ai/channels/msteams/configuration)、[Setup](https://docs.openclaw.ai/channels/msteams/setup)、[Messaging](https://docs.openclaw.ai/channels/msteams/messaging)、[Access control](https://docs.openclaw.ai/channels/msteams/access-control)
- [Multi-agent 路由](https://docs.openclaw.ai/concepts/multi-agent)
- [Teams bot 訊息格式（Microsoft Learn）](https://learn.microsoft.com/en-us/microsoftteams/platform/bots/how-to/format-your-bot-messages)
- OpenClaw 本機文件：`/usr/lib/node_modules/openclaw/docs/concepts/streaming.md`、`plugins/message-presentation.md`、`plugins/hooks/messages.md`
