#!/usr/bin/env bash
# 更新 ECG 專案助理（ecg-kb）的知識庫：
#   1. 從來源資料夾複製 *.md 到 agent workspace 的 knowledge/
#   2. 重建 INDEX.md（型號與章節的檔案行號索引）
#   3. 先備份舊版本，更新失敗不會動到現有資料
#
# 不需要停止 Gateway；更新後新開的對話就會讀到新資料。
#
# 用法：
#   ./update_kb.sh              # 更新
#   ./update_kb.sh --dry-run    # 只列出會有哪些變動，不實際更新
#   ./update_kb.sh --rollback   # 還原到上一次備份
#   ./update_kb.sh --src <dir>  # 指定其他來源資料夾
#
# 環境變數：KEEP_BACKUPS（保留幾份備份，預設 5）、ECG_KB_WS、ECG_KB_BACKUPS（測試用）
set -euo pipefail

TOOLS_DIR="$(cd "$(dirname "$0")" && pwd)"
SRC="$TOOLS_DIR/../ECG_Copilot_Studio_Full_With_Images/md_knowledge"
WS="${ECG_KB_WS:-$HOME/.openclaw/workspace-ecg-kb}"
# 備份放在 workspace 外面，避免 agent 讀到舊資料
BACKUP_ROOT="${ECG_KB_BACKUPS:-$HOME/.openclaw/ecg-kb-backups}"
KEEP_BACKUPS="${KEEP_BACKUPS:-5}"
MODE=update

while [[ $# -gt 0 ]]; do
  case "$1" in
    --dry-run)  MODE=dry-run ;;
    --rollback) MODE=rollback ;;
    --src)      SRC="$2"; shift ;;
    -h|--help)  sed -n '2,16p' "$0"; exit 0 ;;
    *) echo "未知參數：$1（用 --help 查看用法）" >&2; exit 1 ;;
  esac
  shift
done

die() { echo "❌ $*" >&2; exit 1; }
model_count() { grep -c '^- \*\*' "$1" 2>/dev/null || echo 0; }

[[ -d "$WS" ]] || die "找不到 agent workspace：$WS（ecg-kb 還沒建立？）"

# ---------- 還原 ----------
if [[ "$MODE" == rollback ]]; then
  LAST="$(ls -1d "$BACKUP_ROOT"/*/ 2>/dev/null | sort | tail -1 || true)"
  [[ -n "$LAST" ]] || die "沒有可用的備份（$BACKUP_ROOT）"
  echo "還原備份：$LAST"
  rm -rf "$WS/knowledge" "$WS/INDEX.md"
  cp -r "$LAST/knowledge" "$WS/knowledge"
  cp "$LAST/INDEX.md" "$WS/INDEX.md"
  rm -rf "$LAST"
  echo "✅ 已還原（型號數：$(model_count "$WS/INDEX.md")）"
  exit 0
fi

# ---------- 檢查來源 ----------
[[ -d "$SRC" ]] || die "找不到來源資料夾：$SRC"
SRC="$(cd "$SRC" && pwd)"
shopt -s nullglob
SRC_FILES=("$SRC"/*.md)
(( ${#SRC_FILES[@]} > 0 )) || die "來源資料夾裡沒有 .md 檔：$SRC"

for f in "${SRC_FILES[@]}"; do
  [[ -s "$f" ]] || die "來源檔案是空的：$(basename "$f")"
  iconv -f UTF-8 -t UTF-8 "$f" >/dev/null 2>&1 || die "來源檔案不是 UTF-8：$(basename "$f")"
done

if grep -l '{{IMAGE_BASE_URL}}' "${SRC_FILES[@]}" >/dev/null 2>&1; then
  echo "⚠️  有檔案還留著 {{IMAGE_BASE_URL}}，圖片連結會失效："
  grep -l '{{IMAGE_BASE_URL}}' "${SRC_FILES[@]}" | xargs -n1 basename | sed 's/^/     /'
  echo "    建議先執行 sync_images_and_vlm.py --base-url <圖片網址>"
fi

# ---------- 比對差異 ----------
echo "來源：$SRC"
echo "目的：$WS/knowledge"
CHANGED=0
for f in "${SRC_FILES[@]}"; do
  n="$(basename "$f")"
  if [[ ! -f "$WS/knowledge/$n" ]]; then echo "  ＋ 新增 $n"; CHANGED=1
  elif ! cmp -s "$f" "$WS/knowledge/$n"; then
    echo "  ～ 更新 $n（$(wc -l < "$WS/knowledge/$n") → $(wc -l < "$f") 行）"; CHANGED=1
  fi
done
for f in "$WS"/knowledge/*.md; do
  n="$(basename "$f")"
  [[ -f "$SRC/$n" ]] || { echo "  － 移除 $n"; CHANGED=1; }
done

if (( CHANGED == 0 )); then
  echo "✅ 知識庫已經是最新的，不需要更新。"
  exit 0
fi
if [[ "$MODE" == dry-run ]]; then
  echo "（dry-run：沒有實際更新）"
  exit 0
fi

# ---------- 在暫存區建好新版本 ----------
TS="$(date +%Y%m%d-%H%M%S)"
STAGE="$(mktemp -d "${TMPDIR:-/tmp}/ecg-kb-stage.XXXXXX")"
trap 'rm -rf "$STAGE"' EXIT
mkdir "$STAGE/knowledge"
cp "${SRC_FILES[@]}" "$STAGE/knowledge/"
python3 -I "$TOOLS_DIR/build_index.py" "$STAGE/knowledge" "$STAGE/INDEX.md" >/dev/null \
  || die "INDEX.md 建立失敗，現有資料沒有變動"
NEW_MODELS="$(model_count "$STAGE/INDEX.md")"
(( NEW_MODELS > 0 )) || die "新索引裡沒有任何型號，可能是來源格式改了；現有資料沒有變動"

# ---------- 備份舊版本後替換 ----------
OLD_MODELS="$(model_count "$WS/INDEX.md")"
mkdir -p "$BACKUP_ROOT/$TS"
cp -r "$WS/knowledge" "$BACKUP_ROOT/$TS/knowledge"
[[ -f "$WS/INDEX.md" ]] && cp "$WS/INDEX.md" "$BACKUP_ROOT/$TS/INDEX.md"

rm -rf "$WS/knowledge.new"
cp -r "$STAGE/knowledge" "$WS/knowledge.new"
cp "$STAGE/INDEX.md" "$WS/INDEX.md.new"
rm -rf "$WS/knowledge"
mv "$WS/knowledge.new" "$WS/knowledge"
mv "$WS/INDEX.md.new" "$WS/INDEX.md"

# 只保留最近幾份備份
ls -1d "$BACKUP_ROOT"/*/ | sort | head -n -"$KEEP_BACKUPS" | xargs -r rm -rf

echo "✅ 更新完成：${#SRC_FILES[@]} 個檔案，型號數 $OLD_MODELS → $NEW_MODELS"
echo "   備份：$BACKUP_ROOT/$TS（還原請執行 $0 --rollback）"
echo "   不需要重啟 Gateway；新開的對話就會使用新資料。"
