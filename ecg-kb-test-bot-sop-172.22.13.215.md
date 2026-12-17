# ECG 專案助理測試 Bot（ecg-kb-test）：172.22.13.215 設定與啟動

在舊機器 `172.22.13.215` 上建立一個測試用的 Azure Bot 與 Teams App。正式版跑在 `172.22.12.186`，本文所有步驟都不會動到它。

## 架構

```
Teams App「ECG 助理 測試」（新）
   └─► Azure Bot ecg-kb-bot-test（新）
         └─► devtunnel advantech-pw-bot-1211（沿用）  https://t52mfsmk-18790.jpe1.devtunnels.ms
               └─► openclaw-teams-proxy :18790（沿用，加一條路徑）
                     └─► OpenClaw 帳號 msteams:ecg-kb-test（新）
                           └─► agent ecg-kb（沿用，含 workspace-ecg-kb）
```

| 項目 | 正式版（172.22.12.186） | 測試版（172.22.13.215） |
|---|---|---|
| Azure Bot | `ecg-kb-bot` | `ecg-kb-bot-test` |
| Entra App ID | `21948923-…` | 新建 |
| OpenClaw 帳號 | `msteams:ecg-kb` | `msteams:ecg-kb-test` |
| Webhook 路徑 | `/api/messages/ecg-kb` | `/api/messages/ecg-kb-test` |
| devtunnel | `ecg-kb-bot`（`85tg6prj`） | `advantech-pw-bot-1211`（`t52mfsmk`） |

> ⚠️ 這台的 `msteams:ecg-kb` 帳號要**維持 disabled**，它是正式版的憑證。

---

## A. 第一次設定（只做一次）

### A1. Entra App registration

1. <https://entra.microsoft.com> → **App registrations → New registration**
2. Name：`ECG 專案助理 Bot (Test)`，Account types：**Single tenant**
3. 記下 **Application (client) ID**（下面的 `<TEST_APP_ID>`）
4. **Certificates & secrets → New client secret**，複製 **Value**（不是 Secret ID，只顯示一次）

### A2. Azure Bot

1. Azure Portal → **Create a resource → Azure Bot**

   | 欄位 | 值 |
   |---|---|
   | Bot handle | `ecg-kb-bot-test` |
   | Pricing tier | Free (F0) |
   | Type of App | **Single Tenant** |
   | Creation type | **Use existing app registration** |
   | App ID / Tenant ID | A1 的 App ID 與 Directory (tenant) ID |

2. **Settings → Configuration → Messaging endpoint** 填入，按 **Apply**：
   ```
   https://t52mfsmk-18790.jpe1.devtunnels.ms/api/messages/ecg-kb-test
   ```
3. **Settings → Channels → Microsoft Teams** → 啟用

> Messaging endpoint 在 **Azure Bot** 資源裡改，App registration 那頁沒有這個欄位。

### A3. 密鑰

```bash
nano ~/.openclaw/.env
```

加兩行（不要加引號）：

```
ECG_TEST_TEAMS_APP_ID=<TEST_APP_ID>
ECG_TEST_TEAMS_APP_PASSWORD=<client secret 的 Value>
```

```bash
chmod 600 ~/.openclaw/.env
```

### A4. proxy 放行測試路徑

```bash
nano ~/.config/systemd/user/openclaw-teams-proxy.service
```

`PW_PROXY_PATHS` 那行改成：

```ini
Environment=PW_PROXY_PATHS=/api/messages,/api/messages/ecg-kb-test
```

### A5. OpenClaw 帳號與 binding

```bash
cp ~/.openclaw/openclaw.json ~/.openclaw/openclaw.json.bak-before-ecg-test
nano ~/.openclaw/openclaw.json
```

在 `channels.msteams.accounts` 裡，`ecg-kb` 的旁邊**新增**一個 `ecg-kb-test` 帳號（注意兩個項目之間的逗號）：

> ⚠️ 不要直接改 `ecg-kb` 帳號。它的 `webhook.path` 要維持 `/api/messages/ecg-kb`、`enabled` 維持 `false`。

```json
"ecg-kb-test": {
  "appId": "${ECG_TEST_TEAMS_APP_ID}",
  "appPassword": "${ECG_TEST_TEAMS_APP_PASSWORD}",
  "tenantId": "${MSTEAMS_TENANT_ID}",
  "webhook": { "path": "/api/messages/ecg-kb-test" },
  "dmPolicy": "open",
  "allowFrom": ["*"],
  "groupPolicy": "disabled",
  "streaming": { "mode": "off", "block": { "enabled": true } },
  "markdown": { "tables": "bullets" }
}
```

`dmPolicy: open` 加 `allowFrom: ["*"]` 表示公司內任何人都能私聊這個 Bot。要讓測試版也有提示問題，可以把 `ecg-kb` 的 `promptStarters` 整段複製過來。

在 `bindings` 陣列加一筆：

```json
{ "agentId": "ecg-kb", "match": { "channel": "msteams", "accountId": "ecg-kb-test" } }
```

```bash
openclaw config validate
```

### A6. 打包測試用 Teams App

**一定要複製一份目錄再打包。** 打包腳本會沿用 `teams_app_id.txt`，在原目錄打包會產生跟正式版同一個 Teams App ID 的安裝包，上傳後可能蓋掉正式 App。

```bash
cd ~/workspace/advantech-project-update-3/ecg-kb-tools
cp -r teams-app teams-app-test
cd teams-app-test
rm -f teams_app_id.txt version.txt ecg-kb-teams-app.zip
sed -i 's/"short": "ECG 專案助理"/"short": "ECG 助理 測試"/; s/ECG 專案助理（產品知識庫問答）/ECG 專案助理（測試用）/' build_teams_package.py
python3 -I build_teams_package.py <TEST_APP_ID> ecg-kb-test-teams-app.zip
```

確認輸出的 Teams App ID **不是** `1435871b-e8aa-4623-b611-afd9e11ccd1c`（那是正式版）。

### A7. 上傳到 Teams

把 zip 下載到自己的電腦，Teams → **Apps → Manage your apps → Upload an app → Upload a custom app**。

要給其他人測試，就把同一個 zip 傳給他們，請他們用同樣方式自己上傳。Bot 已經開放給所有人，裝了就能用。

**不要交給 Teams 管理員上架**，避免跟正式版的「ECG 專案助理」同時出現在公司 App 清單。

---

## B. 啟動

第一次設定完，或之後要把測試環境開起來，照這四步。

```bash
# B1. proxy
systemctl --user daemon-reload
systemctl --user restart openclaw-teams-proxy
systemctl --user is-active openclaw-teams-proxy          # active

# B2. OpenClaw（產品小幫手也在同一個 Gateway，會跟著重啟一下）
openclaw gateway restart

# B3. devtunnel：Host connections 是 1 就不用做事
devtunnel show advantech-pw-bot-1211.jpe1 | grep "Host connections"
#     是 0 才執行下面這行，用 tmux 保持開啟
# tmux new -d -s devtunnel 'devtunnel host advantech-pw-bot-1211.jpe1'

# B4. 檢查帳號
openclaw channels status --probe
```

B4 預期結果：

| 帳號 | 狀態 |
|---|---|
| `default`（產品小幫手） | works |
| `ecg-kb-test` | works |
| `ecg-kb` | **disabled** |

剛重啟時 probe 可能顯示 `still starting`，等一兩分鐘再跑一次。

---

## C. 驗證

1. 測試路徑通到 OpenClaw（帶假 token，預期 `401`，不是 `404`）：
   ```bash
   curl -sS -w ' -> %{http_code}\n' -X POST \
     -H 'Content-Type: application/json' -H 'Authorization: Bearer fake' -d '{}' \
     https://t52mfsmk-18790.jpe1.devtunnels.ms/api/messages/ecg-kb-test
   ```
2. Teams 私聊「ECG 助理 測試」，先傳 `/new`
3. 傳「AIMB-292 的規格」→ Adaptive Card、條列格式、有資料來源
4. 傳「比較 AIMB-279 和 AIMB-219 的規格」→ Adaptive Card 內有**真正的表格**（單一型號本來就是條列，要用比較題測表格）

---

## D. 停用測試 Bot

只關測試帳號，產品小幫手不受影響：

```bash
openclaw config set channels.msteams.accounts.ecg-kb-test.enabled false
openclaw gateway restart
```

要再開：把 `false` 改成 `true`，再 restart。

**不要停 devtunnel 或 proxy**，產品小幫手也走這兩個。

---

## E. 疑難排解

| 現象 | 處理 |
|---|---|
| Teams 完全沒反應 | 依序看：① `devtunnel show advantech-pw-bot-1211.jpe1` 的 Host connections 是 1 ② `journalctl --user -u openclaw-teams-proxy -n 20` 有沒有收到請求 ③ `openclaw channels status --probe` |
| proxy log 顯示 `404 refused` | A4 的路徑沒加，或改完沒 `daemon-reload` + `restart` |
| proxy log 顯示 `-> 404`（沒有 refused） | proxy 有轉過去，但 OpenClaw 沒有聽這個路徑。`probe` 看不到 `ecg-kb-test` 帳號的話，通常是 A5 改到 `ecg-kb` 而不是新增帳號 |
| `ecg-kb-test` 顯示 `not configured` | 帳號裡少了 `tenantId`，或 `.env` 的兩個變數沒寫 |
| 401 / JWT 驗證失敗（從 Teams 傳的訊息） | secret 複製成 Secret ID，或 Azure Bot 的 Type of App 不是 Single Tenant |
| 有收到請求但不回覆 | 確認 `ecg-kb-test` 是 `dmPolicy: "open"`、`allowFrom: ["*"]`；再看 `journalctl --user -u openclaw-gateway -n 50` 有沒有錯誤 |
| 比較題是條列，開頭有 `(table)` | msteams 外掛的表格修補不見了：`python3 -I ~/workspace/advantech-project-update-3/ecg-kb-tools/teams-app/patch_msteams_tables.py`，再 `openclaw gateway restart` |
| devtunnel 找不到或連不上 | tunnel 30 天會過期，或登入過期：`devtunnel user show` 檢查，必要時 `devtunnel user login -d` |

---

## 注意

- 這台的知識庫停在搬遷當天，自動更新已經搬到 172.22.12.186。
- 在這台改 `AGENTS.md` 或知識庫不會影響正式版；測好要自己搬到 172.22.12.186。
