# ECG 專案助理（ecg-kb）知識庫更新流程

## 概要

ECG 專案助理是 OpenClaw 上的 agent（id：`ecg-kb`），根據一份唯讀的 Markdown 知識庫回答 ECG 產品問題。主 agent（`main`）收到 ECG 產品問題時，會把問題交給它查詢（sub-agent）。

資料流向：

```
PM 維護的「ECG Project Status Update」Excel
        │  （轉檔，沿用原本的做法，不在本工具範圍內）
        ▼
ECG_Copilot_Studio_Full_With_Images/md_knowledge/*.md     ← 來源
        │  ecg-kb-tools/update_kb.sh
        ▼
~/.openclaw/workspace-ecg-kb/knowledge/*.md + INDEX.md     ← agent 實際讀取的資料
```

`INDEX.md` 是腳本自動產生的索引，記錄每個型號和章節在哪個檔案的哪一行，讓 agent 只讀需要的段落。**不要手動編輯。**

## 相關路徑

| 項目 | 路徑 |
|---|---|
| 來源資料夾 | `~/workspace/advantech-project-update-3/ECG_Copilot_Studio_Full_With_Images/md_knowledge/` |
| 更新工具 | `~/workspace/advantech-project-update-3/ecg-kb-tools/` |
| agent workspace | `~/.openclaw/workspace-ecg-kb/` |
| 備份 | `~/.openclaw/ecg-kb-backups/<時間>/`（保留最近 5 份） |

## 更新步驟

### 1. 放入新資料

把新產生的 `.md` 檔整批放進 `md_knowledge/`，覆蓋舊檔。

- 檔名可以改，也可以增加或減少檔案，腳本會自動偵測。
- 新版不需要的舊檔要刪掉，否則會一直留在知識庫裡。
- 檔案必須是 UTF-8 編碼。

### 2. 處理圖片連結（視情況）

如果新的 `.md` 裡還有 `{{IMAGE_BASE_URL}}` 佔位字串，先替換成實際的圖片網址：

```bash
cd ~/workspace/advantech-project-update-3/ECG_Copilot_Studio_Full_With_Images
python3 sync_images_and_vlm.py --base-url "https://eiot.blob.core.windows.net/product/images"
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
| `./update_kb.sh --dry-run` | 預覽變動，不實際更新 |
| `./update_kb.sh` | 更新知識庫 |
| `./update_kb.sh --rollback` | 還原到上一版 |
| `./update_kb.sh --src <dir>` | 使用其他來源資料夾 |
| `KEEP_BACKUPS=10 ./update_kb.sh` | 更新並保留最近 10 份備份 |
| `./update_kb.sh --help` | 顯示用法 |
