#!/usr/bin/env python3
"""修補 OpenClaw msteams 外掛：讓 presentation 卡片支援 table 區塊（轉成 Adaptive Card 1.5 的 Table），
以及圖片（內容剛好是 ![說明](https://…) 的 text 區塊會轉成 Image）。

為什麼需要：msteams 外掛（2026.11.13）的 buildMSTeamsPresentationCard 只處理 text / context /
divider / buttons，遇到 table 會被 SDK 退回成純文字。Adaptive Card 1.5 本身支援 Table，
所以補上這段轉換，並在能力表宣告 tables: true。

用法：
    python3 -I patch_msteams_tables.py          # 套用（已套用過會略過）
    python3 -I patch_msteams_tables.py --check  # 只檢查是否已套用
    python3 -I patch_msteams_tables.py --revert # 從備份還原

套用或還原後要重啟 Gateway：openclaw gateway restart
`openclaw update` 或重新安裝 msteams 外掛後，修補會被覆蓋，重跑本腳本即可。
"""
import glob
import shutil
import sys
from pathlib import Path

MARKER = "/* ecg-kb-tables-patch v3 */"
MARKER_ANY = "/* ecg-kb-tables-patch v"
SETUP_DIR = Path.home() / ".openclaw" / "extensions" / "msteams" / "dist" / ".setup"

CAP_OLD = "\tcontext: true,\n\tdivider: true,\n"
CAP_NEW = "\tcontext: true,\n\tdivider: true,\n\ttables: true, " + MARKER + "\n"

LOOP_ANCHOR = '\t\tif (block.type === "buttons") for (const button of block.buttons) {'
TEXT_ANCHOR = '\t\tif (block.type === "text" || block.type === "context") {'
IMAGE_CODE = '''\t\tif (block.type === "text") { ''' + MARKER + '''
\t\t\tconst im = /^!\\[([^\\]]*)\\]\\((https:\\/\\/[^)\\s]+)\\)$/.exec(String(block.text ?? "").trim());
\t\t\tif (im) {
\t\t\t\tbody.push({ type: "Image", url: im[2], altText: im[1] || "image", size: "Auto", horizontalAlignment: "Center", spacing: "Medium" });
\t\t\t\tcontinue;
\t\t\t}
\t\t}
'''
TABLE_CODE = '''\t\tif (block.type === "table") { ''' + MARKER + '''
\t\t\tconst cellText = (v) => String(v ?? "");
\t\t\tconst cols = Math.max(block.headers?.length ?? 0, ...(block.rows ?? []).map((r) => r.length));
\t\t\tif (block.caption) body.push({ type: "TextBlock", text: `**${block.caption}**`, wrap: true, spacing: "Medium" });
\t\t\tconst mkRow = (cells, header) => ({
\t\t\t\ttype: "TableRow",
\t\t\t\t...header ? { style: "accent" } : {},
\t\t\t\tcells: Array.from({ length: cols }, (_, i) => ({
\t\t\t\t\ttype: "TableCell",
\t\t\t\t\titems: [{ type: "TextBlock", text: cellText(cells[i]), wrap: true, ...header || i === block.rowHeaderColumnIndex ? { weight: "Bolder" } : {} }]
\t\t\t\t}))
\t\t\t});
\t\t\tbody.push({
\t\t\t\ttype: "Table",
\t\t\t\tfirstRowAsHeaders: Boolean(block.headers?.length),
\t\t\t\tshowGridLines: true,
\t\t\t\tgridStyle: "accent",
\t\t\t\tcolumns: Array.from({ length: cols }, (_, i) => ({ width: i === 0 ? 2 : 3 })),
\t\t\t\trows: [...block.headers?.length ? [mkRow(block.headers, true)] : [], ...(block.rows ?? []).map((r) => mkRow(r, false))]
\t\t\t});
\t\t\tcontinue;
\t\t}
'''

VER_OLD = '\t\ttype: "AdaptiveCard",\n\t\tversion: "1.4",\n\t\tbody,\n'
VER_NEW = '\t\ttype: "AdaptiveCard",\n\t\tversion: "1.5",\n\t\tmsteams: { width: "Full" }, ' + MARKER + '\n\t\tbody,\n'


def find_target() -> Path:
    files = [Path(p) for p in glob.glob(str(SETUP_DIR / "presentation-*.cjs")) if not p.endswith(".bak")]
    files = [f for f in files if "function buildMSTeamsPresentationCard" in f.read_text(encoding="utf-8")]
    if len(files) != 1:
        sys.exit(f"找不到唯一的 presentation-*.cjs（找到 {len(files)} 個）：{SETUP_DIR}")
    return files[0]


def main() -> None:
    target = find_target()
    backup = target.with_suffix(target.suffix + ".bak-before-tables")
    text = target.read_text(encoding="utf-8")
    applied = MARKER in text
    if not applied and MARKER_ANY in text:
        # 舊版修補：先從備份還原再套用新版
        if not backup.exists():
            sys.exit("偵測到舊版修補但沒有備份檔，無法升級")
        if "--check" in sys.argv:
            print(f"{target.name}: 已套用舊版，需要升級")
            return
        shutil.copy2(backup, target)
        text = target.read_text(encoding="utf-8")
        print("偵測到舊版修補，已從備份還原，接著套用新版")

    if "--check" in sys.argv:
        print(f"{target.name}: {'已套用' if applied else '未套用'}")
        return
    if "--revert" in sys.argv:
        if not backup.exists():
            sys.exit("沒有備份檔，無法還原")
        shutil.copy2(backup, target)
        print(f"已從備份還原：{target}")
        return
    if applied:
        print(f"已套用過，略過：{target}")
        return

    for name, old in (("capabilities", CAP_OLD), ("block loop", LOOP_ANCHOR), ("text block", TEXT_ANCHOR), ("card version", VER_OLD)):
        if text.count(old) != 1:
            sys.exit(f"外掛程式碼和預期不同（{name}），可能是新版 OpenClaw，請重新檢查後再修補。沒有修改任何檔案。")

    text = (text.replace(CAP_OLD, CAP_NEW).replace(LOOP_ANCHOR, TABLE_CODE + LOOP_ANCHOR)
            .replace(TEXT_ANCHOR, IMAGE_CODE + TEXT_ANCHOR).replace(VER_OLD, VER_NEW))
    if not backup.exists():
        shutil.copy2(target, backup)
    target.write_text(text, encoding="utf-8")
    print(f"已套用：{target}\n備份：{backup}\n請執行 openclaw gateway restart")


if __name__ == "__main__":
    main()
