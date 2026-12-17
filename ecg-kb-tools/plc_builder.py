#!/usr/bin/env python3
"""
ISG & ISG2 Product Life Cycle Excel → 09 知識庫檔案 + 圖片 + VLM 圖表解析

在 ecg_kb_builder.py 跑完之後，對同一個 --out-dir 執行，把結果加進去：
  md_knowledge/09_ISG_Product_Lifecycle.md   名詞定義、每個型號一行的生命週期資料、比較圖解析、History
  md_knowledge/09_ISG_Model_Index.md         型號 → 09_ISG_Product_Lifecycle.md 的行號
  images/slides_and_charts/<分頁>/           Terminology 與比較圖（和既有流程一樣上傳 Blob）
  image_manifest.json、build_report.json     附加到既有內容（report 的 "plc" 區段給 validate_kb.py 使用）

型號索引獨立成一份檔案，不放進 INDEX.md：INDEX.md 已經超過 agent read 單頁 32KB，再加 600 多個型號會讀不完。

隱藏的列一律收錄（這份 Excel 大部分型號列是收合隱藏的）。

用法：
  python3 -I plc_builder.py --excel "ISG Product Life Cycle.xlsx" --out-dir ./out --base-url ... \\
      [--vlm-cache ~/ecg-kb-pipeline/state/vlm_cache.json --run-vlm --provider vllm --vllm-url ...]
"""
import argparse
import datetime as dt
import hashlib
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # python -I 不會自動加腳本目錄
import ecg_kb_builder as kb  # noqa: E402  共用壞圖容錯、圖片擷取與 VLM

DATA_FILE = "09_ISG_Product_Lifecycle.md"
INDEX_FILE = "09_ISG_Model_Index.md"

SHEET_HISTORY = "History"
SHEET_MODELS = "IPC, Server, ITS, IVS, ECU,AIR"
SHEET_TERMS = "Terminology"
SHEET_CHARTS = "IPC,MIPC Product  Lifecycle"
SHEETS = [SHEET_HISTORY, SHEET_MODELS, SHEET_TERMS, SHEET_CHARTS]

# (輸出的欄位名稱, 表頭開頭文字)。用開頭比對，表頭裡的 (YYYY/MMM/DD) 說明與換行不影響。
COLUMNS = [
    ("Phase In", ("phase in",)),
    ("EOL Announcement", ("eol announc",)),
    ("Sales Feedback & EPO issued", ("sales feedback",)),
    ("Forecast Frozen", ("forecast frozen",)),
    ("Phase Out", ("phast out", "phase out")),  # 原檔拼成 Phast Out
    ("LTB", ("ltb",)),
    ("Last Shipment", ("last shipment",)),
    ("Extended EOL", ("extended eol",)),
    ("Estimated End-of-life", ("estimated end-of-life",)),
    ("Replacement Model", ("replacement model",)),
]


def norm(s) -> str:
    return re.sub(r"\s+", " ", str(s or "")).strip()


def value(cell) -> str:
    v = cell.value
    if isinstance(v, (dt.datetime, dt.date)):
        return v.strftime("%Y/%b/%d")  # 與表內文字日期的寫法一致：2022/Oct/03
    text = kb.plain_value(v)
    text = " / ".join(x.strip() for x in text.splitlines() if x.strip())
    return text.replace("｜", "/")


def find_header(ws):
    for r in range(1, min(ws.max_row, 40) + 1):
        heads = {c: norm(ws.cell(r, c).value).lower() for c in range(1, ws.max_column + 1)}
        model_col = next((c for c, h in heads.items() if h == "model name"), None)
        if not model_col:
            continue
        cols = {"Model": model_col,
                "Category": next((c for c, h in heads.items() if h == "category"), None)}
        for name, prefixes in COLUMNS:
            cols[name] = next((c for c, h in heads.items() if h.startswith(prefixes)), None)
        missing = [k for k, c in cols.items() if not c]
        if missing:
            raise ValueError(f"[{ws.title}] 表頭找不到欄位：{', '.join(missing)}，Excel 版面可能改了")
        return r, cols
    raise ValueError(f"[{ws.title}] 找不到 'Model Name' 表頭列，Excel 版面可能改了")


def read_models(ws, warns):
    hr, cols = find_header(ws)
    group_col = cols["Category"] - 1  # 大分類（IPC、HPC…）在 Category 左邊，沒有表頭文字
    notes = []
    for r in range(1, hr):
        for c in range(1, ws.max_column + 1):
            t = kb.plain_value(ws.cell(r, c).value)
            if "*" in t:
                notes += [ln.strip() for ln in t.splitlines() if ln.strip()]
    rows, group, category, skipped = [], "", "", []
    for r in range(hr + 1, ws.max_row + 1):
        g = value(ws.cell(r, group_col)) if group_col else ""
        cat = value(ws.cell(r, cols["Category"]))
        model = value(ws.cell(r, cols["Model"]))
        if model.lower() == "model name":
            continue
        if not model:
            if any(value(ws.cell(r, cols[n])) for n, _ in COLUMNS):
                skipped.append(r)
            continue
        if g and g != group:
            group, category = g, ""
        category = cat or category
        fields = [(n, value(ws.cell(r, cols[n]))) for n, _ in COLUMNS]
        rows.append({"row": r, "group": group or "Other", "category": category,
                     "model": model, "fields": [(n, v) for n, v in fields if v]})
    if skipped:
        warns.append(f"[{ws.title}] {len(skipped)} 列有資料但沒有型號，沒有收錄（Excel 列號 {skipped[:15]}）")
    if not rows:
        raise ValueError(f"[{ws.title}] 沒有任何型號列")
    return rows, notes


def index_key(model: str) -> str:
    return norm(model).strip("* ")


def render(wb, rows, notes, manifest, cache, base_url, source_name):
    L = [
        "# ISG & ISG2 Product Life Cycle（IPC、Server、ITS、IVS、ECU、AIR 等產品線）",
        "",
        f"> 整理自「{source_name}」，由 plc_builder.py 自動產生，請勿手動編輯。",
        "> 每個型號一行，沒列出的欄位代表 Excel 裡是空白。查型號請先讀 `09_ISG_Model_Index.md` 取得行號。",
        "",
        "## 名詞定義 (Terminology)",
        "",
    ]
    ws = wb[SHEET_TERMS]
    for r in range(1, ws.max_row + 1):
        a, b = value(ws.cell(r, 1)), value(ws.cell(r, 2))
        if a and b and a != "Schedule Milestone":
            L.append(f"- **{a}**: {b}")
    if notes:
        L += ["", "## 表格附註 (Notes)", ""] + [f"- {n}" for n in dict.fromkeys(notes)]

    index, current = {}, None
    for row in rows:
        section = (row["group"], row["category"])
        if section != current:
            if current is None or current[0] != row["group"]:
                L += ["", f"## {row['group']} Lifecycle"]
            L += ["", f"### {row['group']} / {row['category'] or '(未分類)'}", ""]
            current = section
        parts = [f"- **{row['model']}**", f"{row['group']} / {row['category']}".rstrip(" /")]
        parts += [f"{n}: {v}" for n, v in row["fields"]]
        L.append("｜".join(parts))
        index.setdefault(index_key(row["model"]), []).append(len(L))

    charts = [m for m in manifest if m["category"] == "slide_or_chart"]
    if charts:
        L += ["", "## 生命週期比較圖與圖解", ""]
        for m in charts:
            entry = cache.get(m["md5"])
            text = kb.cache_text(entry) if entry else ""
            fname = m["relative_path"].rsplit("/", 1)[-1]
            L.append(f"### {kb.slide_title(text) or m['sheet']} (`{fname}`)")
            L.append(f"- **Image**: [View Original Slide]({base_url}/{m['relative_path']}) "
                     f"(Row {m['row']}, Col {m['col']}, {m['width']}x{m['height']})")
            L.append("- **VLM Extracted Details**:")
            if text:
                L += ["  " + ln if ln.strip() else "" for ln in text.splitlines()]
            else:
                L.append("  （尚未進行 VLM 解析）")
            L.append("")

    L += ["", "## 更新紀錄 (History)", ""]
    ws = wb[SHEET_HISTORY]
    for r in range(1, ws.max_row + 1):
        a = value(ws.cell(r, 1))
        b = kb.plain_value(ws.cell(r, 2).value)
        if a and b and a != "Date":
            L += [f"### {a}", ""] + [ln.strip() for ln in b.splitlines() if ln.strip()] + [""]

    I = [
        "# ISG & ISG2 型號索引",
        "",
        f"型號 → `knowledge/{DATA_FILE}` 的行號。用 `read` 帶 offset=行號、limit=1 就能讀到該型號完整的生命週期資料。",
        "`MIC-770V1/V2` 這類寫法是 Excel 裡一列涵蓋多個版本；`*` 註記見該檔「表格附註」。",
        "",
    ]
    I += [f"- {k}: {','.join('L%d' % n for n in index[k])}" for k in sorted(index)]
    return "\n".join(L).rstrip() + "\n", "\n".join(I) + "\n", len(index)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--excel", required=True)
    p.add_argument("--out-dir", required=True, help="ecg_kb_builder.py 已經建好的輸出資料夾")
    p.add_argument("--source-name", default="", help="寫進 09 標頭的來源檔名（預設用 --excel 的檔名）")
    p.add_argument("--base-url", default=os.environ.get("ECG_KB_IMAGE_BASE_URL", ""))
    p.add_argument("--vlm-cache", default="")
    p.add_argument("--run-vlm", action="store_true")
    p.add_argument("--provider", choices=["vllm", "gemini", "openai"], default="vllm")
    p.add_argument("--vllm-url", default=os.environ.get("VLLM_BASE_URL", "http://localhost:8000/v1"))
    p.add_argument("--vllm-model", default=os.environ.get("VLLM_MODEL", ""))
    p.add_argument("--vllm-api-key", default=os.environ.get("VLLM_API_KEY", "EMPTY"))
    args = p.parse_args()

    out = Path(args.out_dir)
    md_dir, img_dir = out / "md_knowledge", out / "images"
    report_path, manifest_path = out / "build_report.json", out / "image_manifest.json"
    if not report_path.exists() or not manifest_path.exists():
        sys.exit(f"{out} 裡沒有 ecg_kb_builder.py 的建置結果，請先跑它")
    report = json.loads(report_path.read_text(encoding="utf-8"))
    if "plc" in report:
        sys.exit(f"{out} 已經加入過 Product Life Cycle，請從新的建置結果開始")

    print(f"[Extract] 讀取 {args.excel}")
    kb.BROKEN_IMAGES.clear()
    wb = kb.load_workbook(args.excel, data_only=True)
    missing = [s for s in SHEETS if s not in wb.sheetnames]
    if missing:
        raise ValueError(f"Excel 缺少分頁：{', '.join(missing)}")
    warns = [f"[Product Life Cycle] 分頁 {s!r} 不在設定內，內容沒有放進知識庫"
             for s in wb.sheetnames if s not in SHEETS]

    rows, notes = read_models(wb[SHEET_MODELS], warns)
    images = kb.extract_images(wb, img_dir, set(SHEETS), set())
    base_url = (args.base_url or kb.PLACEHOLDER).rstrip("/")
    cache_path = Path(args.vlm_cache) if args.vlm_cache else out / "vlm_cache.json"
    vlm_failed = kb.run_vlm(images, img_dir, cache_path, args) if args.run_vlm else 0
    cache = kb.load_cache(cache_path)

    data, index, n_keys = render(wb, rows, notes, images, cache, base_url, args.source_name or Path(args.excel).name)
    (md_dir / DATA_FILE).write_text(data, encoding="utf-8")
    (md_dir / INDEX_FILE).write_text(index, encoding="utf-8")

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    taken = {m["relative_path"] for m in manifest} & {m["relative_path"] for m in images}
    if taken:
        raise ValueError(f"圖片路徑與 ECG Excel 的圖片重複：{sorted(taken)}")
    manifest_path.write_text(json.dumps(manifest + images, ensure_ascii=False, indent=2), encoding="utf-8")

    no_vlm = [m["relative_path"] for m in images if m["md5"] not in cache]
    ri = report["images"]
    ri["slides"] += len(images)
    ri["slides_without_vlm"] += no_vlm
    ri["vlm_failed"] += vlm_failed
    report["broken_images"] = sorted(set(report["broken_images"]) | set(kb.BROKEN_IMAGES))
    report["warnings"] += warns
    for name, text, items in ((DATA_FILE, data, len(rows)), (INDEX_FILE, index, n_keys)):
        report["files"][name] = {"items": items, "lines": text.count("\n"), "bytes": len(text.encode())}
    report["plc"] = {"excel_sha256": hashlib.sha256(Path(args.excel).read_bytes()).hexdigest(),
                     "model_rows": len(rows), "models": n_keys, "images": len(images)}
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    for name in (DATA_FILE, INDEX_FILE):
        s = report["files"][name]
        print(f"  {name:<38} {s['items']:>5} 筆  {s['lines']:>5} 行")
    print(f"[Images] 圖表 {len(images)}（未解析 {len(no_vlm)}）")
    for w in warns:
        print(f"  ⚠️  {w}")
    print(f"[Done] {out}")


if __name__ == "__main__":
    main()
