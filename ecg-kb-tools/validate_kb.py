#!/usr/bin/env python3
"""
檢查新建好的知識庫能不能上線，並列出和線上版本的差異。

用法：
  python3 -I validate_kb.py <新版 out-dir> [--live ~/.openclaw/workspace-ecg-kb] [--max-drop 0.05] [--json out.json]

結束代碼：
  0  通過
  1  不通過（缺檔、格式錯、還有 {{IMAGE_BASE_URL}} 等），不要上線
  2  需要人工確認（型號數或檔案大小明顯減少）
"""
import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
REQUIRED = [
    "01_PM_Windows_and_News.md",
    "02_Marketing_Materials.md",
    "03_Platform_Roadmap_and_NPI.md",
    "04_Lifecycle_and_EOL.md",
    "05_Spec_Guide_AIMB_ESBC.md",
    "06_Spec_Guide_SOM_RISC.md",
    "07_SOM_SKU_Perf_Power.md",
    "08_Visual_Slides_and_Roadmaps.md",
]
# 由 plc_builder.py 產生（inbox/plc/ 有 ISG Product Life Cycle Excel 時）
PLC_FILES = ["09_ISG_Product_Lifecycle.md", "09_ISG_Model_Index.md"]
MODEL_LINE = re.compile(r"^- \*\*(.+?)\*\* — (.*)$")


def plc_rows(path: Path) -> int:
    """09 檔裡的型號列數（每個型號一行：- **型號**｜...）。"""
    if not path.is_file():
        return 0
    return sum(1 for l in path.read_text(encoding="utf-8").splitlines() if l.startswith("- **") and "｜" in l)


def index_models(kdir: Path) -> dict:
    """用 build_index.py 建索引，回傳 {型號: {檔名代號}}。"""
    if not kdir.is_dir() or not list(kdir.glob("*.md")):
        return {}
    with tempfile.TemporaryDirectory() as td:
        out = Path(td) / "INDEX.md"
        subprocess.run([sys.executable, "-I", str(TOOLS / "build_index.py"), str(kdir), str(out)],
                       check=True, capture_output=True)
        models = {}
        for line in out.read_text(encoding="utf-8").splitlines():
            m = MODEL_LINE.match(line)
            if m:
                models[m.group(1)] = {p.split(":")[0] for p in m.group(2).split("; ")}
        return models


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out_dir")
    ap.add_argument("--live", default=str(Path.home() / ".openclaw/workspace-ecg-kb"))
    ap.add_argument("--max-drop", type=float, default=0.05, help="型號數最多可減少的比例（預設 5%%）")
    ap.add_argument("--max-shrink", type=float, default=0.30, help="單一檔案最多可縮小的比例（預設 30%%）")
    ap.add_argument("--json", default="", help="把結果另存成 JSON")
    a = ap.parse_args()

    out = Path(a.out_dir)
    new_k = out / "md_knowledge"
    live_k = Path(a.live) / "knowledge"
    errors, reviews, notes = [], [], []

    # ---- 基本檢查 ----
    has_plc = any((d / n).exists() for d in (new_k, live_k) for n in PLC_FILES)
    required = REQUIRED + (PLC_FILES if has_plc else [])
    for name in required:
        f = new_k / name
        if not f.is_file() or f.stat().st_size == 0:
            errors.append(f"缺少或空白：{name}")
            continue
        try:
            text = f.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            errors.append(f"不是 UTF-8：{name}")
            continue
        if "{{IMAGE_BASE_URL}}" in text:
            errors.append(f"{name} 還有 {{{{IMAGE_BASE_URL}}}}（建置時沒給 --base-url）")
    extra = sorted(p.name for p in new_k.glob("*.md") if p.name not in required)
    if extra:
        reviews.append(f"多出預期外的檔案：{', '.join(extra)}")

    report_path = out / "build_report.json"
    report = json.loads(report_path.read_text(encoding="utf-8")) if report_path.exists() else {}
    if not report:
        errors.append("找不到 build_report.json")
    for w in report.get("warnings", []):
        reviews.append(f"建置警告：{w}")
    imgs = report.get("images", {})
    if imgs.get("slides_without_vlm"):
        notes.append(f"{len(imgs['slides_without_vlm'])} 張圖表還沒有 VLM 解析（08 會標示「尚未進行 VLM 解析」）")
    for b in report.get("broken_images", []):
        notes.append(f"Excel 內有壞掉的圖片，已略過：{b}")

    # ---- 和線上版本比較 ----
    new_models = index_models(new_k) if not errors else {}
    live_models = index_models(live_k)
    added = sorted(set(new_models) - set(live_models))
    removed = sorted(set(live_models) - set(new_models))
    if not errors:
        if not new_models:
            errors.append("新版索引裡沒有任何型號")
        elif live_models:
            drop = (len(live_models) - len(new_models)) / len(live_models)
            if drop > a.max_drop:
                reviews.append(f"型號數減少 {drop:.1%}（{len(live_models)} → {len(new_models)}），超過 {a.max_drop:.0%}")

    l_rows, n_rows = plc_rows(live_k / PLC_FILES[0]), plc_rows(new_k / PLC_FILES[0])
    if has_plc and not (new_k / PLC_FILES[0]).exists() and (live_k / PLC_FILES[0]).exists():
        errors.append("線上有 ISG Product Life Cycle（09），這次建置沒有，上線會把它刪掉；請確認 inbox/plc/ 裡有 Excel")
    elif l_rows and n_rows < l_rows * (1 - a.max_drop):
        reviews.append(f"ISG Product Life Cycle 型號列減少（{l_rows} → {n_rows}），超過 {a.max_drop:.0%}")
    elif n_rows != l_rows:
        notes.append(f"ISG Product Life Cycle 型號列 {l_rows} → {n_rows}")

    files = []
    for name in required:
        nf, lf = new_k / name, live_k / name
        n_lines = nf.read_text(encoding="utf-8").count("\n") if nf.exists() else 0
        l_lines = lf.read_text(encoding="utf-8").count("\n") if lf.exists() else 0
        changed = not (nf.exists() and lf.exists() and nf.read_bytes() == lf.read_bytes())
        files.append({"file": name, "live_lines": l_lines, "new_lines": n_lines, "changed": changed})
        if l_lines and n_lines < l_lines * (1 - a.max_shrink):
            reviews.append(f"{name} 從 {l_lines} 行縮小到 {n_lines} 行")

    status = "fail" if errors else "review" if reviews else "ok"
    result = {
        "status": status, "errors": errors, "reviews": reviews, "notes": notes,
        "models": {"live": len(live_models), "new": len(new_models), "added": added, "removed": removed},
        "files": files,
    }
    if a.json:
        Path(a.json).write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")

    # ---- 輸出摘要 ----
    icon = {"ok": "✅ 通過", "review": "⚠️  需要人工確認", "fail": "❌ 不通過"}[status]
    print(f"{icon}　型號 {len(live_models)} → {len(new_models)}（+{len(added)} / -{len(removed)}）")
    for f in files:
        if f["changed"]:
            print(f"  ～ {f['file']}：{f['live_lines']} → {f['new_lines']} 行")
    if added:
        print(f"  新增型號：{', '.join(added[:30])}{' …' if len(added) > 30 else ''}")
    if removed:
        print(f"  移除型號：{', '.join(removed[:30])}{' …' if len(removed) > 30 else ''}")
    for e in errors:
        print(f"  ❌ {e}")
    for r in reviews:
        print(f"  ⚠️  {r}")
    for n in notes:
        print(f"  ℹ️  {n}")
    sys.exit({"ok": 0, "fail": 1, "review": 2}[status])


if __name__ == "__main__":
    main()
