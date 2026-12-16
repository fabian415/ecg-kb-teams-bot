# OpenClaw 搬遷到新 VM（Docker 部署）SOP

> 適用版本：OpenClaw 2026.11.13（新環境的 image 也要用同一個版本，搬完再升級）
> 目的：把目前跑在本機（systemd user service）的 OpenClaw Gateway 搬到**新 VM 的 Docker 容器**裡。
> **Azure Bot、Entra App、Teams App 安裝包全部沿用**，只換掉背後的 OpenClaw 位置。
> 相關文件：[ecg-kb-teams-deployment.md](ecg-kb-teams-deployment.md)、[ecg-kb-teams-bot-sop.md](ecg-kb-teams-bot-sop.md)、[openclaw-new-agent-sop.md](openclaw-new-agent-sop.md)
> 官方文件：本機 `/usr/lib/node_modules/openclaw/docs/install/docker.md`、`install/migrating.md`、`install/docker/networking-and-storage.md`

## 0. 先搞清楚：哪些要動、哪些不用動

| 元件 | 搬遷後 | 說明 |
|---|---|---|
| Entra App registration（兩個 App ID、client secret） | **不動** | secret 跟著 `~/.openclaw/.env` 一起搬過去 |
| Azure Bot 資源（產品小幫手、ECG 專案助理） | **不動**，頂多改 Messaging endpoint | 見第 7 步。沿用同一條 devtunnel 的話連 endpoint 都不用改 |
| Teams App 安裝包（`ecg-kb-teams-app.zip`、產品小幫手的包） | **不動**，使用者不用重裝 | manifest 只記 `botId`，`validDomains` 是空的，跟網址無關 |
| OpenClaw 狀態（設定、session、記憶、auth、msteams 外掛） | 整包搬 | `~/.openclaw/` 全部，不能只搬 `openclaw.json` |
| OpenClaw 程式 | 改用官方 image | `ghcr.io/openclaw/openclaw:2026.11.13`，外加一層 Python |
| Teams proxy（`openclaw-teams-proxy.service`） | 在新 VM 的 host 上照舊跑 | 純 Python 標準函式庫，不用裝套件 |
| devtunnel | 換到新 VM 執行 | 或直接換成 IT 的正式網址 |
| 本機外掛、DeviceON MCP、product-watch 的 `pw.py` | 搬，但**路徑要改** | 容器裡的家目錄是 `/home/node`，不是 `/home/advantech` |

### 搬遷後的架構

```
Teams 使用者
   │
   ▼
Azure Bot（沿用，兩個）── messaging endpoint ──► devtunnel（新 VM 上 host）或 IT 正式網址
                                                      │
                                                      ▼
新 VM host：openclaw-teams-proxy（127.0.0.1:18790，只放行 /api/messages、/api/messages/ecg-kb）
                                                      │
                                                      ▼
Docker：openclaw-gateway 容器（發佈在 host 的 127.0.0.1:18789）
   ├─ /home/node/.openclaw   ← bind mount  /srv/openclaw/state
   ├─ /home/node/workspace   ← bind mount  /srv/openclaw/workspace（poc、deviceon-mcp-server）
   └─ /home/node/backups     ← bind mount  /srv/openclaw/backups
                                                      │
                                                      ▼
                                  vLLM 172.22.12.186:8000（模型，跟現在一樣）
```

### 路徑對照（整份 SOP 都照這個）

| 舊主機 | 新 VM（host） | 容器內 |
|---|---|---|
| `/home/advantech/.openclaw` | `/srv/openclaw/state` | `/home/node/.openclaw` |
| `/home/advantech/workspace/advantech-project-update/poc` | `/srv/openclaw/workspace/advantech-project-update/poc` | `/home/node/workspace/advantech-project-update/poc` |
| `/home/advantech/workspace/deviceon-mcp-server` | `/srv/openclaw/workspace/deviceon-mcp-server` | `/home/node/workspace/deviceon-mcp-server` |
| `/home/advantech/workspace/advantech-project-update-3`（本 repo） | `~/workspace/advantech-project-update-3`（只在 host 用） | 不掛進容器 |

規則很簡單：**`/home/advantech/` 一律換成 `/home/node/`**。

---

## 1. 新 VM 事前準備

### 1.1 規格與網路

- Ubuntu 22.04/24.04，4 vCPU、8 GB RAM 以上，本機磁碟（**不要**把 state 放在 NFS/SMB，SQLite 會壞）。
- 能連到：`172.22.12.186:8000`（vLLM）、`deviceon.wise-paas.com`、`login.microsoftonline.com`、`smba.trafficmanager.net`（Teams 回覆）、`ghcr.io`（拉 image）、devtunnel 服務。
- 防火牆**不要**對外開 18789、18790。對外入口只有 devtunnel 或 IT 的反向代理。

### 1.2 安裝 Docker

```bash
curl -fsSL https://get.docker.com | sudo sh
sudo usermod -aG docker $USER      # 重新登入後生效
docker --version && docker compose version
```

### 1.3 ⚠️ 先設定 Docker 網段與 DNS（很容易踩雷）

1. **網段衝突**：Docker 預設從 `172.17.0.0/16` ~ `172.31.0.0/16` 分配網段給 compose network。只要某個 network 拿到 `172.22.0.0/16`，容器就**連不到 vLLM `172.22.12.186`**，模型全部失敗。
2. **公司 DNS**：host 如果用 systemd-resolved（`127.0.0.53`），Docker 會退回用 `8.8.8.8`，容器就解析不到 `*.advantech.corp` 這類內部網域。

在 `/etc/docker/daemon.json` 寫入（DNS 填公司內部 DNS，可用 `resolvectl status` 查）：

```json
{
  "bip": "10.200.0.1/24",
  "default-address-pools": [ { "base": "10.201.0.0/16", "size": 24 } ],
  "dns": ["<公司 DNS 1>", "<公司 DNS 2>"],
  "log-driver": "json-file",
  "log-opts": { "max-size": "20m", "max-file": "5" }
}
```

```bash
sudo systemctl restart docker
```

> 網段請先跟 IT 確認 `10.200.0.0/16`、`10.201.0.0/16` 在公司內沒被使用；有衝突就換一段。

### 1.4 建立目錄

容器內的使用者是 `node`（UID/GID 1000），掛進去的目錄擁有者要是 1000。

```bash
sudo mkdir -p /srv/openclaw/{state,workspace,backups,compose}
sudo chown -R 1000:1000 /srv/openclaw/state /srv/openclaw/workspace /srv/openclaw/backups
sudo chmod 700 /srv/openclaw/backups
sudo chown -R $USER:$USER /srv/openclaw/compose
```

### 1.5 安裝 devtunnel（沿用 devtunnel 才需要）

```bash
curl -sL https://aka.ms/DevTunnelCliInstall | bash
devtunnel user login        # 用跟舊主機「同一個帳號」登入，才拿得到同一條 tunnel
devtunnel show advantech-pw-bot-1211.jpe1   # 看得到就代表帳號正確
```

---

## 2. 準備 image 與 compose 檔

### 2.1 Dockerfile（官方 image + Python）

DeviceON MCP 和 product-watch 的 `pw.py` 都要 Python，舊主機的 `.venv` 是 host 的 Python，不能直接拿到容器裡用。所以在官方 image 上加一層 Python，venv 在第 4 步於容器內重建。

`/srv/openclaw/compose/Dockerfile`：

```dockerfile
FROM ghcr.io/openclaw/openclaw:2026.11.13
USER root
RUN apt-get update \
 && apt-get install -y --no-install-recommends python3 python3-venv python3-pip ca-certificates \
 && rm -rf /var/lib/apt/lists/*
USER node
```

> 一定要釘版本，不要用 `latest`。舊主機是 2026.11.13，搬完確認正常後再另外排時間升級。

### 2.2 `docker-compose.yml`

`/srv/openclaw/compose/docker-compose.yml`：

```yaml
name: openclaw

x-common: &common
  image: openclaw-advantech:2026.11.13
  build: .
  env_file: [.env]
  environment:
    HOME: /home/node
    TZ: Asia/Taipei
    OPENCLAW_DISABLE_BONJOUR: "1"
  volumes:
    - /srv/openclaw/state:/home/node/.openclaw
    - /srv/openclaw/workspace:/home/node/workspace
    - /srv/openclaw/backups:/home/node/backups
  extra_hosts:
    - "host.docker.internal:host-gateway"

services:
  openclaw-gateway:
    <<: *common
    container_name: openclaw-gateway
    restart: unless-stopped
    init: true
    command: ["node", "dist/index.js", "gateway", "--bind", "lan", "--port", "18789"]
    ports:
      - "127.0.0.1:18789:18789"     # 只發佈到 host 的 loopback，外部連不到
    stop_grace_period: 330s          # 跟舊 systemd 的 TimeoutStopSec 一樣

  openclaw-cli:
    <<: *common
    profiles: ["cli"]
    network_mode: "service:openclaw-gateway"
    entrypoint: ["node", "dist/index.js"]
```

> - `gateway` 指令與官方 `docker-compose.yml` 相同；如果新版官方檔不同，以官方檔為準。
> - 容器內一定要 `--bind lan`。`loopback` 在容器裡代表「只有容器自己連得到」，host 的 proxy 會連不到。外部安全靠 `127.0.0.1:` 的 port 發佈。
> - image 的 entrypoint 啟動前會先跑 `openclaw doctor --fix`，做設定與資料庫遷移，不要把 entrypoint 換掉。

`/srv/openclaw/compose/.env`（compose 用的，跟 `state/.env` 不同）：

```bash
# 目前沒有額外變數；Teams / DeviceON 的密鑰放在 /srv/openclaw/state/.env，由 OpenClaw 自己讀
```

### 2.3 CLI 別名

容器化之後，所有 `openclaw ...` 指令都改從 `openclaw-cli` 容器執行。在新 VM 的 `~/.bashrc` 加：

```bash
alias openclaw='docker compose -f /srv/openclaw/compose/docker-compose.yml --profile cli run --rm -T openclaw-cli'
# 需要 Gateway 停著才能做的操作（agents add / delete 等）用這個：
alias openclaw-offline='docker compose -f /srv/openclaw/compose/docker-compose.yml run --rm -T --no-deps --entrypoint node openclaw-gateway dist/index.js'
```

| 舊主機 | 新 VM |
|---|---|
| `openclaw gateway stop --force` | `docker compose stop openclaw-gateway` |
| `openclaw gateway start` | `docker compose up -d openclaw-gateway` |
| `openclaw gateway restart` | `docker compose restart openclaw-gateway` |
| Gateway log（`~/.openclaw/logs/`、journalctl） | `docker compose logs -f openclaw-gateway`，檔案 log 仍在 `/srv/openclaw/state/logs/` |
| `openclaw agents add ...`（需離線） | 先 stop，再 `openclaw-offline agents add ...` |
| 其他 `openclaw xxx` | 不變（走上面的 alias） |

（`docker compose` 指令都在 `/srv/openclaw/compose` 目錄下執行。）

### 2.4 建 image

```bash
cd /srv/openclaw/compose
docker compose build
docker run --rm openclaw-advantech:2026.11.13 node dist/index.js --version   # 應顯示 2026.11.13
```

---

## 3. 第一次同步（舊主機不停機）

先把大部分資料搬過去，正式切換時只需要補差異，停機時間會很短。

在**新 VM** 執行（`<舊主機>` 換成舊主機的 IP 或名稱）：

```bash
OLD=advantech@<舊主機>

sudo rsync -aHAX --numeric-ids --info=progress2 \
  --exclude 'backup-*' --exclude 'tmp/' --exclude 'locks/' --exclude 'cache/' \
  $OLD:/home/advantech/.openclaw/ /srv/openclaw/state/

sudo rsync -aHAX --info=progress2 --exclude '.venv/' --exclude '__pycache__/' \
  $OLD:/home/advantech/workspace/advantech-project-update/poc \
  /srv/openclaw/workspace/advantech-project-update/
sudo rsync -aHAX --info=progress2 --exclude '.venv/' --exclude '__pycache__/' \
  $OLD:/home/advantech/workspace/deviceon-mcp-server /srv/openclaw/workspace/

sudo chown -R 1000:1000 /srv/openclaw/state /srv/openclaw/workspace

# 本 repo（打包工具、patch 腳本）放在 host 自己的家目錄
git clone <本 repo 的 remote> ~/workspace/advantech-project-update-3
# 舊 proxy 腳本
mkdir -p ~/openclaw-proxy && scp $OLD:/home/advantech/workspace/advantech-project-update/poc/deploy/teams_proxy.py ~/openclaw-proxy/
```

> ⚠️ 這次是**熱拷貝**，SQLite 可能不一致，只用來預先演練。正式切換時（第 6 步）會在舊 Gateway 停止後再同步一次。
> `state/` 裡有 OAuth token、Teams secret、Gateway token，全部是明文。傳輸只走 SSH，不要經過共用資料夾或雲端硬碟。

---

## 4. 調整設定（在新 VM 上做，舊主機不受影響）

### 4.1 改路徑

```bash
cd /srv/openclaw/state
sudo cp openclaw.json openclaw.json.bak-before-docker-$(date +%Y%m%d-%H%M%S)

# openclaw.json：/home/advantech/ → /home/node/
sudo sed -i 's#/home/advantech/#/home/node/#g' openclaw.json

# 本機外掛裡寫死的路徑（product-watch-tools 的 POC 路徑）
sudo grep -rl '/home/advantech/' plugins-local --include='*.ts' --include='*.mjs' --include='*.json' \
  | grep -v node_modules | xargs -r sudo sed -i 's#/home/advantech/#/home/node/#g'

# workspace 的說明檔（例如 workspace/skills/product-watch/SKILL.md）
sudo grep -rl '/home/advantech/' workspace* --include='*.md' | xargs -r sudo sed -i 's#/home/advantech/#/home/node/#g'

# 檢查：應該沒有任何輸出
sudo grep -rn '/home/advantech' openclaw.json plugins-local workspace* --include='*.json' --include='*.ts' --include='*.mjs' --include='*.md' | grep -v node_modules
```

### 4.2 Gateway 綁定改成 `lan`

舊設定是 `"bind": "loopback"`，容器裡必須是 `lan`（已經在 compose 的指令列帶 `--bind lan`，設定檔也改掉，避免之後有人看到誤會）：

```bash
openclaw-offline config set gateway.bind lan
```

### 4.3 DeviceON 帳密移到 `.env`

目前 `openclaw.json` 的 `mcp.servers.deviceon.env` 裡**直接寫著 DeviceON 帳號密碼**。趁搬遷改成環境變數：

1. 編輯 `/srv/openclaw/state/.env`（`sudo nano`），加上：
   ```
   DEVICEON_USERNAME=<帳號>
   DEVICEON_PASSWORD=<密碼>
   ```
2. `openclaw.json` 裡對應的兩個值改成 `"${DEVICEON_USERNAME}"`、`"${DEVICEON_PASSWORD}"`。
3. 權限：
   ```bash
   sudo chmod 600 /srv/openclaw/state/.env && sudo chown 1000:1000 /srv/openclaw/state/.env
   ```

> `.env` 裡原本就有的 `MSTEAMS_APP_ID`、`MSTEAMS_APP_PASSWORD`、`MSTEAMS_TENANT_ID`、`ECG_TEAMS_APP_ID`、`ECG_TEAMS_APP_PASSWORD` **不用改**：Azure Bot 和 Entra App 都沿用。

### 4.4 在容器內重建 Python venv

```bash
cd /srv/openclaw/compose
docker compose run --rm --no-deps --entrypoint sh openclaw-gateway -lc '
  set -e
  cd /home/node/workspace/deviceon-mcp-server && python3 -m venv .venv && .venv/bin/pip install -q -e .
  cd /home/node/workspace/advantech-project-update/poc && python3 -m venv .venv && .venv/bin/pip install -q -r requirements.txt
'
```

> 兩個專案的實際安裝方式（`pip install -e .`、`requirements.txt` 或 `pyproject.toml`）以各自的 README 為準。
> 驗證：`docker compose run --rm --no-deps --entrypoint sh openclaw-gateway -lc '/home/node/workspace/advantech-project-update/poc/.venv/bin/python -I /home/node/workspace/advantech-project-update/poc/pw.py --help'`

### 4.5 重新套用 msteams 表格修補

`patch_msteams_tables.py` 用 `Path.home()/.openclaw/extensions/msteams` 找外掛，在 host 上把 `HOME` 指到 `/srv/openclaw` 就能直接修補掛載進去的檔案：

```bash
cd ~/workspace/advantech-project-update-3/ecg-kb-tools/teams-app
sudo ln -sfn /srv/openclaw/state /srv/openclaw/.openclaw   # HOME=/srv/openclaw 時，~/.openclaw 就指到 state
sudo HOME=/srv/openclaw python3 -I patch_msteams_tables.py --check
sudo HOME=/srv/openclaw python3 -I patch_msteams_tables.py
sudo chown -R 1000:1000 /srv/openclaw/state/extensions
```

> 舊主機上已經修補過的話，rsync 過來就已經是修補版，`--check` 會回報「已套用」，這步可以略過。

### 4.6 離線檢查（不啟動 Gateway，不會收發任何 Teams 訊息）

```bash
cd /srv/openclaw/compose
openclaw-offline config validate
openclaw-offline doctor
openclaw-offline agents list --bindings     # 四個 agent、兩個 msteams 綁定都在
# 模型連線（從容器內打 vLLM）
docker compose run --rm --no-deps --entrypoint sh openclaw-gateway -lc 'curl -fsS http://172.22.12.186:8000/v1/models | head -c 300'
```

> ⚠️ 演練階段**不要**用 `docker compose up` 啟動 Gateway。舊主機的 Gateway 還在跑，兩邊同時啟動的話，product-watch 的訂閱推播、排程工作會**重複發送兩次**。

---

## 5. 新 VM 上的 proxy 與 devtunnel

### 5.1 Teams proxy（host 的 systemd user service）

`~/.config/systemd/user/openclaw-teams-proxy.service`：

```ini
[Unit]
Description=Teams proxy (only POST /api/messages*, -> OpenClaw Gateway container)
After=network-online.target docker.service

[Service]
ExecStart=/usr/bin/python3 -I %h/openclaw-proxy/teams_proxy.py
Environment=PW_PROXY_LISTEN=127.0.0.1:18790
Environment=PW_PROXY_UPSTREAM=http://127.0.0.1:18789
Environment=PW_PROXY_PATHS=/api/messages,/api/messages/ecg-kb
Restart=on-failure
RestartSec=3
NoNewPrivileges=true

[Install]
WantedBy=default.target
```

```bash
systemctl --user daemon-reload
systemctl --user enable openclaw-teams-proxy     # 先 enable，不要 start（第 6 步再啟動）
sudo loginctl enable-linger $USER                # 沒登入也會跑、開機自動啟動
```

### 5.2 devtunnel（沿用舊網址時）

改成 systemd 服務，不再靠開著的終端機。`~/.config/systemd/user/devtunnel-host.service`：

```ini
[Unit]
Description=devtunnel host advantech-pw-bot-1211
After=network-online.target openclaw-teams-proxy.service

[Service]
ExecStart=%h/bin/devtunnel host advantech-pw-bot-1211.jpe1
Restart=always
RestartSec=10

[Install]
WantedBy=default.target
```

```bash
systemctl --user daemon-reload
systemctl --user enable devtunnel-host   # 一樣先不要 start
```

> devtunnel 的安裝路徑以 `which devtunnel` 為準。
> 同一條 tunnel 同時只能有一台主機在 host，舊主機一定要先停掉（第 6 步）。

---

## 6. 正式切換（停機約 10–20 分鐘）

> 選在離峰時段，先在 Teams 公告「助理維護中」。整段照順序做。

### 6.1 舊主機：停止服務

```bash
# 在舊主機
pkill -f 'devtunnel host' || true                # 或關掉 host devtunnel 的終端機/tmux
systemctl --user stop openclaw-teams-proxy
openclaw gateway stop --force
openclaw gateway status                          # Runtime 不是 running
systemctl --user disable openclaw-gateway openclaw-teams-proxy   # 避免重開機又自己起來
```

> **disable 很重要**：舊主機重開機後如果 Gateway 又起來，排程推播會重複，兩台也會搶 devtunnel。

### 6.2 新 VM：最後一次同步

```bash
OLD=advantech@<舊主機>
sudo rsync -aHAX --numeric-ids --delete --info=progress2 \
  --exclude 'backup-*' --exclude 'tmp/' --exclude 'locks/' --exclude 'cache/' \
  --exclude 'openclaw.json' --exclude '.env' --exclude 'extensions/msteams/dist/.setup/' --exclude 'openclaw.json.bak-before-docker-*' \
  $OLD:/home/advantech/.openclaw/ /srv/openclaw/state/
sudo chown -R 1000:1000 /srv/openclaw/state
```

> 排除 `openclaw.json`、`.env`、msteams 修補過的檔案：這些在第 4 步已經改好，不要被舊版覆蓋。
> 如果第 3 步之後舊主機上**有改過設定**（新增 agent、改 promptStarters 等），把舊的 `openclaw.json` 另存後比對，手動合併到新的，再重做 4.1 的路徑替換。
> 其餘資料（session、SQLite、記憶、知識庫）以這次同步為準。

### 6.3 新 VM：啟動

```bash
cd /srv/openclaw/compose
docker compose up -d openclaw-gateway
docker compose logs -f openclaw-gateway          # 看到 doctor 完成、gateway listening 後 Ctrl-C
curl -fsS http://127.0.0.1:18789/healthz && echo
curl -fsS http://127.0.0.1:18789/readyz && echo

systemctl --user start openclaw-teams-proxy
systemctl --user start devtunnel-host            # 沿用 devtunnel 時
devtunnel show advantech-pw-bot-1211.jpe1 | grep "Host connections"   # 要是 1
```

### 6.4 新 VM：檢查

```bash
openclaw gateway status
openclaw channels status --probe      # msteams 的 default、ecg-kb 兩個帳號都要 works
openclaw agents list --bindings       # product-watch ← msteams:default；ecg-kb ← msteams:ecg-kb
openclaw sessions --agent ecg-kb      # 舊的 session 都還在
```

---

## 7. Azure Bot：要不要改 Messaging endpoint

| 情況 | 要做的事 |
|---|---|
| **A. 新 VM 沿用同一條 devtunnel**（`https://t52mfsmk-18790.jpe1.devtunnels.ms`） | **什麼都不用改**。Azure Bot 送到同一個網址，只是那頭換成新 VM |
| **B. 換成新的網址**（新 devtunnel 或 IT 的正式 HTTPS 網域） | 兩個 Azure Bot 都要改，見下面 |

情況 B 的操作：

1. Azure Portal → **產品小幫手的 Azure Bot**（搜尋 `65303d56`）→ **Settings → Configuration → Messaging endpoint** 改成 `https://<新網址>/api/messages` → **Apply**。
2. Azure Portal → **ECG 專案助理的 Azure Bot**（搜尋 `21948923`）→ 同一個地方改成 `https://<新網址>/api/messages/ecg-kb` → **Apply**。
3. 各自到 **Settings → Channels**，確認 Microsoft Teams 仍是 **Healthy**。

> IT 的反向代理要轉發到新 VM 的 `127.0.0.1:18790`（proxy），不是 18789。代理要跟新 VM 在同一台，或 proxy 改聽 IT 指定的內網介面。
> 不論 A 或 B：**App ID、secret、Teams App 安裝包、使用者端都不用動**，使用者不用重新安裝 App。

---

## 8. 驗收

| # | 測試 | 通過標準 |
|---|---|---|
| 1 | Teams 私聊「ECG 專案助理」：「AIMB-292 的規格」 | 有回覆、Adaptive Card 表格正常、有產品照片和資料來源 |
| 2 | 同一個私聊問「我剛剛問了什麼？」 | 記得之前的對話（session 有搬過來） |
| 3 | 私聊「產品小幫手」問一個 product-watch 問題 | 有回覆，代表 `pw.py`（容器內 venv）可用 |
| 4 | 產品小幫手查訂閱（`pw_my_subscriptions`） | 看得到舊的訂閱 |
| 5 | 主 agent 呼叫 DeviceON 工具（例如列裝置） | 能連上 DeviceON（容器內 venv＋`.env` 帳密） |
| 6 | 暗號測試（見 [ecg-kb-teams-deployment.md](ecg-kb-teams-deployment.md) 6.1） | 兩個人的 session 仍然隔離 |
| 7 | `openclaw security audit`、`openclaw doctor` | 沒有新的錯誤 |
| 8 | `sudo reboot` 新 VM 後不做任何事 | Gateway、proxy、devtunnel 都自己起來，Teams 能回覆 |
| 9 | 隔天確認排程推播 | 只收到一份（沒有重複發送） |

---

## 9. 回滾（切回舊主機）

新 VM 有問題時，舊主機的資料都沒動過，可以直接切回去：

```bash
# 新 VM
systemctl --user stop devtunnel-host openclaw-teams-proxy
cd /srv/openclaw/compose && docker compose stop openclaw-gateway

# 舊主機
systemctl --user enable --now openclaw-gateway openclaw-teams-proxy
devtunnel host advantech-pw-bot-1211.jpe1          # 用 tmux 保持開啟
openclaw channels status --probe
```

- 情況 B 改過 Azure Bot endpoint 的話，要改回舊網址。
- 切回舊主機後，新 VM 上這段期間的新對話**不會**帶回舊主機。
- 確認新 VM 穩定一週以上，再清掉舊主機的 `~/.openclaw`（清之前先 `openclaw backup create --verify` 留一份加密保存）。

---

## 10. 搬遷後的日常維運（跟舊主機不同的地方）

### 10.1 升級 OpenClaw

```bash
cd /srv/openclaw/compose
# 1. 先備份
openclaw backup create --output /home/node/backups --verify   # host 上是 /srv/openclaw/backups
# 2. 改 Dockerfile 的 FROM 版本號、compose 的 image tag，然後
docker compose build
docker compose stop openclaw-gateway
docker compose up -d openclaw-gateway        # entrypoint 會自動跑 doctor 做遷移
# 3. 升級後 msteams 表格修補會被蓋掉，要重新套用
cd ~/workspace/advantech-project-update-3/ecg-kb-tools/teams-app
sudo HOME=/srv/openclaw python3 -I patch_msteams_tables.py --check
sudo HOME=/srv/openclaw python3 -I patch_msteams_tables.py
sudo chown -R 1000:1000 /srv/openclaw/state/extensions
cd /srv/openclaw/compose && docker compose restart openclaw-gateway
```

> 一次只能有一個 Gateway 容器使用同一份 state，一定要先 `stop` 再 `up`。

### 10.2 新增 agent

照 [openclaw-new-agent-sop.md](openclaw-new-agent-sop.md)，差別只有：

- 停 Gateway：`docker compose stop openclaw-gateway`
- `agents add`、`agents delete` 用 `openclaw-offline`
- `--workspace` 要給**容器內**路徑，例如 `/home/node/.openclaw/workspace-sales-bot`
- 啟動：`docker compose up -d openclaw-gateway`

### 10.3 ECG 知識庫自動更新

`ecg-kb-tools/auto_update.sh` 在 host 上跑，寫入 `~/.openclaw/workspace-ecg-kb/`。在新 VM 上：

- `~/ecg-kb-pipeline/` 照 [ecg-kb-update-guide.md](ecg-kb-update-guide.md) 重建（venv 在 host 建即可）。
- 寫入目標改成 `/srv/openclaw/state/workspace-ecg-kb/`，寫完要 `chown -R 1000:1000`。
- 煙霧測試的 `openclaw agent ...` 會走 `openclaw-cli` 容器，腳本裡如果直接呼叫 `openclaw`，要改成 compose 的完整指令（alias 在非互動 shell 不生效）。

### 10.4 備份

```bash
# 每天一次（可放 cron 或 systemd timer）
docker compose -f /srv/openclaw/compose/docker-compose.yml --profile cli run --rm -T openclaw-cli \
  backup create --output /home/node/backups --verify
```

> 備份檔內含所有密鑰，要放在只有管理者能讀的位置，並定期複製到異地。

---

## 疑難排解

| 現象 | 可能原因與處理 |
|---|---|
| 容器啟動後 log 出現 `EACCES` / `permission denied` | 掛載目錄擁有者不是 1000：`sudo chown -R 1000:1000 /srv/openclaw/state /srv/openclaw/workspace` |
| 模型呼叫逾時、`connect ETIMEDOUT 172.22.12.186` | Docker network 佔用了 `172.22.0.0/16`。`docker network inspect openclaw_default` 看 Subnet；照 1.3 設定 `default-address-pools` 後 `docker compose down && docker compose up -d` |
| 內部網域解析不到（`ENOTFOUND *.advantech.corp`） | daemon.json 沒設公司 DNS，見 1.3 |
| `curl 127.0.0.1:18789` 連不到，但容器是 running | Gateway 綁在 loopback。確認 compose 指令有 `--bind lan`、`gateway.bind` 是 `lan` |
| Teams 傳訊息沒反應 | 依序檢查：① `devtunnel show ... | grep "Host connections"` 是 1；② `journalctl --user -u openclaw-teams-proxy -n 20` 有收到請求；③ `docker compose logs --tail 100 openclaw-gateway`；④ `openclaw channels status --probe` |
| `channels status` 顯示 401 / 認證失敗 | `.env` 沒搬過來或被覆蓋。`awk -F= '/^(MSTEAMS|ECG_TEAMS)_/{print $1"=present"}' /srv/openclaw/state/.env` 檢查五個變數都在 |
| 舊主機與新 VM 都在回覆、推播收到兩份 | 舊主機的 Gateway 沒停或重開機又起來了。舊主機執行 `openclaw gateway stop --force` 並 `systemctl --user disable openclaw-gateway` |
| devtunnel Host connections 是 0 或 2 | 0：`systemctl --user status devtunnel-host` 看錯誤，常見是 devtunnel 登入過期，重新 `devtunnel user login`。2：舊主機的 devtunnel 還在跑 |
| product-watch 工具回「pw.py 執行失敗」 | 容器內 venv 沒建好，或 `plugins-local/product-watch-tools/index.ts` 的路徑沒改成 `/home/node/...`（見 4.1、4.4）。改完 `docker compose restart openclaw-gateway` |
| DeviceON 工具無法使用 | 檢查 `mcp.servers.deviceon.command` 是 `/home/node/workspace/deviceon-mcp-server/.venv/bin/python`，且 `.env` 有 `DEVICEON_*` |
| 表格變回條列文字 | msteams 修補沒套用或被升級蓋掉，見 4.5 |
| 容器一直重啟，exit code 78 | doctor 遷移失敗，**不要刪 state 或 lock 檔**。`docker compose logs openclaw-gateway` 看原因；必要時 `openclaw-offline doctor --fix` |
| `This operation requires exclusive offline state ownership` | Gateway 還在跑。先 `docker compose stop openclaw-gateway`，再用 `openclaw-offline` |

## 附錄：切換當天檢查表

- [ ] 1.3 daemon.json 網段與 DNS 已設定，容器內 `curl` 得到 vLLM
- [ ] 第 4 步路徑替換後 `grep /home/advantech` 沒有結果
- [ ] DeviceON 帳密已移到 `.env`
- [ ] 兩個 venv 在容器內建好
- [ ] `openclaw-offline config validate`、`doctor` 通過
- [ ] proxy、devtunnel 服務已 enable（未 start）
- [ ] Teams 已公告維護時段
- [ ] 舊主機 Gateway / proxy / devtunnel 已停止並 disable
- [ ] 最後一次 rsync 完成、`chown` 完成
- [ ] 新 VM Gateway、proxy、devtunnel 啟動，`channels status --probe` 兩個帳號 works
- [ ] （情況 B）兩個 Azure Bot 的 Messaging endpoint 已更新
- [ ] 第 8 步驗收 1–9 全部通過
