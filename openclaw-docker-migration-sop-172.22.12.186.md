# 只搬 ECG 專案助理到 172.22.12.186 SOP

> 範圍：把 **ECG 專案助理**（agent `ecg-kb`，Teams 帳號 `msteams:ecg-kb`）從舊主機 `172.22.13.215` 搬到這台的 OpenClaw 容器（`http://172.22.12.186:28789`）。
> **不搬**：DeviceON MCP、`advantech-project-update/poc`、產品小幫手（`product-watch`）、`pet-deviceon`。這些繼續在舊主機運作。
> 相關文件：[ecg-kb-teams-deployment.md](ecg-kb-teams-deployment.md)、[../openclaw/INSTALL.md](../openclaw/INSTALL.md)

## 0. 搬遷後長什麼樣

```
產品小幫手    ──► 舊 devtunnel advantech-pw-bot-1211 ──► 舊主機 172.22.13.215   （完全不變）

ECG 專案助理  ──► 新 devtunnel ecg-kb-bot
                     └─► 這台 proxy 127.0.0.1:18790（只放行 /api/messages/ecg-kb）
                           └─► openclaw-new 容器 127.0.0.1:28789
                                 └─► vLLM host.docker.internal:8000
```

**要開一條新的 devtunnel。** 現在兩個 bot 共用 `advantech-pw-bot-1211`，一條 tunnel 只能由一台 host，把它接過來的話產品小幫手會斷線。所以 Azure 上要改**一個**欄位：ECG Bot 的 Messaging endpoint。Teams App 安裝包不用動，使用者不用重裝。

### 需要的東西

| 項目 | 位置（`config/` = `/home/air-520/openclaw-new/config`） |
|---|---|
| agent 與對話紀錄 | `config/agents/ecg-kb/` |
| workspace（AGENTS.md、知識庫） | `config/workspace-ecg-kb/` |
| Teams 外掛（含表格修補） | `config/extensions/msteams/` |
| Adaptive Card 外掛 | `config/plugins-local/ecg-teams-render/` |
| 設定 | `config/openclaw.json`（瘦身後） |
| 密鑰 | `config/.env`，只要 `ECG_TEAMS_APP_ID`、`ECG_TEAMS_APP_PASSWORD`、`MSTEAMS_TENANT_ID` |

容器內**不需要 Python**，用官方 image `2026.11.13` 就好，不用 build、不用額外掛載。

> ⚠️ 這台是共用主機（含 `vllm-qwen4` 等 20 多個容器）。**不要改 `daemon.json`、不要重啟 Docker。**
> ⚠️ 在第 1 步做完之前，**不要啟動 Gateway**，也不要跑 `docker compose run openclaw-cli`（它會自動把 Gateway 拉起來）。`config/` 裡現在是整包舊資料，直接啟動可能重複發送產品小幫手的排程推播。

---

## 1. 把這台瘦身成只剩 ecg-kb

舊版 SOP 做到一半的狀態（已整包 rsync、已建 override）可以直接從這裡接著做。

```bash
cd ~/Workspace/fabian2/ecg-project-assistant/openclaw
export OC=/home/air-520/openclaw-new
export KB=~/Workspace/fabian2/ecg-project-assistant/ecg-kb-teams-bot

# 1.1 確認 Gateway 是停的
docker compose stop openclaw-gateway

# 1.2 備份
(umask 077; tar czf ~/openclaw-new-before-prune-$(date +%F-%H%M).tar.gz -C /home/air-520 openclaw-new)

# 1.3 停用舊版 SOP 建的 override（Python image、code 掛載都用不到了）
mv docker-compose.override.yml docker-compose.override.yml.disabled
mv Dockerfile.advantech Dockerfile.advantech.disabled

# 1.4 瘦身
python3 -I $KB/ecg-kb-tools/prune_for_ecg_only.py $OC/config
```

[prune_for_ecg_only.py](ecg-kb-tools/prune_for_ecg_only.py) 做的事：

- 移除 `product-watch`、`pet-deviceon` 兩個 agent 與 binding、DeviceON MCP、兩個相關外掛
- `cron.enabled` 設為 `false`，跟著 `state/` 搬來的舊排程不會執行
- `.env` 只留上面三個變數（拿掉產品小幫手的 `MSTEAMS_APP_ID` / `PASSWORD`，default 帳號就不會啟動）
- `/home/advantech/...` 改成 `/home/node/...`
- vLLM 網址改成 `http://host.docker.internal:8000/v1`

預期輸出：

```
.env keys: ['MSTEAMS_TENANT_ID', 'ECG_TEAMS_APP_ID', 'ECG_TEAMS_APP_PASSWORD']
agents: ['main', 'ecg-kb']
bindings: [('ecg-kb', {'channel': 'msteams', 'accountId': 'ecg-kb'})]
plugin paths: ['/home/node/.openclaw/plugins-local/ecg-teams-render']
mcp: []
providers: {'custom-172-22-12-186-8000': 'http://host.docker.internal:8000/v1'}
```

（`main` 是 OpenClaw 的預設 agent，保留即可，它沒有接任何 Teams 帳號。）

### 1.5 （選用）把用不到的資料移出去

不影響運作，只是讓目錄乾淨。用移動，不刪除：

```bash
mkdir -p ~/openclaw-unused && chmod 700 ~/openclaw-unused
mv $OC/code $OC/config/agents/{product-watch,pet-deviceon} \
   $OC/config/workspace-{product-watch,pet-deviceon} \
   $OC/config/plugins-local/{product-watch-tools,deviceon-confirm-gate} ~/openclaw-unused/ 2>/dev/null; true
```

> 如果是從全新環境重做，第 1 步之前先同步這些即可（`OLD=advantech@172.22.13.215`）：
> `agents/ecg-kb/`、`workspace-ecg-kb/`、`extensions/msteams/`、`plugins-local/ecg-teams-render/`、`openclaw.json`、`.env`，全部從舊主機的 `~/.openclaw/` rsync 到 `$OC/config/` 的相同位置。

---

## 2. 檢查並啟動

```bash
# 2.1 離線檢查（不會啟動 Gateway）
OFF='docker compose run --rm --no-deps --entrypoint node openclaw-gateway dist/index.js'
$OFF config validate                 # Config valid
$OFF agents list --bindings          # ecg-kb ← msteams accountId=ecg-kb

# 2.2 啟動（第一次啟動會跑 migration，要等幾分鐘）
docker compose up -d openclaw-gateway
docker compose logs -f openclaw-gateway      # 看到 gateway listening 後 Ctrl-C
curl -fsS http://127.0.0.1:28789/healthz && echo

# 2.3 表格修補：一定要在第一次啟動「之後」做，首次啟動的 migration 會重裝 msteams 外掛、蓋掉舊的修補
mkdir -p $OC/fakehome && ln -sfn $OC/config $OC/fakehome/.openclaw
HOME=$OC/fakehome python3 -I $KB/ecg-kb-tools/teams-app/patch_msteams_tables.py
docker compose restart openclaw-gateway
until curl -fsS http://127.0.0.1:28789/readyz; do sleep 5; done   # 約 2–3 分鐘
HOME=$OC/fakehome python3 -I $KB/ecg-kb-tools/teams-app/patch_msteams_tables.py --check   # 要顯示「已套用」

# 2.4 檢查
docker compose run --rm -T openclaw-cli channels status --probe   # ecg-kb 要 works
docker compose exec openclaw-gateway sh -lc 'curl -fsS http://host.docker.internal:8000/v1/models | head -c 300'
```

再開 `http://172.22.12.186:28789`，選 `ecg-kb` 問一句「AIMB-292 的規格」，確認模型和知識庫都通。搬遷後 Control UI 的 token 是 **`openclaw.json` 裡的 `gateway.auth.token`**（沿用舊主機那組，優先於 compose `.env` 的 `OPENCLAW_GATEWAY_TOKEN`），用這行查：

```bash
python3 -I -c 'import json; print(json.load(open("/home/air-520/openclaw-new/config/openclaw.json"))["gateway"]["auth"]["token"])'
```

瀏覽器若顯示 `device token mismatch`，清掉這個網站的資料（或開無痕視窗）再貼 token，之後的裝置核准流程見 INSTALL.md 2.5。

此時 Teams 的訊息**還是走舊主機**，使用者不受影響，可以慢慢測。

---

## 3. proxy 與新的 devtunnel

### 3.1 建立新 tunnel

```bash
devtunnel user show                                  # 要是已登入
devtunnel create ecg-kb-bot --allow-anonymous        # 記下它印出的 Tunnel ID（例如 ecg-kb-bot.jpe1）
devtunnel port create ecg-kb-bot -p 18790
```

### 3.2 proxy 腳本

只複製這一支檔案（它剛好放在舊主機的 poc 目錄底下，但跟 poc 的功能無關，純 Python 標準函式庫）：

```bash
mkdir -p ~/openclaw-proxy
scp advantech@172.22.13.215:/home/advantech/workspace/advantech-project-update/poc/deploy/teams_proxy.py ~/openclaw-proxy/
```

### 3.3 兩個 systemd user service

`~/.config/systemd/user/openclaw-teams-proxy.service`：

```ini
[Unit]
Description=Teams proxy for ECG bot -> OpenClaw container
After=network-online.target

[Service]
ExecStart=/usr/bin/python3 -I %h/openclaw-proxy/teams_proxy.py
Environment=PW_PROXY_LISTEN=127.0.0.1:18790
Environment=PW_PROXY_UPSTREAM=http://127.0.0.1:28789
Environment=PW_PROXY_PATHS=/api/messages/ecg-kb
Restart=on-failure
RestartSec=3
NoNewPrivileges=true

[Install]
WantedBy=default.target
```

`~/.config/systemd/user/devtunnel-host.service`（`<TUNNEL_ID>` 換成 3.1 記下的值）：

```ini
[Unit]
Description=devtunnel host for ECG bot
After=network-online.target openclaw-teams-proxy.service

[Service]
ExecStart=%h/bin/devtunnel host <TUNNEL_ID>
Restart=always
RestartSec=10

[Install]
WantedBy=default.target
```

```bash
systemctl --user daemon-reload
systemctl --user enable --now openclaw-teams-proxy devtunnel-host
sudo loginctl enable-linger $USER
devtunnel show ecg-kb-bot        # Host connections: 1，並記下 18790 的公開網址
```

這是新 tunnel，現在就啟動不會影響舊主機。

---

## 4. 切換（ECG 停約 5–10 分鐘，產品小幫手停約 1–2 分鐘）

先在 Teams 公告維護時段。

**4.1 舊主機：停 Gateway**（讓對話紀錄的 SQLite 停止寫入）

```bash
openclaw gateway stop --force
```

**4.2 這台：補最後一次對話紀錄與知識庫**

```bash
cd ~/Workspace/fabian2/ecg-project-assistant/openclaw
docker compose stop openclaw-gateway
OLD=advantech@172.22.13.215
rsync -a --delete $OLD:/home/advantech/.openclaw/agents/ecg-kb/     $OC/config/agents/ecg-kb/
rsync -a --delete $OLD:/home/advantech/.openclaw/workspace-ecg-kb/  $OC/config/workspace-ecg-kb/
python3 -I $KB/ecg-kb-tools/prune_for_ecg_only.py $OC/config     # 重做路徑替換，可重複執行
```

**4.3 舊主機：關掉 ecg-kb 帳號，重新啟動**（產品小幫手恢復服務）

```bash
cp ~/.openclaw/openclaw.json ~/.openclaw/openclaw.json.bak-before-ecg-move
openclaw config set channels.msteams.accounts.ecg-kb.enabled false
openclaw gateway start
openclaw channels status --probe      # default works，ecg-kb disabled
```

**4.4 這台：啟動**

```bash
docker compose up -d openclaw-gateway
docker compose run --rm -T openclaw-cli channels status --probe   # ecg-kb works
```

**4.5 Azure：改 ECG Bot 的 endpoint**

1. Azure Portal 搜尋 `21948923`，開啟 **ECG 專案助理**的 Azure Bot。
2. **Settings → Configuration → Messaging endpoint** 改成 `https://<3.3 記下的網址>/api/messages/ecg-kb`，按 **Apply**。
https://85tg6prj-18790.jpe1.devtunnels.ms/api/messages/ecg-kb
3. **產品小幫手（`65303d56`）的 Bot 不要動。**

---

## 5. 驗收

- [ ] Teams 私聊 ECG 專案助理：「AIMB-292 的規格」→ Adaptive Card、條列格式（單一型號本來就不用表格）、有資料來源
- [ ] 「比較 AIMB-279 和 AIMB-219 的規格」→ Adaptive Card 內有真正的表格
- [ ] 問「我剛剛問了什麼？」→ 記得搬遷前的對話
- [ ] 兩個帳號做暗號測試 → 彼此看不到對方的對話
- [ ] 私聊產品小幫手 → 照常回覆（仍由舊主機服務）
- [ ] 產品小幫手的排程推播 → 只收到一份
- [ ] 這台重開機後 → 容器、proxy、devtunnel 自己起來，Teams 能回覆

---

## 6. 回滾

1. Azure ECG Bot 的 Messaging endpoint 改回 `https://t52mfsmk-18790.jpe1.devtunnels.ms/api/messages/ecg-kb`。
2. 舊主機：
   ```bash
   openclaw config set channels.msteams.accounts.ecg-kb.enabled true
   openclaw gateway restart
   ```
3. 這台：
   ```bash
   systemctl --user disable --now devtunnel-host openclaw-teams-proxy
   cd ~/Workspace/fabian2/ecg-project-assistant/openclaw && docker compose stop openclaw-gateway
   ```

在新環境期間產生的對話不會帶回舊主機。

---

## 7. 搬完之後要記得

- **知識庫自動更新已搬到這台，但排程刻意沒有啟用。** 新版 Excel 放 `~/ecg-kb-pipeline/inbox/`，然後手動執行：
  ```bash
  cd ~/Workspace/fabian2/ecg-project-assistant/ecg-kb-teams-bot/ecg-kb-tools
  ./auto_update.sh             # 建置 + 檢查（review 模式，不會直接上線）
  ./auto_update.sh --status    # 看差異
  ./auto_update.sh --approve   # 確認後上線
  ```
  這台的路徑設定在 `~/ecg-kb-pipeline/config.env` 最後三行，煙霧測試透過 `~/ecg-kb-pipeline/bin/openclaw` 進容器。之後要改成每 30 分鐘自動檢查：`systemctl --user enable --now ecg-kb-update.timer`。舊主機的 timer 要保持停用。
- **排程在這台是關的**（`cron.enabled: false`）。之後要在這台建排程，先檢查並刪掉搬來的舊排程，再打開。
- **devtunnel 30 天會過期**，長期使用建議跟 IT 要正式 HTTPS 網址，轉到這台的 `127.0.0.1:18790`。
- **升級 OpenClaw 後表格修補會被蓋掉**，重跑 2.3。

## 疑難排解

| 現象 | 處理 |
|---|---|
| Teams 沒反應 | 依序看：① `devtunnel show ecg-kb-bot` 的 Host connections 是 1 ② `journalctl --user -u openclaw-teams-proxy -n 20` ③ `docker compose logs --tail 100 openclaw-gateway` ④ Azure endpoint 路徑結尾是 `/api/messages/ecg-kb` |
| `ecg-kb` 顯示 `not configured` 或 401 | 檢查 `config/.env` 三個變數都在 |
| 模型逾時 | 容器內 `curl http://host.docker.internal:8000/v1/models`，確認 `vllm-qwen4` 在跑 |
| `plugin load path is unavailable: /home/advantech/...` | 路徑還沒替換，重跑 1.4 |
| 表格變成條列文字（開頭有 `(table)`） | msteams 外掛被重裝、修補被蓋掉。重跑 2.3 |
| 容器一直重啟 | `docker compose logs openclaw-gateway`。**不要刪 state 或 lock 檔**，必要時還原 1.2 的備份 |
