# ECG 專案助理：建立第二個 Teams Bot 操作 SOP

> 適用情境：Teams CLI 的 `teams app create` 失敗，出現 `Failed to create AAD app: 403 Forbidden`，改用 Azure Portal 手動建立。
> 做法和第一個 Bot（產品小幫手）相同：**Entra App registration → Azure Bot 資源 → Teams App 安裝包**。
> 整體進度與背景請看 [ecg-kb-teams-deployment.md](ecg-kb-teams-deployment.md)。

## 0. 事前準備

| 項目 | 值 |
|---|---|
| Bot 名稱 | ECG 專案助理 |
| Messaging endpoint（開發測試） | `https://t52mfsmk-18790.jpe1.devtunnels.ms/api/messages/ecg-kb` |
| 參考對象：現有 Bot 的 Entra App ID | `65303d56-6dc7-4a96-b31b-ac8ecc67e14e`（產品小幫手） |
| 安裝包工具 | [ecg-kb-tools/teams-app/build_teams_package.py](ecg-kb-tools/teams-app/build_teams_package.py) |

確認 devtunnel 正在運作。Host connections 要是 1，如果是 0，執行 `devtunnel host advantech-pw-bot-1211.jpe1`，並讓它保持開啟。

```bash
devtunnel show advantech-pw-bot-1211.jpe1 | grep "Host connections"
```

> 💡 先在 Azure Portal 上方的搜尋列輸入 `65303d56`，找到產品小幫手的 Azure Bot。記下它用的 **Subscription** 和 **Resource group**，新 Bot 放在同一個地方，之後比較好管理。

---

## 1. 建立 Entra App registration

1. 打開 <https://entra.microsoft.com>（或 Azure Portal → **Microsoft Entra ID**）。
2. 依序點 **Entra ID → App registrations → New registration**。
3. 填寫：
   - **Name**：`ECG 專案助理 Bot`
   - **Supported account types**：**Single tenant only**（只限公司租戶）
   - **Redirect URI**：不用填
4. 按 **Register**。
5. 在 **Overview** 頁複製兩個值：
   - **Application (client) ID**：就是下面的 `<APP_ID>`
   - **Directory (tenant) ID**：應該跟現有 Bot 相同
6. 左側選單點 **Certificates & secrets → Client secrets → New client secret**：
   - **Description**：`openclaw-ecg-kb`
   - **Expires**：依公司規定，例如 12 個月。**到期前要記得更換**，建議在行事曆設提醒。
   - 按 **Add**，然後**立刻複製 Value 欄位**。離開這個頁面之後就再也看不到了。注意要複製的是 Value，不是 Secret ID。
7. 把憑證寫進主機的 `~/.openclaw/.env`。**請直接編輯檔案，不要貼到聊天、文件或 Teams 裡：**

   ```bash
   nano ~/.openclaw/.env
   ```

   在檔案最後加上：

   ```
   ECG_TEAMS_APP_ID=<APP_ID>
   ECG_TEAMS_APP_PASSWORD=<Client secret 的 Value>
   ```

   ```bash
   chmod 600 ~/.openclaw/.env
   ```

> ❗ 如果在 **New registration** 這一步也被擋下來，代表你的帳號沒有註冊應用程式的權限。這時要請 IT 指派 **Application Developer** 角色，或請 IT 代為建立。
> 另一個做法：直接到第 2 步，把 Creation type 選成 **Create new Microsoft App ID**，讓 Azure Bot 自動建立 App。建好之後，到 Azure Bot 的 **Configuration → Manage Password** 產生 secret。

---

## 2. 建立 Azure Bot 資源

1. 打開 Azure Portal（<https://portal.azure.com>），依序點 **Create a resource**，搜尋 `Azure Bot`，再按 **Create**。
2. 填寫：

   | 欄位 | 值 |
   |---|---|
   | **Bot handle** | `ecg-kb-bot`（全域唯一，不能重複時自行加尾碼） |
   | **Subscription / Resource group** | 跟產品小幫手相同 |
   | **Data residency / Region** | 跟產品小幫手相同 |
   | **Pricing tier** | **Free（F0）**。點 Change plan 切換 |
   | **Type of App** | **Single Tenant** |
   | **Creation type** | **Use existing app registration** |
   | **App ID** | 第 1 步的 `<APP_ID>` |
   | **App tenant ID** | 第 1 步的 Directory (tenant) ID |

3. 依序按 **Review + create → Create**，等部署完成後按 **Go to resource**。
4. **設定 Messaging endpoint**：
   1. 左側點 **Settings → Configuration**。
   2. 在 **Messaging endpoint** 填 `https://t52mfsmk-18790.jpe1.devtunnels.ms/api/messages/ecg-kb`。
   3. 按 **Apply**。
5. **開啟 Teams 通道**：
   1. 左側點 **Settings → Channels**。
   2. 點 **Microsoft Teams**，接受服務條款。
   3. 選 **Microsoft Teams Commercial**，按 **Apply**。
   4. 回到 Channels 頁面，確認 Microsoft Teams 的狀態是 **Healthy**。

---

## 3. 設定 OpenClaw

> 這一步可以請 Claude Code 代為執行，只要告訴它「App ID 和 secret 已經寫進 .env」就好。下面是手動操作的步驟。

照 [openclaw-new-agent-sop.md](openclaw-new-agent-sop.md) 的方式進行：

```bash
cp ~/.openclaw/openclaw.json ~/.openclaw/openclaw.json.bak-before-ecg-teams-$(date +%Y%m%d-%H%M%S)
openclaw gateway stop --force
```

在 `~/.openclaw/openclaw.json` 加入以下兩段：

```json5
// 加在 channels.msteams 底下
"accounts": {
  "ecg-kb": {
    "appId": "${ECG_TEAMS_APP_ID}",
    "appPassword": "${ECG_TEAMS_APP_PASSWORD}",
    "tenantId": "${MSTEAMS_TENANT_ID}",   // 一定要寫：根層設定檔沒有 tenantId，沒寫就沒有值可繼承
    "webhook": { "path": "/api/messages/ecg-kb" },
    "dmPolicy": "open",
    "allowFrom": ["*"],
    "groupPolicy": "disabled"
  }
}

// bindings 陣列再加一筆
{ "agentId": "ecg-kb", "match": { "channel": "msteams", "accountId": "ecg-kb" } }
```

```bash
openclaw config validate
openclaw gateway start
openclaw channels status --probe      # default 和 ecg-kb 兩個帳號都要顯示 works
openclaw agents list --bindings       # 確認 ecg-kb 綁到 msteams:ecg-kb
```

> ⚠️ 確認 `channels.msteams` 的根層**沒有**另外寫 `appId`。現有 Bot 用的是 `.env` 裡的 `MSTEAMS_*` 變數，這組變數只給 default 帳號用，不要混用。

---

## 4. 產生 Teams App 安裝包

```bash
cd ~/workspace/advantech-project-update-3/ecg-kb-tools/teams-app
python3 -I build_teams_package.py <APP_ID>
```

- 會產生 `ecg-kb-teams-app.zip`，裡面有 manifest.json、color.png、outline.png。
- manifest 的 `bots[].botId` 是 `<APP_ID>`，scope 只有 `personal`，所以只能私聊。
- 第一次執行時會產生 Teams App ID，存在 `teams_app_id.txt`。**這個檔案不要刪**，之後更新時要沿用同一個 ID。
- 圖示目前沿用產品小幫手的。要換的話，直接替換 `color.png`（192×192）和 `outline.png`（32×32），然後重新打包。

### 4.1 歡迎卡片與建議問題

使用者第一次加入 Bot 時，看到的「Hi! I'm …」卡片是 **OpenClaw 的 msteams plugin 送出的**，不是 Teams 內建的。

| 卡片上的內容 | 從哪裡來 | 怎麼改 |
|---|---|---|
| 建議問題按鈕 | `channels.msteams.accounts.ecg-kb.promptStarters`（字串陣列）。沒設定時會用英文預設值：What can you do? 等三個 | 修改 `openclaw.json`，然後重啟 Gateway。按下按鈕會直接把按鈕文字當成訊息送出，所以要寫成完整的問句 |
| 「Hi! I'm ecg-kb-bot.」裡的名稱 | Azure Bot 的顯示名稱 | 到 Azure Portal → 這個 Azure Bot → **Settings → Bot profile → Display name**，改成 `ECG 專案助理` |
| 「I can help you with questions…」說明文字 | 寫死在 plugin 程式裡 | 無法透過設定修改。可以用 `"welcomeCard": false` 整張關掉 |

另外，Teams App manifest 的 `bots[].commandLists` 也放了同樣的問題，用於指令選單和行動裝置，由 `build_teams_package.py` 產生。這兩份內容要保持一致。

> 卡片只在 Bot **第一次加入對話**時送出。已經安裝的人要看到新卡片，必須先移除 App 再重新加入。

### 4.2 回覆改用 Adaptive Card（真正的表格、正常換行）

Teams 的一般文字訊息不支援表格，條列也常被擠成一段。所以 ECG 專案助理的回覆會在送出前轉成 Adaptive Card。做法分成兩部分：

| 元件 | 位置 | 作用 |
|---|---|---|
| 本機外掛 `ecg-teams-render` | `~/.openclaw/plugins-local/ecg-teams-render/`（`index.ts` 與 `render.mjs`） | 透過 `reply_payload_sending` hook，只處理 `agent:ecg-kb:msteams:*` 的回覆，把 Markdown 的標題、條列、表格轉成 presentation。`NO_REPLY`、附件不處理；卡片超過約 24KB 就保留原本的文字 |
| msteams 外掛修補（v3） | [ecg-kb-tools/teams-app/patch_msteams_tables.py](ecg-kb-tools/teams-app/patch_msteams_tables.py) | 原版 msteams 外掛的卡片轉換器沒有實作表格。修補後會把表格轉成 Adaptive Card 1.5 的 `Table`；內容剛好是 `![說明](https://…)` 的區塊會轉成 `Image`（`size: "Auto"`，以原尺寸顯示，最寬到卡片寬度；設成 `Large` 在 Teams 反而很小），用來顯示產品照片；卡片寬度設成全寬。偵測到舊版修補時，腳本會先從備份還原，再套用新版 |

相關設定：
- `plugins.load.paths` 加入外掛路徑，並設定 `plugins.entries.ecg-teams-render.enabled: true`。
- `agents.defaults.blockStreamingBreak: "message_end"`：一則回覆只送一張卡片，不會從中間切開。這個設定只對有開區塊傳送的通道有作用，目前只有 `msteams:ecg-kb`。

> ⚠️ **`openclaw update` 或重新安裝 msteams 外掛之後，修補會被覆蓋。** 覆蓋後表格會退回成條列文字，不會出錯，但不再是表格。更新後請執行：
> ```bash
> python3 -I ~/workspace/advantech-project-update-3/ecg-kb-tools/teams-app/patch_msteams_tables.py --check
> python3 -I ~/workspace/advantech-project-update-3/ecg-kb-tools/teams-app/patch_msteams_tables.py
> openclaw gateway restart
> ```
> 如果腳本回報「外掛程式碼和預期不同」，代表新版外掛的結構改了，要重新檢查修補方式，腳本不會修改任何檔案。
> 還原：先執行 `patch_msteams_tables.py --revert`，再從 `plugins.load.paths` 和 `plugins.entries` 移除 `ecg-teams-render`，然後重啟 Gateway。

---

## 5. 上傳到 Teams 並測試

1. 在 Teams 依序點 **Apps → Manage your apps → Upload an app → Upload a custom app**，選擇 `ecg-kb-teams-app.zip`，按 **Add**。
   - 另一個方式：到 Teams Developer Portal（<https://dev.teams.microsoft.com>），點 **Apps → Import app**。
2. 開啟和「ECG 專案助理」的私聊，問一個產品問題，例如「AIMB-292 的規格」，確認它會回答並附上出處。
3. **暗號測試**：
   1. 請一位同事上傳同一個安裝包，或等第 6 步開放給全公司後再測。
   2. 你在自己的私聊說一個暗號。
   3. 同事在他的私聊問 Bot 有沒有聽過，應該問不到。
4. 執行 `openclaw sessions`，確認出現兩個不同的 `agent:ecg-kb:msteams:direct:<ID>`。
5. 確認產品小幫手仍然正常回覆。

---

## 6. 開放給全公司（需要 Teams 管理員）

1. 請 Teams 管理員到 **Teams Admin Center → Teams apps → Manage apps**，上傳 `ecg-kb-teams-app.zip`，並把狀態設為 **Allowed**。
2. 視需要用 **Setup policies**，替所有人預先安裝或釘選這個 App。
3. 之後更新版本：重新執行 `build_teams_package.py`，版本號會自動 +1，再到 **Manage apps → 找到這個 App → Upload new version** 上傳。

---

## 7. 換成正式網址（等 IT）

IT 提供固定的 HTTPS 網址之後，只要做兩件事：
1. Azure Bot → **Configuration → Messaging endpoint**，改成 `https://<正式網域>/api/messages/ecg-kb`。產品小幫手的 Azure Bot 也要一起改成 `/api/messages`。
2. 停用 devtunnel。

OpenClaw、proxy、Teams App 安裝包都**不用改**。

---

## 疑難排解

| 現象 | 可能原因與處理 |
|---|---|
| `channels status` 顯示 `ecg-kb: enabled, not configured, stopped` | 帳號缺少 `tenantId`。現有 Bot 的 tenantId 來自環境變數，而這組變數只給 default 帳號用，所以新帳號沒有值可繼承。加上 `"tenantId": "${MSTEAMS_TENANT_ID}"` 後重啟 |
| 答案沒有出現，Teams 反而收到一段英文推理（「The user's message is simply "Continue unfinished work…"」） | OpenClaw 的完成檢查（`openclaw.plan-completion-check`）會在「這輪有用工具，而且回覆還沒送出」時追加一則提示。串流關閉時 Teams 只送最後一段文字，正確答案就被蓋掉了。解法：在 `accounts.ecg-kb` 設定 `"streaming": { "mode": "off", "block": { "enabled": true } }`，讓答案寫完就先送出。注意：開了區塊傳送之後，檢查**還是會觸發**，因為區塊傳送不算「已送出」。所以 `AGENTS.md` 要規定：收到檢查訊息時整則只回 `NO_REPLY`。如果改成「再輸出一次答案」，使用者會收到兩份。另外也要規定不寫思考過程、呼叫工具前不寫過場句 |
| 比較表在 Teams 變成等寬字的程式碼區塊 | Teams 的文字訊息不支援表格，OpenClaw 預設把表格轉成 `code`。msteams 外掛不支援原生表格，設成 `block` 也會退回 `code`。解法：在 `AGENTS.md` 規定不用 Markdown 表格，改用「粗體小標＋每個型號一行」的分項對照格式；另外在 `accounts.ecg-kb` 設定 `"markdown": { "tables": "bullets" }` 當備援 |
| Entra **New registration** 出現 403 或無權限 | 帳號不能註冊應用程式，請 IT 指派 Application Developer 角色，或請 IT 代為建立 |
| Teams 傳訊息之後，Bot 完全沒反應 | 依序檢查：① `devtunnel show` 的 Host connections 是不是 1；② `journalctl --user -u openclaw-teams-proxy -n 20`，看 proxy 有沒有收到請求；③ `openclaw channels status --probe` |
| proxy log 出現 404 或被拒絕 | 確認 `PW_PROXY_PATHS` 有包含 `/api/messages/ecg-kb`，路徑大小寫也要完全一致 |
| Gateway log 出現 401 或認證錯誤 | `.env` 的 App ID 或 secret 有錯（常見錯誤是複製成 Secret ID），或 secret 已經過期；也可能是 Azure Bot 的 Type of App 沒選 Single Tenant |
| 上傳安裝包失敗 | 確認 zip 裡的三個檔案都在根目錄；同一個 Teams App ID 已經上傳過的話，改用「更新」 |
| 回覆的是產品小幫手，不是 ECG 專案助理 | 執行 `openclaw agents bindings`，檢查 `msteams:ecg-kb` 是不是綁到 `ecg-kb` |
| Client secret 快到期 | 在 Entra 建一個新的 secret，更新 `.env`，執行 `openclaw gateway restart`，最後刪掉舊的 secret |
