# ECG 專案助理（ecg-kb）知識庫更新流程

## 概要

ECG 專案助理是 OpenClaw 上的 agent（id：`ecg-kb`），根據一份唯讀的 Markdown 知識庫回答 ECG 產品問題。主 agent（`main`）收到 ECG 產品問題時，會把問題交給它查詢（sub-agent）。

資料流向：

```
「ECG Project Status Update」Excel        「ISG & ISG2 Product Life Cycle」Excel
  放進 ~/ecg-kb-pipeline/inbox/             放進 ~/ecg-kb-pipeline/inbox/plc/
        │                                         │
        └────────────────────┬────────────────────┘
                             ▼
auto_update.sh（systemd timer 每 30 分鐘檢查一次；兩份 Excel 都沒變就跳過）
  ① ecg_kb_builder.py   ECG Excel → 01–08 md + 圖片（純 Python）
     plc_builder.py      Product Life Cycle Excel → 09 兩份 md + 圖片（純 Python）
  ② 本地 vLLM            只解析新的或改過的簡報/圖表（以圖片 md5 快取）
  ③ upload_images.py    只上傳新的或改過的圖片到 Azure Blob
  ④ validate_kb.py      檢查關卡 + 和線上版本的差異摘要
  ⑤ update_kb.sh        備份 → 整批替換 → 重建 INDEX.md（可 --rollback）
        ▼
~/.openclaw/workspace-ecg-kb/knowledge/*.md + INDEX.md     ← agent 實際讀取的資料
```

`INDEX.md` 和 `knowledge/*.md` 都是腳本產生的，**不要手動編輯**；要改內容請改 Excel。

## 相關路徑

| 項目 | 路徑 |
|---|---|
| 更新工具 | `~/workspace/advantech-project-update-3/ecg-kb-tools/` |
| 自動更新工作區 | `~/ecg-kb-pipeline/`（`inbox/`、`state/`、`runs/`、`config.env`、`venv/`） |
| 每次建置的結果 | `~/ecg-kb-pipeline/runs/<時間>/`（`source.xlsx`、`out/`、各步驟 log、`validate.txt`） |
| VLM 快取 | `~/ecg-kb-pipeline/state/vlm_cache.json`（key = 圖片 md5） |
| agent workspace | `~/.openclaw/workspace-ecg-kb/` |
| 備份 | `~/.openclaw/ecg-kb-backups/<時間>/`（保留最近 5 份） |
| 舊版手動來源 | `~/workspace/advantech-project-update-3/ECG_Copilot_Studio_Full_With_Images/md_knowledge/` |

## 自動更新（建議）

### 第一次設定

```bash
T=~/workspace/advantech-project-update-3/ecg-kb-tools
P=~/ecg-kb-pipeline
mkdir -p $P/inbox $P/state
python3 -m venv $P/venv && $P/venv/bin/pip install -r $T/requirements.txt
cp $T/config.env.example $P/config.env      # 依需要修改（vLLM、SAS、APPLY_MODE）

# 沿用舊版的 VLM 結果（106 張圖都不必重跑）
$P/venv/bin/python -I $T/ecg_kb_builder.py --import-cache $T/../ECG_Copilot_Studio_Full_With_Images \
  --vlm-cache $P/state/vlm_cache.json

# 標記 Blob 上已經有的圖片（需要一次建置結果，用最新 Excel 跑一次即可）
$P/venv/bin/python -I $T/ecg_kb_builder.py --excel <Excel> --out-dir /tmp/ecg-seed --base-url https://eiot.blob.core.windows.net/product/images
$P/venv/bin/python -I $T/upload_images.py /tmp/ecg-seed --state $P/state/uploaded.json \
  --seed-from $T/../ECG_Copilot_Studio_Full_With_Images/images

# 啟用排程（systemd user timer）
mkdir -p ~/.config/systemd/user && cp $T/systemd/ecg-kb-update.* ~/.config/systemd/user/
systemctl --user daemon-reload && systemctl --user enable --now ecg-kb-update.timer
loginctl enable-linger $USER    # 沒登入時 timer 也會跑
```

### 平常的操作

1. 把新版 Excel 放進對應的資料夾（檔名不限，各自取最新修改的那份）：
   - ECG Project Status Update → `~/ecg-kb-pipeline/inbox/`
   - ISG & ISG2 Product Life Cycle（每季）→ `~/ecg-kb-pipeline/inbox/plc/`

   只換其中一份就好，另一份留著不動；每次都會用兩份建出完整的 01–09。
2. 最多 30 分鐘內會自動處理；想立刻跑：`./auto_update.sh`。
3. `APPLY_MODE="review"`（預設）時，建好後會停在「待確認」：

   ```bash
   ./auto_update.sh --status                 # 看差異摘要
   cat ~/ecg-kb-pipeline/runs/<時間>/diff.txt  # 哪些檔案有變
   ./auto_update.sh --approve                # 確認後上線
   ```

   前幾次建議都用 review；穩定後可改成 `APPLY_MODE="auto"`，檢查全數通過就直接上線，有疑慮的仍會停下來等確認。
4. 通知記錄在 `~/ecg-kb-pipeline/notify.log`；設定 `NOTIFY_CMD` 可轉寄到信箱或 Teams。

### ISG & ISG2 Product Life Cycle（09）

`plc_builder.py` 從這份 Excel 產生兩個檔案：

| 檔案 | 內容 |
|---|---|
| `09_ISG_Product_Lifecycle.md` | 名詞定義、每個型號一行的生命週期資料、比較圖的 VLM 解析、History |
| `09_ISG_Model_Index.md` | 型號 → 上面那份檔案的行號（型號很多，不放進 `INDEX.md`，避免 `INDEX.md` 大到 agent 讀不完） |

- 四個分頁都要在，名稱不能改：`History`、`IPC, Server, ITS, IVS, ECU,AIR`、`Terminology`、`IPC,MIPC Product  Lifecycle`（Product 後面是兩個空格）。
- 主表用表頭文字找欄位（`Model Name`、`Category`、`Phase In`、`LTB`…），欄位位置移動沒關係，改名要調整 `plc_builder.py` 的 `COLUMNS`。
- Excel 裡隱藏（收合）的列也會收錄。
- 09 上線後，`inbox/plc/` 要一直留著至少一份 Excel；清空的話建置會被擋下，避免把 09 從知識庫刪掉。

### 檢查關卡會擋下什麼

| 結果 | 情況 | 處理 |
|---|---|---|
| ❌ 不通過，不更新 | 轉檔失敗（找不到 `Model`、`Model Name` 或表頭文字、缺分頁）、缺檔、非 UTF-8、還有 `{{IMAGE_BASE_URL}}` | 看 `runs/<時間>/build.log`；多半是 Excel 版面改了，要調整 `ecg_kb_builder.py` 的 `LAYOUT` |
| ❌ 不通過，不更新 | 線上已有 09，但這次建置沒有 09 | 確認 `inbox/plc/` 裡有 Product Life Cycle 的 Excel |
| ⚠️ 需要人工確認 | 09 型號列減少超過 5%、型號數減少超過 5%、某檔案縮小超過 30%、出現沒設定過的新分頁、有新圖片但沒設定 SAS 無法上傳 | 確認是預期的變動就 `--approve` |
| ℹ️ 提示 | 有圖表還沒 VLM 解析、Excel 內有壞圖 | 不影響上線 |

### Excel 版面改了怎麼辦

轉換規則集中在 `ecg_kb_builder.py` 開頭的 `LAYOUT`：每個分頁對應哪份檔案、用哪種轉換（`table` 一般表格／`npi` 型號時程卡片／`spec` 規格選型卡片），以及用來定位表頭的文字。新增分頁：在 `LAYOUT` 加一行；不需要的分頁：加進 `IGNORED_SHEETS`。

## 手動更新步驟（舊流程，仍可使用）

> ⚠️ 舊版的 `md_knowledge/` 來源資料夾沒有 09，直接跑 `./update_kb.sh` 會把 09 從知識庫移除（`--dry-run` 會顯示「－ 移除 09_…」）。日常更新請用 `auto_update.sh`。

### 1. 放入新資料

把新產生的 `.md` 檔整批放進 `md_knowledge/`，覆蓋舊檔。

- 檔名可以改，也可以增加或減少檔案，腳本會自動偵測。
- 新版不需要的舊檔要刪掉，否則會一直留在知識庫裡。
- 檔案必須是 UTF-8 編碼。

### 2. 處理圖片連結（視情況）

如果新的 `.md` 裡還有 `{{IMAGE_BASE_URL}}` 佔位字串，代表建置時沒給圖片網址，請帶 `--base-url` 重新建置：

```bash
python3 ecg_kb_builder.py --excel <Excel> --out-dir <輸出資料夾> --base-url "https://eiot.blob.core.windows.net/product/images"
```

新增的圖片要上傳到同一個圖片位置，連結才打得開。

> 不確定有沒有佔位字串也沒關係，第 3 步的腳本會提醒。

### 3. 預覽變動

```bash
cd ~/workspace/advantech-project-update-3/ecg-kb-tools
./update_kb.sh --dry-run
```

輸出範例：

```
  ～ 更新 03_Platform_Roadmap_and_NPI.md（1288 → 1291 行）
  ＋ 新增 09_New.md
  － 移除 02_Marketing_Materials.md
（dry-run：沒有實際更新）
```

檢查重點：

- `＋ 新增`、`～ 更新`：正常。
- `－ 移除`：確認這個檔案真的要拿掉。
- 如果顯示「知識庫已經是最新的」，代表來源沒有變動，不需要更新。

### 4. 正式更新

```bash
./update_kb.sh
```

完成時會顯示：

```
✅ 更新完成：8 個檔案，型號數 791 → 805
   備份：~/.openclaw/ecg-kb-backups/20261214-150716（還原請執行 ./update_kb.sh --rollback）
```

> ⚠️ 如果型號數大幅減少，可能是漏放檔案，或來源格式改了。請先檢查，必要時執行還原。

### 5. 驗證

挑一個這次有更新的型號，直接問 agent：

```bash
openclaw agent --agent ecg-kb -m "AIMB-xxx 的 MP 時程是？"
```

確認回答內容是新資料，並且附有出處（檔名和行號）。

## 還原

```bash
./update_kb.sh --rollback
```

- 每執行一次，往前還原一個版本。
- 最多可以回到最近 5 次更新前的狀態。

## 常見問題

**Q：更新後要重啟 Gateway 嗎？**
不用。新開的對話就會讀到新資料。進行中的對話不一定會重新讀檔，必要時請開新對話。

**Q：要改 agent 的設定或 `AGENTS.md` 嗎？**
一般更新不用。但如果新增了一份**全新類型**的檔案（例如價格表），要在 `~/.openclaw/workspace-ecg-kb/AGENTS.md` 的「知識庫內容」表格補一行，說明這份檔案能回答哪些問題，agent 才知道要去查它。

**Q：腳本中途失敗會不會弄壞資料？**
不會。腳本先在暫存區建好新版本，確認索引正常（至少抓到一個型號）後，才備份舊資料並替換。失敗時現有資料不會變動。

**Q：腳本報錯怎麼辦？**

| 錯誤訊息 | 原因與處理 |
|---|---|
| 找不到來源資料夾 | 確認 `md_knowledge/` 路徑，或用 `--src <資料夾>` 指定 |
| 來源資料夾裡沒有 .md 檔 | 新資料沒放進去，或副檔名不是 `.md` |
| 來源檔案是空的 / 不是 UTF-8 | 重新轉檔，存成 UTF-8 |
| 新索引裡沒有任何型號 | 來源格式可能大幅改變，請聯絡維護者檢查 `build_index.py` |
| 找不到 agent workspace | `ecg-kb` agent 不存在，需要重新建立 |

## 指令速查

| 指令 | 用途 |
|---|---|
| `./auto_update.sh` | 檢查 inbox，有新 Excel 就建置（review 模式會停在待確認） |
| `./auto_update.sh --status` | 顯示待確認的建置與差異摘要 |
| `./auto_update.sh --approve` | 把待確認的建置上線 |
| `./auto_update.sh --force` | Excel 沒變也重新建置 |
| `./update_kb.sh --dry-run` | 預覽變動，不實際更新 |
| `./update_kb.sh` | 更新知識庫 |
| `./update_kb.sh --rollback` | 還原到上一版 |
| `./update_kb.sh --src <dir>` | 使用其他來源資料夾 |
| `KEEP_BACKUPS=10 ./update_kb.sh` | 更新並保留最近 10 份備份 |
| `./update_kb.sh --help` | 顯示用法 |
