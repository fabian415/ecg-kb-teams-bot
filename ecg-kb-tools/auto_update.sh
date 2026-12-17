#!/usr/bin/env bash
# ECG 知識庫自動更新：inbox 有新版 Excel → 轉檔 → VLM → 上傳圖片 → 檢查 → 更新 ecg-kb
#
# 用法：
# 兩份來源：
#   $INBOX/*.xlsx      ECG Project Status Update   → ecg_kb_builder.py → 01–08
#   $INBOX/plc/*.xlsx  ISG & ISG2 Product Life Cycle → plc_builder.py  → 09（沒放就只建 01–08）
# 任一份有變動就觸發，每次都建出完整的 01–09（update_kb.sh 是整批替換）。
#
#   ./auto_update.sh                 # 檢查 inbox，有新 Excel 才處理（給 systemd timer 用）
#   ./auto_update.sh --force         # Excel 沒變也重新處理
#   ./auto_update.sh --approve [run] # 人工確認後，把待確認的建置（或指定的 run）上線
#   ./auto_update.sh --status        # 顯示目前狀態
#
# 設定檔：$ECG_KB_PIPELINE/config.env（預設 ~/ecg-kb-pipeline/config.env），範例見 config.env.example
set -euo pipefail

TOOLS="$(cd "$(dirname "$0")" && pwd)"
PIPE="${ECG_KB_PIPELINE:-$HOME/ecg-kb-pipeline}"
CONFIG="$PIPE/config.env"

# ---------- 預設值（可在 config.env 覆寫） ----------
INBOX="$PIPE/inbox"
PLC_INBOX=""                # 留空 = $INBOX/plc
IMAGE_BASE_URL="https://eiot.blob.core.windows.net/product/images"
VLLM_URL=""                 # 留空 = 不跑 VLM，新圖表標示「尚未解析」
VLLM_MODEL=""
ECG_KB_BLOB_SAS_URL=""      # 留空 = 不上傳圖片；有新圖片時改成需要人工確認
APPLY_MODE="review"         # review：建好後等人工 --approve；auto：檢查通過就直接上線
KEEP_RUNS=10
STABLE_WAIT=15              # 秒；確認 Excel 已經寫完（大小不再變動）
NOTIFY_CMD=""               # 選用：通知指令，訊息從 stdin 傳入
SMOKE_TEST_QUESTION=""      # 選用：上線後問 ecg-kb 一個問題當煙霧測試
PY="$PIPE/venv/bin/python"

[[ -f "$CONFIG" ]] && source "$CONFIG"
export ECG_KB_BLOB_SAS_URL
PLC_INBOX="${PLC_INBOX:-$INBOX/plc}"
LIVE_WS="${ECG_KB_WS:-$HOME/.openclaw/workspace-ecg-kb}"

STATE="$PIPE/state"
RUNS="$PIPE/runs"
mkdir -p "$STATE" "$RUNS" "$INBOX" "$PLC_INBOX"
LOG="$PIPE/auto_update.log"

log()    { echo "[$(date '+%F %T')] $*" | tee -a "$LOG"; }
notify() {
  local msg="$1"
  { echo "===== $(date '+%F %T')"; echo "$msg"; } >> "$PIPE/notify.log"
  if [[ -n "$NOTIFY_CMD" ]]; then echo "$msg" | bash -c "$NOTIFY_CMD" || log "通知指令失敗"; fi
}
die() { log "❌ $*"; notify "❌ ECG 知識庫更新失敗：$*"; exit 1; }

[[ -x "$PY" ]] || die "找不到 Python 環境 $PY（請依 ecg-kb-update-guide.md 建立 venv）"

# 同一時間只跑一個
exec 9>"$PIPE/.lock"
flock -n 9 || { echo "另一個更新正在執行，略過。"; exit 0; }

apply_run() {
  local run="$1"
  [[ -d "$run/out/md_knowledge" ]] || die "找不到 $run/out/md_knowledge"
  local f
  for f in 09_ISG_Product_Lifecycle.md 09_ISG_Model_Index.md; do
    [[ ! -f "$LIVE_WS/knowledge/$f" || -f "$run/out/md_knowledge/$f" ]] \
      || die "線上有 $f，但 $(basename "$run") 沒有，上線會把它刪掉。請執行 $TOOLS/auto_update.sh --force 重新建置"
  done
  if [[ -n "$ECG_KB_BLOB_SAS_URL" ]]; then
    "$PY" -I "$TOOLS/upload_images.py" "$run/out" --state "$STATE/uploaded.json" >> "$run/upload.log" 2>&1 \
      || die "圖片上傳失敗，詳見 $run/upload.log"
    # 上傳成功：拿掉 validate.txt 裡建置當時「圖片不在 Blob 上」的提醒，改寫上傳結果
    "$PY" -I - "$run/validate.txt" "$run/upload.log" <<'PYEOF'
import re, sys
v, u = sys.argv[1], sys.argv[2]
lines = open(v, encoding="utf-8").read().splitlines()
out, skip = [], False
for ln in lines:
    if "張圖片不在 Blob 上" in ln:
        skip = True
        continue
    if skip and ln.startswith("      "):
        continue
    skip = False
    out.append(ln)
m = re.findall(r"需要上傳 (\d+) 張", open(u, encoding="utf-8").read())
if m and m[-1] != "0":
    out.append(f"  ☁️  已上傳 {m[-1]} 張圖片到 Blob")
open(v, "w", encoding="utf-8").write("\n".join(out) + "\n")
PYEOF
  fi
  if ! "$TOOLS/update_kb.sh" --src "$run/out/md_knowledge" > "$run/apply.log" 2>&1; then
    die "update_kb.sh 失敗，詳見 $run/apply.log"
  fi
  tee -a "$LOG" < "$run/apply.log"
  if [[ -f "$run/input_sha" ]]; then
    cp "$run/input_sha" "$STATE/last_applied_sha"
  else  # 舊版建置的 run 沒有 input_sha
    "$PY" -I -c "import json,sys;print(json.load(open(sys.argv[1]))['excel_sha256'])" \
      "$run/out/build_report.json" > "$STATE/last_applied_sha"
  fi
  echo "$run" > "$STATE/last_applied_run"
  rm -f "$STATE/pending_run"

  local smoke=""
  if [[ -n "$SMOKE_TEST_QUESTION" ]] && command -v openclaw >/dev/null; then
    smoke="$(timeout 180 openclaw agent --agent ecg-kb -m "$SMOKE_TEST_QUESTION" 2>&1 | tail -15 || true)"
    echo "$smoke" > "$run/smoke_test.txt"
  fi
  notify "✅ ECG 知識庫已更新（$(basename "$run")）
$(cat "$run/validate.txt")
${smoke:+
煙霧測試：$SMOKE_TEST_QUESTION
$smoke}"
  log "✅ 已上線：$run"
}

# ---------- --status ----------
if [[ "${1:-}" == "--status" ]]; then
  echo "pipeline：$PIPE（模式：$APPLY_MODE）"
  echo "最新 Excel：$(ls -1t "$INBOX"/*.xlsx 2>/dev/null | grep -v '/~\$' | head -1 || echo 無)"
  echo "最新 Product Life Cycle Excel：$(ls -1t "$PLC_INBOX"/*.xlsx 2>/dev/null | grep -v '/~\$' | head -1 || echo 無)"
  echo "已上線：$(cat "$STATE/last_applied_run" 2>/dev/null || echo 無)"
  if [[ -f "$STATE/pending_run" ]]; then
    echo "待確認：$(cat "$STATE/pending_run")"
    cat "$(cat "$STATE/pending_run")/validate.txt" 2>/dev/null || true
  fi
  exit 0
fi

# ---------- --approve ----------
if [[ "${1:-}" == "--approve" ]]; then
  RUN="${2:-$(cat "$STATE/pending_run" 2>/dev/null || true)}"
  [[ -n "$RUN" ]] || die "沒有待確認的建置"
  log "人工放行：$RUN"
  apply_run "$RUN"
  exit 0
fi

FORCE=0
[[ "${1:-}" == "--force" ]] && FORCE=1

# ---------- 找最新的 Excel ----------
EXCEL="$(ls -1t "$INBOX"/*.xlsx 2>/dev/null | grep -v '/~\$' | head -1 || true)"
[[ -n "$EXCEL" ]] || { echo "inbox 沒有 Excel：$INBOX"; exit 0; }

PLC_EXCEL="$(ls -1t "$PLC_INBOX"/*.xlsx 2>/dev/null | grep -v '/~\$' | head -1 || true)"
SOURCES=("$EXCEL")
[[ -n "$PLC_EXCEL" ]] && SOURCES+=("$PLC_EXCEL")

size1="$(stat -c %s "${SOURCES[@]}")"; sleep "$STABLE_WAIT"; size2="$(stat -c %s "${SOURCES[@]}")"
[[ "$size1" == "$size2" ]] || { log "Excel 還在寫入中，下次再處理：${SOURCES[*]}"; exit 0; }

SHA="$(sha256sum "$EXCEL" | cut -d' ' -f1)"
if [[ -n "$PLC_EXCEL" ]]; then  # 兩份一起算：任一份變動就會得到新的值
  SHA="$(echo "$SHA $(sha256sum "$PLC_EXCEL" | cut -d' ' -f1)" | sha256sum | cut -d' ' -f1)"
fi
if (( FORCE == 0 )); then
  [[ "$SHA" == "$(cat "$STATE/last_applied_sha" 2>/dev/null)" ]] && { echo "Excel 沒有變動，略過。"; exit 0; }
  [[ "$SHA" == "$(cat "$STATE/last_built_sha" 2>/dev/null)" ]] && { echo "這份 Excel 已經處理過（等待確認或曾失敗），略過。"; exit 0; }
fi
echo "$SHA" > "$STATE/last_built_sha"

# ---------- 建置 ----------
RUN="$RUNS/$(date +%Y%m%d-%H%M%S)"
mkdir -p "$RUN"
cp "$EXCEL" "$RUN/source.xlsx"
[[ -n "$PLC_EXCEL" ]] && cp "$PLC_EXCEL" "$RUN/source_plc.xlsx"
echo "$SHA" > "$RUN/input_sha"
log "開始處理 $(basename "$EXCEL")${PLC_EXCEL:+ ＋ $(basename "$PLC_EXCEL")} → $RUN"

VLM_ARGS=()
if [[ -n "$VLLM_URL" ]]; then
  VLM_ARGS=(--run-vlm --provider vllm --vllm-url "$VLLM_URL")
  [[ -n "$VLLM_MODEL" ]] && VLM_ARGS+=(--vllm-model "$VLLM_MODEL")
fi
"$PY" -I "$TOOLS/ecg_kb_builder.py" --excel "$RUN/source.xlsx" --out-dir "$RUN/out" \
  --base-url "$IMAGE_BASE_URL" --vlm-cache "$STATE/vlm_cache.json" "${VLM_ARGS[@]}" \
  > "$RUN/build.log" 2>&1 || die "轉檔失敗（Excel 版面可能改了），詳見 $RUN/build.log"
if [[ -n "$PLC_EXCEL" ]]; then
  "$PY" -I "$TOOLS/plc_builder.py" --excel "$RUN/source_plc.xlsx" --source-name "$(basename "$PLC_EXCEL")" \
    --out-dir "$RUN/out" --base-url "$IMAGE_BASE_URL" --vlm-cache "$STATE/vlm_cache.json" "${VLM_ARGS[@]}" \
    >> "$RUN/build.log" 2>&1 || die "Product Life Cycle 轉檔失敗（Excel 版面可能改了），詳見 $RUN/build.log"
fi

# ---------- 檢查 ----------
set +e
"$PY" -I "$TOOLS/validate_kb.py" "$RUN/out" --live "$LIVE_WS" --json "$RUN/validate.json" > "$RUN/validate.txt" 2>&1
VRC=$?
set -e
NEED_UPLOAD="$("$PY" -I "$TOOLS/upload_images.py" "$RUN/out" --state "$STATE/uploaded.json" --dry-run | head -1 | grep -o '需要上傳 [0-9]*' | grep -o '[0-9]*' || echo 0)"
if [[ "$NEED_UPLOAD" != "0" && -z "$ECG_KB_BLOB_SAS_URL" ]]; then
  {
    echo "  ⚠️  有 $NEED_UPLOAD 張圖片不在 Blob 上（或內容不同），上線後這些連結會打不開；"
    echo "      沒有設定 ECG_KB_BLOB_SAS_URL，請手動上傳到 $IMAGE_BASE_URL/ 底下相同路徑："
    "$PY" -I "$TOOLS/upload_images.py" "$RUN/out" --state "$STATE/uploaded.json" --dry-run \
      | sed -n "s#^  (dry-run) #        $RUN/out/images/#p"
    echo "      上傳後執行：$TOOLS/upload_images.py $RUN/out --state $STATE/uploaded.json --seed-from $RUN/out/images"
  } >> "$RUN/validate.txt"
  (( VRC == 0 )) && VRC=2
fi
"$TOOLS/update_kb.sh" --dry-run --src "$RUN/out/md_knowledge" > "$RUN/diff.txt" 2>&1 || true
cat "$RUN/validate.txt" | tee -a "$LOG"

if (( VRC == 1 )); then
  die "檢查不通過，沒有更新（$RUN/validate.txt）
$(cat "$RUN/validate.txt")"
fi

if [[ "$APPLY_MODE" == "auto" && $VRC -eq 0 ]]; then
  apply_run "$RUN"
else
  echo "$RUN" > "$STATE/pending_run"
  notify "📝 新版 ECG 知識庫已建好，等待確認（$(basename "$RUN")）
$(cat "$RUN/validate.txt")

確認無誤後執行：$TOOLS/auto_update.sh --approve"
  log "等待人工確認：$TOOLS/auto_update.sh --approve"
fi

# ---------- 清理舊的 run（保留最近 KEEP_RUNS 份；待確認與已上線的不刪） ----------
keep=("$(cat "$STATE/pending_run" 2>/dev/null || true)" "$(cat "$STATE/last_applied_run" 2>/dev/null || true)")
ls -1d "$RUNS"/*/ 2>/dev/null | sed 's#/$##' | sort | head -n -"$KEEP_RUNS" | while read -r d; do
  [[ " ${keep[*]} " == *" $d "* ]] || rm -rf "$d"
done
