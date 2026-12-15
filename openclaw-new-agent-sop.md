# OpenClaw 新增 Agent 操作 SOP

> 適用版本：OpenClaw 2026.11.13
> 官方文件：https://docs.openclaw.ai/cli/agents

## 0. 事前準備

1. **決定 agent id**：用小寫英數字加 `-`，例如 `sales-bot`。workspace 和狀態目錄會用這個 id 命名。
2. **備份設定檔**：

   ```bash
   cp ~/.openclaw/openclaw.json ~/.openclaw/openclaw.json.bak-before-sales-bot-$(date +%Y%m%d-%H%M%S)
   ```

3. **確認可用的模型 id**：可以參考現有 agent 使用的模型。

   ```bash
   openclaw agents list
   ```

4. **停止 Gateway**：`agents add` 等修改狀態的指令只能在離線狀態下執行。如果 Gateway 還在運行，會出現 `This operation requires exclusive offline state ownership` 錯誤。

   ```bash
   openclaw gateway stop --force   # 以系統服務執行時需要 --force
   openclaw gateway status     # 確認 Runtime 已經不是 running
   ```

   > 停止期間，所有 agent 都不會回覆訊息（例如 Teams bot 會暫時離線），請選在不影響使用者的時間操作。第 1～4 步做完後，再到第 5 步重新啟動 Gateway。

## 1. 建立 Agent

**互動式（第一次建議用這個）：**

```bash
openclaw agents add sales-bot
```

**非互動式（適合寫進腳本）：**

```bash
openclaw agents add sales-bot \
  --workspace ~/.openclaw/workspace-sales-bot \
  --model <model-id> \
  --non-interactive
```

| 參數 | 說明 |
|---|---|
| `--workspace <dir>` | workspace 目錄。非互動模式必填，有給 `--role` 時可省略 |
| `--model <id>` | 這個 agent 要用的模型 |
| `--role <role>` | 套用預設角色範本：`coordinator` / `researcher` / `writer` / `reviewer` |
| `--bind <channel[:accountId]>` | 建立時同時綁定通道，可重複使用（也可以留到第 4 步再做） |
| `--agent-dir <dir>` | 自訂狀態目錄，預設是 `~/.openclaw/agents/<id>/agent` |
| `--json` | 以 JSON 格式輸出結果 |

建立完成後會產生：

- workspace：`~/.openclaw/workspace-<id>/`
- 狀態與認證目錄：`~/.openclaw/agents/<id>/agent`
- `~/.openclaw/openclaw.json` 的 agents 清單會多一筆

## 2. 設定人格與行為

編輯 workspace 裡的檔案：

| 檔案 | 用途 |
|---|---|
| `IDENTITY.md` | 名字、emoji、形象 |
| `SOUL.md` | 個性、語氣、價值觀 |
| `AGENTS.md` | 工作規則、做事流程、要做與不做的事（最重要） |
| `USER.md` | 服務對象的背景資料 |
| `memory/` | 長期記憶 |

> 撰寫時可以參考現有 agent 的 workspace，例如 `~/.openclaw/workspace-product-watch/`。

## 3. 設定身分顯示

```bash
# 直接指定
openclaw agents set-identity --agent sales-bot --name "業務小幫手" --emoji "💼"

# 或從 IDENTITY.md 讀取
openclaw agents set-identity --agent sales-bot --from-identity
```

可用的參數還有 `--avatar`（workspace 路徑、http(s) URL 或 data URI）和 `--theme`。

## 4. 綁定通道路由

路由規則決定哪些訊息會交給這個 agent。

```bash
openclaw agents bind --agent sales-bot --bind msteams:<accountId>
openclaw agents bindings            # 確認目前的路由規則
```

> ⚠️ **注意：同一個通道帳號不要綁給兩個 agent。**
> 綁定前先用 `openclaw agents bindings` 檢查目標通道是否已經被其他 agent 佔用。
> 如果已被佔用，可以：
> - 讓新 agent 改用另一個通道帳號或另一個通道；或
> - 先解除舊的綁定：`openclaw agents unbind --agent <舊 agent> ...`（參數請用 `--help` 查詢）
>
> 沒有綁定任何通道的 agent，只有在被呼叫或當成 sub-agent 時才會運作。

## 5. 啟動 Gateway 讓設定生效

```bash
openclaw gateway start
openclaw gateway status             # 確認 Runtime: running、Connectivity check: ok
openclaw channels status --probe    # 檢查通道連線是否正常
```

## 6. 驗證

1. 執行以下指令，確認新 agent 的 Workspace、Model、Routing 都正確：

   ```bash
   openclaw agents list --bindings
   ```

2. 從綁定的通道（例如 Teams）傳一則測試訊息，確認是新 agent 用新的人格回覆。
3. 如果有問題，到 `~/.openclaw/logs/` 查看 log。

## 7. 回滾

**刪除 agent**（會一併清掉 workspace 和狀態）：

```bash
openclaw gateway stop --force
openclaw agents delete sales-bot
openclaw gateway start
```

**還原設定檔**：

```bash
openclaw gateway stop --force
cp ~/.openclaw/openclaw.json.bak-before-<id>-<時間戳> ~/.openclaw/openclaw.json
openclaw gateway start
```

## 附錄：常用指令速查

| 指令 | 用途 |
|---|---|
| `openclaw agents list [--bindings] [--tree]` | 列出所有 agent |
| `openclaw agents add <name>` | 新增 agent |
| `openclaw agents set-identity --agent <id> ...` | 設定名稱、emoji、頭像 |
| `openclaw agents bind --agent <id> --bind <ch[:acct]>` | 新增路由綁定 |
| `openclaw agents unbind --agent <id> ...` | 移除路由綁定 |
| `openclaw agents bindings [--agent <id>]` | 列出路由規則 |
| `openclaw agents delete <id>` | 刪除 agent |
| `openclaw agents team create` | 用內建範本一次建立 coordinator 和多個 specialist |
| `openclaw gateway stop` / `start` | 停止／啟動 Gateway（修改 agent 前後使用） |
| `openclaw gateway restart` | 重啟 Gateway |
