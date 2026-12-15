#!/usr/bin/env python3
"""
ECG 知識庫建置工具：Excel → 8 份 Markdown 知識庫 + 圖片 + VLM 圖表解析

產出（與線上 ecg-kb 使用中的檔案結構相同）：
  md_knowledge/01_PM_Windows_and_News.md       Tab、ACL、NEWs、LT
  md_knowledge/02_Marketing_Materials.md       MKT
  md_knowledge/03_Platform_Roadmap_and_NPI.md  PLT + 各產品線 NPI 型號卡片（含產品照）
  md_knowledge/04_Lifecycle_and_EOL.md         AA、EA、SA、RA
  md_knowledge/05_Spec_Guide_AIMB_ESBC.md      AS、ES 規格卡片
  md_knowledge/06_Spec_Guide_SOM_RISC.md       SS、RS 規格卡片
  md_knowledge/07_SOM_SKU_Perf_Power.md        SU、SPF、SPW
  md_knowledge/08_Visual_Slides_and_Roadmaps.md 簡報/圖表索引 + VLM 解析文字
  images/                  product_photos/、slides_and_charts/<分頁>/
  image_manifest.json      每張圖的分頁、位置、尺寸、md5
  build_report.json        統計與警告（給 validate_kb.py 使用）

特性：
  - 每次都從 Excel 完整重建，可重複執行，結果一致（不會重複插入內容）。
  - VLM 快取以圖片內容 md5 為 key：圖片沒變就不會重新解析。
  - 圖片網址在產生 Markdown 時直接帶入（--base-url），不再事後替換。
  - Excel 裡壞掉的圖片連結會被略過並列入警告，不會中斷。

安裝：
  pip install -r requirements.txt

用法：
  # 只做轉檔（純 Python，不呼叫模型）
  python3 ecg_kb_builder.py --excel ECG.xlsx --out-dir ./out \\
      --base-url https://eiot.blob.core.windows.net/product/images

  # 轉檔 + 用本地 vLLM 解析新的簡報/圖表
  python3 ecg_kb_builder.py --excel ECG.xlsx --out-dir ./out --base-url ... \\
      --vlm-cache ~/ecg-kb-pipeline/state/vlm_cache.json \\
      --run-vlm --provider vllm --vllm-url http://api.ess.internal.advantech.corp:8000/v1

  # 把舊版套件（ECG_Copilot_Studio_Full_With_Images）的 VLM 結果匯入新快取（只需做一次）
  python3 ecg_kb_builder.py --import-cache ../ECG_Copilot_Studio_Full_With_Images \\
      --vlm-cache ~/ecg-kb-pipeline/state/vlm_cache.json
"""
import argparse
import base64
import datetime as dt
import hashlib
import io
import json
import os
import re
import sys
import warnings
from collections import OrderedDict
from io import BytesIO
from pathlib import Path

from PIL import Image

warnings.filterwarnings("ignore", module="openpyxl")

import openpyxl.reader.drawings as _drawings  # noqa: E402
import openpyxl.reader.excel as _excel  # noqa: E402
from openpyxl import load_workbook  # noqa: E402

PLACEHOLDER = "{{IMAGE_BASE_URL}}"
BROKEN_IMAGES = []  # 讀檔時略過的壞圖片，寫進 build_report


# ==========================================
# openpyxl 容錯：Excel 內有指向不存在檔案的圖片連結時（例如 Target="NULL"），
# 原生 openpyxl 會整個讀檔失敗。這裡改成略過那一張圖。
# ==========================================
def _tolerant_find_images(archive, path):
    try:
        return _drawings.find_images(archive, path)
    except Exception:
        pass
    from openpyxl.drawing.image import Image as XLImage
    from openpyxl.drawing.spreadsheet_drawing import SpreadsheetDrawing
    from openpyxl.packaging.relationship import get_dependents, get_rels_path
    from openpyxl.xml.functions import fromstring

    drawing = SpreadsheetDrawing.from_tree(fromstring(archive.read(path)))
    deps = get_dependents(archive, get_rels_path(path))
    images = []
    for rel in drawing._blip_rels:
        try:
            dep = deps.get(rel.embed)
            img = XLImage(BytesIO(archive.read(dep.target)))
            img.anchor = rel.anchor
            images.append(img)
        except Exception as e:  # 壞掉的那一張
            BROKEN_IMAGES.append(f"{path} {rel.embed}: {e}")
    return [], images


_excel.find_images = _tolerant_find_images


# ==========================================
# 版面設定：哪個分頁放進哪份檔案、用哪種轉換方式
#   table : 一般表格。header 指定表頭列中一定會出現的文字，用來定位表頭；
#           header_rows 為表頭佔幾列（多列表頭會合併成「上層 - 下層」）。
#   npi   : NPI 時程分頁。A 欄是欄位名稱、"Model" 那一列是型號，每一欄一張型號卡片。
#   spec  : 規格選型指南。"Model Name" 那一列是型號，左側 1~4 欄是（可合併的）欄位名稱，
#           同一分頁可左右並排多個區塊。
# ==========================================
def table(sheet, title, header, header_rows=1, fill_down="A", same_as_above=False):
    """fill_down：哪些欄的「上下合併儲存格」要把值往下補到每一列（只給分組欄用，例如型號、Form Factor）。
    其他欄的合併儲存格只保留在第一列，避免把值誤填到意義不同的列（例如 ACL 的 PD Head / DI PM Lead）。
    same_as_above：fill_down 欄裡「沒合併的空白格」也沿用上一列的值（PM 留白代表同上，例如 PLT 的 Intel）。
    遇到整列空白、或該格屬於合併範圍（例如 EA 的 A:B 合併格）時不沿用。"""
    return {"kind": "table", "sheet": sheet, "title": title, "header": header, "header_rows": header_rows,
            "fill_down": fill_down, "same_as_above": same_as_above}


def npi(sheet, extra_blocks=()):
    """extra_blocks：型號表下方、A 欄以這些文字開頭的附加區塊（例如 PCN 小表格、命名規則說明）。
    區塊範圍＝從標題列往下、A 欄連續有值的列；寬度＝從 A 欄往右連續有值的欄（含合併格）。
    區塊內的格子不算進型號卡片，另外輸出成獨立段落；區塊右側的格子（例如其他型號的 Marketing 連結）照常歸入卡片。"""
    return {"kind": "npi", "sheet": sheet, "title": f"{sheet} NPI Models & Schedule", "extra_blocks": extra_blocks}


def spec(sheet, title, block_titles=False):
    return {"kind": "spec", "sheet": sheet, "title": title, "block_titles": block_titles}


LAYOUT = [
    ("01_PM_Windows_and_News.md", "ECG PM Windows, Announcements & Lead Time Updates", [
        table("Tab", "Sheet Directory (Tab)", header="Tab"),
        table("ACL", "PM / AE / SCM / QPM Windows (ACL)", header="PDs", fill_down=""),
        table("NEWs", "Latest Important Announcements, Price Increases & EOL Notices (NEWs)", header="Topics"),
        table("LT", "Component Supply Trend & Lead Time Status (LT)", header="Aspect"),
    ]),
    ("02_Marketing_Materials.md", "ECG Marketing Materials & Campaigns (MKT)", [
        table("MKT", None, header="Materials", fill_down=""),
    ]),
    ("03_Platform_Roadmap_and_NPI.md", "ECG New Platform Roadmap & NPI Project Status", [
        table("PLT", "New Platforms Information Sharing (PLT)", header="Silicon Partner", same_as_above=True),
        npi("ESBC"), npi("AIMB"), npi("SOM", extra_blocks=["Panther Lake CPU SKU naming rule"]),
        npi("EBC,DS", extra_blocks=["PCN"]), npi("Arm"), npi("ASR"), npi("EI"),
    ]),
    ("04_Lifecycle_and_EOL.md", "ECG All Models Lifecycle, EOL, PCN & COO (MIT/MIC)", [
        table("AA", "AIMB All Models Lifecycle (AA)", header="FF/Model Name"),
        table("EA", "ESBC All Models Lifecycle (EA)", header="MIT Option", header_rows=2, fill_down="A,B", same_as_above=True),
        table("SA", "SOM All Models Lifecycle (SA)", header="COO"),
        table("RA", "RISC/ARM All Models Lifecycle (RA)", header="COO"),
    ]),
    ("05_Spec_Guide_AIMB_ESBC.md", "ECG Product Selection Guide: AIMB & ESBC", [
        spec("AS", "AIMB Selection Guide (AS)"),
        spec("ES", "ESBC Selection Guide (ES)"),
    ]),
    ("06_Spec_Guide_SOM_RISC.md", "ECG Product Selection Guide: SOM & RISC", [
        spec("SS", "SOM Selection Guide - {block} (SS)", block_titles=True),
        spec("RS", "RISC Selection Guide (RS)"),
    ]),
    ("07_SOM_SKU_Perf_Power.md", "SOM SKU Configurations, Performance Benchmarks & Power Consumption", [
        table("SU", "SOM All SKU Configurations & MP Schedule (SU)", header="Part No."),
        table("SPF", "SOM All SKUs Performance / Benchmark Comparison (SPF)", header="Product P/N", header_rows=3, fill_down="A,B", same_as_above=True),
        table("SPW", "SOM All SKUs Power Consumption Measurement (SPW)", header="Product P/N", header_rows=2, fill_down="A,B", same_as_above=True),
    ]),
]
SLIDES_FILE = "08_Visual_Slides_and_Roadmaps.md"

# 已知但不納入知識庫的分頁（內容與其他分頁重複）。不在 LAYOUT 也不在這裡的分頁會列入警告。
IGNORED_SHEETS = {"ALL-AIMB", "ALL-SOM", "ALL-RISC"}

# 08 檔各分頁的章節標題
SLIDE_SECTION_TITLES = {
    "ACL": "組織架構與策略重點",
    "NEWs": "關鍵料件漲價趨勢與公告",
    "LT": "交期與供應流程",
    "PLT": "新平台趨勢與 WEDA 架構",
    "ESBC": "ESBC Product Roadmap & Star Products",
    "AIMB": "AIMB Product Overview, Roadmaps & Star Products",
    "SOM": "SOM Roadmap & EOL Migration Plans",
    "EBC,DS": "Systems (ARK / EPC / DS) Roadmaps & Star Products",
    "Arm": "ARM / RISC Roadmaps, Carrier Matrix & Star Products",
    "ASR": "AS&R Robotics & Drone Roadmaps",
    "EI": "Edge AI (AIR Series) Roadmap & Star Products",
    "SA": "SOM Lifecycle Charts",
}

MIN_IMAGE_SIDE = 32  # 小於這個像素的圖（分隔線、小圖示）略過


# ==========================================
# 儲存格處理
# ==========================================
def sanitize(name: str) -> str:
    return re.sub(r'[\\/:*?"<>|,\s]+', "_", name.strip()).strip("_")


def plain_value(val) -> str:
    if val is None:
        return ""
    if isinstance(val, dt.datetime):
        return val.strftime("%Y-%m-%d") if val.time() == dt.time(0) else val.strftime("%Y-%m-%d %H:%M")
    if isinstance(val, dt.date):
        return val.strftime("%Y-%m-%d")
    if isinstance(val, float) and val.is_integer():
        return str(int(val))
    return str(val).replace("\t", " ").replace("　", " ").strip()


class SheetGrid:
    """包裝工作表：處理合併儲存格、超連結與換行格式。"""

    def __init__(self, ws):
        self.ws = ws
        self.max_row = ws.max_row
        self.max_col = ws.max_column
        self.merge_origin = {}  # (r, c) -> (r0, c0, vertical_only)
        for rng in ws.merged_cells.ranges:
            for r in range(rng.min_row, rng.max_row + 1):
                for c in range(rng.min_col, rng.max_col + 1):
                    if (r, c) != (rng.min_row, rng.min_col):
                        self.merge_origin[(r, c)] = (rng.min_row, rng.min_col, rng.min_col == rng.max_col)

    def text(self, r, c, newline="<br>", fill="none") -> str:
        """fill: none=合併範圍只有左上角有值；vertical=只往下填（合併範圍的第一欄）；all=整個合併範圍都填。"""
        if (r, c) in self.merge_origin:
            r0, c0, _ = self.merge_origin[(r, c)]
            if fill == "all" or (fill == "vertical" and c == c0):
                r, c = r0, c0
            else:
                return ""
        cell = self.ws.cell(r, c)
        text = plain_value(cell.value)
        if newline == "<br>":
            text = re.sub(r"\r?\n", "<br>", text).replace("|", "\\|")
        else:
            text = re.sub(r"\r?\n", newline, text).replace("|", "\\|")
        link = cell.hyperlink.target.strip() if cell.hyperlink and cell.hyperlink.target else ""
        if link:
            label = text.strip() if text.strip() else link
            return f"[{label}]({link})"
        return text

    def find(self, needle, max_rows=None):
        """回傳第一個值（去頭尾空白）等於 needle 的 (row, col)。"""
        for r in range(1, (max_rows or self.max_row) + 1):
            for c in range(1, self.max_col + 1):
                v = self.ws.cell(r, c).value
                if v is not None and str(v).strip() == needle:
                    return r, c
        return None


def md_table(header, rows):
    out = ["| " + " | ".join(header) + " |", "| " + " | ".join(["---"] * len(header)) + " |"]
    out += ["| " + " | ".join(r) + " |" for r in rows]
    return out


def join_parts(parts, sep):
    seen = []
    for p in parts:
        p = p.strip()
        if p and (not seen or seen[-1] != p) and p not in seen:
            seen.append(p)
    return sep.join(seen)


# ==========================================
# 轉換器
# ==========================================
def render_table(g: SheetGrid, sec, warns):
    pos = g.find(sec["header"])
    if not pos:
        raise ValueError(f"[{sec['sheet']}] 找不到表頭文字 {sec['header']!r}，Excel 版面可能改了")
    hr = pos[0]
    nrows = sec["header_rows"]
    cols = range(1, g.max_col + 1)
    header = []
    for c in cols:
        parts = [g.text(r, c, newline=" ", fill="all") for r in range(hr, hr + nrows)]
        header.append(join_parts(parts, " - "))
    from openpyxl.utils import column_index_from_string
    fill_cols = {column_index_from_string(x.strip()) for x in sec["fill_down"].split(",") if x.strip()}
    data, last = [], {}
    for r in range(hr + nrows, g.max_row + 1):
        vals = [g.text(r, c, fill="vertical" if c in fill_cols else "none") for c in cols]
        if not any(vals):
            last = {}  # 整列空白：表格分段，不再沿用上一列
            continue
        if sec["same_as_above"]:
            for c in fill_cols:
                i = c - 1
                if vals[i]:
                    last[c] = vals[i]
                elif (r, c) not in g.merge_origin and c in last:
                    vals[i] = last[c]
        data.append(vals)
    keep = [i for i in range(len(header)) if header[i] or any(row[i] for row in data)]
    header = [header[i] or f"Col_{i + 1}" for i in keep]
    data = [[row[i] for i in keep] for row in data]
    lines = [f"## {sec['title']}"] if sec["title"] else []
    return lines + md_table(header, data), data


def render_npi(g: SheetGrid, sec, photos, warns):
    pos = g.find("Model", max_rows=10)
    if not pos or pos[1] != 1:
        raise ValueError(f"[{sec['sheet']}] 找不到 A 欄的 'Model' 列，Excel 版面可能改了")
    mr = pos[0]
    lines = [f"## {sec['title']}", "", "**Overview & Reference Links:**", ""]
    for r in range(1, mr):
        vals = [g.text(r, c, newline=" / ") for c in range(1, g.max_col + 1)]
        vals = [v for v in vals if v]
        if vals:
            lines.append("- " + " | ".join(vals))
    lines.append("")

    # ---- 附加區塊（PCN 小表格等）：框出範圍 ----
    blocks, excluded = [], set()
    wanted = {b.strip().lower() for b in sec.get("extra_blocks", ())}
    found = set()
    r = mr + 1
    while r <= g.max_row:
        a = plain_value(g.ws.cell(r, 1).value)
        if a.lower() not in wanted:
            r += 1
            continue
        found.add(a.lower())
        r0 = r
        while r + 1 <= g.max_row and plain_value(g.ws.cell(r + 1, 1).value):
            r += 1
        rows = range(r0, r + 1)
        width = 1
        for rr in rows:
            c = 1
            while c + 1 <= g.max_col and (g.ws.cell(rr, c + 1).value not in (None, "")
                                          or (rr, c + 1) in g.merge_origin):
                c += 1
            width = max(width, c)
        blocks.append((a, rows, width))
        excluded |= {(rr, cc) for rr in rows for cc in range(1, width + 1)}
        r += 1
    for b in wanted - found:
        warns.append(f"[{sec['sheet']}] 設定的附加區塊 {b!r} 找不到（Excel 可能已經移除，或標題改了）")

    labels, label = {}, ""
    for r in range(mr + 1, g.max_row + 1):
        if (r, 1) in excluded:  # 附加區塊的列不改變卡片欄位名稱，右側的格子沿用上一個欄位名稱
            labels[r] = label
            continue
        a = g.text(r, 1, newline=" / ", fill="all")
        if a:
            label = a
        labels[r] = label

    cards = 0
    for c in range(2, g.max_col + 1):
        model = g.text(mr, c, newline=" / ")
        if not model.strip():
            continue
        cards += 1
        lines.append(f"### {model.strip()} ({sec['sheet']})")
        mine = photos.get(c, [])
        for i, p in enumerate(mine, 1):
            name = "Product Photo" if len(mine) == 1 else f"Product Photo {i}"
            url = p["url"]
            lines.append(f"- **{name}**: ![{p['model']}]({url}) ([View Full Image]({url}))")
        for r in range(mr + 1, g.max_row + 1):
            if labels[r].lower() == "photo" or (r, c) in excluded:
                continue
            v = g.text(r, c, newline=" / ", fill="all")
            if not v or v.strip() == "-":
                continue
            lines.append(f"- **{labels[r] or 'Note'}**: {v.strip()}")
        lines.append("")
    # ---- 輸出附加區塊 ----
    for title, rows, width in blocks:
        lines += [f"### {title} ({sec['sheet']})", ""]
        content = [[g.text(rr, cc, fill="none") for cc in range(1, width + 1)] for rr in rows[1:]]
        content = [row for row in content if any(row)]
        keep = [i for i in range(width) if any(row[i] for row in content)]
        content = [[row[i] for i in keep] for row in content]
        if len(content) >= 2 and len(keep) >= 3:  # 有表頭的小表格
            lines += md_table(content[0], content[1:])
        else:
            lines += ["- " + " | ".join(v for v in row if v) for row in content]
        lines.append("")

    if cards == 0:
        warns.append(f"[{sec['sheet']}] 沒有任何型號")
    return lines, cards


def render_spec(g: SheetGrid, sec, warns):
    starts = []
    for r in range(1, min(g.max_row, 10) + 1):
        for c in range(1, g.max_col + 1):
            v = g.ws.cell(r, c).value
            if v is not None and str(v).strip().lower().startswith("model name"):
                starts.append((r, c))
    if not starts:
        raise ValueError(f"[{sec['sheet']}] 找不到 'Model Name'，Excel 版面可能改了")
    starts.sort(key=lambda x: x[1])
    lines = [] if sec["block_titles"] else [f"## {sec['title']}", ""]
    cards = 0
    for i, (mr, sc) in enumerate(starts):
        end = starts[i + 1][1] if i + 1 < len(starts) else g.max_col + 1
        inline = re.split(r"\s{2,}", str(g.ws.cell(mr, sc).value).strip())[1:]
        if inline:
            # 型號直接寫在 "Model Name" 那一格（例如 "Model Name    UBC-220    UBC-330"）：
            # 有資料的欄位中，最右邊 len(inline) 欄是型號欄，其餘是欄位名稱欄。
            data_cols = [c for c in range(sc, end)
                         if any(g.ws.cell(r, c).value not in (None, "") for r in range(mr + 1, g.max_row + 1))]
            if len(data_cols) <= len(inline):
                warns.append(f"[{sec['sheet']}] 無法對應 Model Name 格內的型號：{inline}")
                continue
            model_cols = dict(zip(data_cols[-len(inline):], inline))
            first_model = data_cols[-len(inline)]
        else:
            first_model = next((c for c in range(sc + 1, end)
                                if (mr, c) not in g.merge_origin and g.text(mr, c).strip()), None)
            if first_model is None:
                continue
            model_cols = {c: g.text(mr, c, newline=" / ").strip() for c in range(first_model, end)}
        label_cols = range(sc, first_model)
        if sec["block_titles"]:
            block = g.text(mr - 1, sc, newline=" ", fill="all") if mr > 1 else ""
            lines += [f"## {sec['title'].format(block=block or sec['sheet'])}", ""]
        row_labels = {}
        for r in range(1, g.max_row + 1):
            if r == mr:
                continue
            lab = join_parts([g.text(r, c, newline=" / ", fill="all") for c in label_cols], " - ")
            if lab:
                row_labels[r] = lab
        for c, model in model_cols.items():
            if not model:
                continue
            cards += 1
            lines.append(f"### {model}")
            for r, lab in row_labels.items():
                v = g.text(r, c, newline=" / ", fill="all").strip()
                if v and v != "-":
                    lines.append(f"- **{lab}**: {v}")
            lines.append("")
    if cards == 0:
        warns.append(f"[{sec['sheet']}] 沒有任何型號")
    return lines, cards


# ==========================================
# 圖片擷取與分類
# ==========================================
def npi_photo_zone(g: SheetGrid):
    """NPI 分頁：型號列與下一列（Photo 列）上、型號欄內的圖是產品照。回傳 (max_row, {col: model})。"""
    pos = g.find("Model", max_rows=10)
    if not pos or pos[1] != 1:
        return None
    mr = pos[0]
    models = {}
    for c in range(2, g.max_col + 1):
        m = plain_value(g.ws.cell(mr, c).value).replace("\n", " ").strip()
        if m:
            models[c] = m
    return mr + 1, models


def extract_images(wb, img_dir: Path, sheets_in_use, npi_sheets):
    manifest = []
    for ws in wb.worksheets:
        if ws.title in IGNORED_SHEETS:
            continue
        g = SheetGrid(ws)
        zone = npi_photo_zone(g) if ws.title in npi_sheets else None
        found = []
        for order, img in enumerate(getattr(ws, "_images", [])):
            try:
                raw = img._data()
                pil = Image.open(io.BytesIO(raw))
                w, h = pil.size
            except Exception as e:
                BROKEN_IMAGES.append(f"{ws.title} image #{order}: {e}")
                continue
            if w < MIN_IMAGE_SIDE or h < MIN_IMAGE_SIDE:
                continue
            anchor = getattr(img, "anchor", None)
            frm, to = getattr(anchor, "_from", None), getattr(anchor, "to", None)
            row, col = (frm.row + 1, frm.col + 1) if frm is not None else (0, 0)
            span = range(col, (to.col + 1 if to is not None else col) + 1)
            found.append({"row": row, "col": col, "span": span, "order": order,
                          "raw": raw, "pil": pil, "w": w, "h": h})

        # 同一格有多張圖時，大圖優先（拿到不帶 _2 的檔名）
        found.sort(key=lambda x: (x["row"], x["col"], -x["w"] * x["h"], x["order"]))
        slide_no = 0
        for f in found:
            model_col = None
            if zone is not None and f["row"] <= zone[0]:
                model_col = next((c for c in f["span"] if c in zone[1]), None)
            is_photo = model_col is not None
            fmt = (f["pil"].format or "").upper()
            if is_photo:
                model = zone[1][model_col]
                stem = f"product_photos/{sanitize(ws.title)}_{sanitize(model)}_r{f['row']}c{f['col']}"
                ext = "png"
            else:
                slide_no += 1
                sd = sanitize(ws.title)
                stem = f"slides_and_charts/{sd}/{sd}_slide_{slide_no:02d}_r{f['row']}c{f['col']}"
                ext = {"JPEG": "jpg", "PNG": "png"}.get(fmt, "png")
                model = ""
            data = f["raw"]
            if ext == "png" and fmt != "PNG":  # 例如 .tmp / emf 以外的點陣圖，統一轉成 PNG
                buf = io.BytesIO()
                f["pil"].save(buf, format="PNG")
                data = buf.getvalue()
            rel = f"{stem}.{ext}"
            n = 2
            while any(m["relative_path"] == rel for m in manifest):
                rel = f"{stem}_{n}.{ext}"
                n += 1
            path = img_dir / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
            manifest.append({
                "id": rel.rsplit(".", 1)[0].replace("/", "_"),
                "sheet": ws.title,
                "category": "product_photo" if is_photo else "slide_or_chart",
                "model": model,
                "model_col": model_col,
                "row": f["row"],
                "col": f["col"],
                "width": f["w"],
                "height": f["h"],
                "md5": hashlib.md5(data).hexdigest(),
                "relative_path": rel,
            })
    return manifest


# ==========================================
# VLM 圖表解析（vLLM / Gemini / OpenAI），快取 key = 圖片 md5
# ==========================================
VLM_PROMPT = (
    "請用繁體中文精準擷取這張簡報/圖表中的所有關鍵資訊，供 PM 與 Sales 查詢。"
    "請保留所有產品型號、規格數字、日期(MP/EOL/Phase-in)、價格/百分比趨勢、替代型號與組織人名，"
    "用精簡的 Markdown 條列或表格呈現，第一行用一句話寫出這張圖的標題，不要加入客套話。"
)


def image_mime(p: Path) -> str:
    s = p.suffix.lower()
    return "image/jpeg" if s in (".jpg", ".jpeg") else "image/webp" if s == ".webp" else "image/png"


def _openai_vision(client, model, img_path: Path, max_tokens):
    b64 = base64.b64encode(img_path.read_bytes()).decode()
    resp = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": [
            {"type": "text", "text": VLM_PROMPT},
            {"type": "image_url", "image_url": {"url": f"data:{image_mime(img_path)};base64,{b64}"}},
        ]}],
        temperature=0.1,
        max_tokens=max_tokens,
    )
    return resp.choices[0].message.content.strip()


def make_vlm(provider, vllm_url, vllm_model, vllm_api_key):
    if provider == "gemini":
        from google import genai

        client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

        def call(p):
            r = client.models.generate_content(model="gemini-2.5-flash", contents=[VLM_PROMPT, Image.open(p)])
            return r.text.strip()
        return call, "gemini-2.5-flash"

    from openai import OpenAI

    if provider == "openai":
        client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
        return (lambda p: _openai_vision(client, "gpt-4o-mini", p, 1200)), "gpt-4o-mini"

    client = OpenAI(base_url=vllm_url.rstrip("/"), api_key=vllm_api_key)
    if not vllm_model:
        models = client.models.list()
        if not models.data:
            raise RuntimeError(f"無法從 {vllm_url} 取得模型列表，請指定 --vllm-model")
        vllm_model = models.data[0].id
    print(f"[VLM] vLLM {vllm_url} | model {vllm_model}")
    return (lambda p: _openai_vision(client, vllm_model, p, 2048)), vllm_model


def load_cache(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def save_cache(path: Path, cache: dict):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(cache, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(path)


def run_vlm(manifest, img_dir: Path, cache_path: Path, args):
    cache = load_cache(cache_path)
    todo = [m for m in manifest if m["category"] == "slide_or_chart" and m["md5"] not in cache]
    print(f"[VLM] 圖表共 {sum(m['category'] == 'slide_or_chart' for m in manifest)} 張，需要解析 {len(todo)} 張")
    if not todo:
        return 0
    call, model_name = make_vlm(args.provider, args.vllm_url, args.vllm_model, args.vllm_api_key)
    failed = 0
    for i, m in enumerate(todo, 1):
        print(f"  [{i}/{len(todo)}] {m['relative_path']}")
        try:
            cache[m["md5"]] = {"text": call(img_dir / m["relative_path"]), "model": model_name,
                               "source": m["relative_path"], "at": dt.datetime.now().isoformat(timespec="seconds")}
            save_cache(cache_path, cache)  # 每張都存，中斷也不會白跑
        except Exception as e:
            failed += 1
            print(f"  [Error] {m['relative_path']}: {e}")
    return failed


def import_old_cache(old_pkg: Path, cache_path: Path):
    """舊版快取 key 是圖片 id；依舊版 manifest 找到圖檔、算 md5，轉成新版 key。"""
    manifest = json.loads((old_pkg / "image_manifest.json").read_text(encoding="utf-8"))
    old = json.loads((old_pkg / "vlm_cache.json").read_text(encoding="utf-8"))
    cache = load_cache(cache_path)
    added = 0
    for m in manifest:
        text = old.get(m["id"])
        p = old_pkg / "images" / m["relative_path"]
        if not text or not p.exists():
            continue
        h = hashlib.md5(p.read_bytes()).hexdigest()
        if h not in cache:
            cache[h] = {"text": text, "model": "imported", "source": m["relative_path"], "at": "imported"}
            added += 1
    save_cache(cache_path, cache)
    print(f"[Import] 匯入 {added} 筆 VLM 結果 → {cache_path}（共 {len(cache)} 筆）")


def cache_text(entry):
    return entry["text"] if isinstance(entry, dict) else entry


# ==========================================
# 08：簡報/圖表檔
# ==========================================
def slide_title(text: str) -> str:
    for line in (text or "").splitlines():
        t = re.sub(r"^[#>\-*\s]+", "", line).replace("**", "").strip()
        if t:
            return t[:100]
    return ""


def render_slides(manifest, cache, base_url, sheet_order):
    slides = [m for m in manifest if m["category"] == "slide_or_chart"]
    lines = [
        "# ECG Visual Slides, Product Roadmaps, Migration Plans & Charts",
        "",
        f"> 本檔案整理自 Excel 各工作表內嵌的 **{len(slides)} 張簡報截圖、Product Roadmap、EOL Migration Plan、"
        "組織架構圖與價格趨勢圖**，每張附原圖連結與 VLM 解析出的文字內容。",
        "> 由 ecg_kb_builder.py 自動產生，請勿手動編輯。",
        "",
        "---",
        "",
    ]
    by_sheet = OrderedDict((s, []) for s in sheet_order)
    for m in slides:
        by_sheet.setdefault(m["sheet"], []).append(m)
    n = 0
    for sheet, items in by_sheet.items():
        if not items:
            continue
        n += 1
        lines += [f"## {n}. {SLIDE_SECTION_TITLES.get(sheet, sheet)} ({sheet})", ""]
        for m in items:
            entry = cache.get(m["md5"])
            text = cache_text(entry) if entry else ""
            fname = m["relative_path"].rsplit("/", 1)[-1]
            title = slide_title(text) or f"{sheet} slide"
            url = f"{base_url}/{m['relative_path']}"
            lines.append(f"### {title} (`{fname}`)")
            lines.append(f"- **Image**: [View Original Slide]({url}) (Row {m['row']}, Col {m['col']}, {m['width']}x{m['height']})")
            lines.append("- **VLM Extracted Details**:")
            if text:
                lines += ["  " + ln if ln.strip() else "" for ln in text.splitlines()]
            else:
                lines.append("  （尚未進行 VLM 解析）")
            lines.append("")
    return lines


# ==========================================
# 主流程
# ==========================================
def build(args):
    out = Path(args.out_dir)
    md_dir, img_dir = out / "md_knowledge", out / "images"
    if md_dir.exists() and any(md_dir.iterdir()) and not args.force:
        sys.exit(f"輸出資料夾 {md_dir} 已有檔案；請指定新的 --out-dir，或加 --force 覆寫")
    import shutil
    for d in (md_dir, img_dir):
        if d.exists():
            shutil.rmtree(d)
        d.mkdir(parents=True)

    print(f"[Extract] 讀取 {args.excel}")
    wb = load_workbook(args.excel, data_only=True)
    warns = []
    used = {sec["sheet"] for _, _, secs in LAYOUT for sec in secs}
    npi_sheets = {sec["sheet"] for _, _, secs in LAYOUT for sec in secs if sec["kind"] == "npi"}
    missing = sorted(used - set(wb.sheetnames))
    if missing:
        raise ValueError(f"Excel 缺少分頁：{', '.join(missing)}")
    unknown = [s for s in wb.sheetnames if s not in used and s not in IGNORED_SHEETS]
    for s in unknown:
        warns.append(f"分頁 {s!r} 不在設定內，內容沒有放進知識庫（圖片仍會收進 08）")

    manifest = extract_images(wb, img_dir, used, npi_sheets)
    base_url = (args.base_url or PLACEHOLDER).rstrip("/")
    for m in manifest:
        m["url"] = f"{base_url}/{m['relative_path']}"

    cache_path = Path(args.vlm_cache) if args.vlm_cache else out / "vlm_cache.json"
    vlm_failed = run_vlm(manifest, img_dir, cache_path, args) if args.run_vlm else 0

    stats = {}
    for fname, title, secs in LAYOUT:
        lines = [f"# {title}", "", ""]
        count = 0
        for sec in secs:
            g = SheetGrid(wb[sec["sheet"]])
            if sec["kind"] == "table":
                body, rows = render_table(g, sec, warns)
                count += len(rows)
            elif sec["kind"] == "npi":
                photos = {}
                for m in manifest:
                    if m["sheet"] == sec["sheet"] and m["category"] == "product_photo":
                        photos.setdefault(m["model_col"], []).append(m)
                body, n = render_npi(g, sec, photos, warns)
                count += n
            else:
                body, n = render_spec(g, sec, warns)
                count += n
            lines += body + ["", ""]
        text = "\n".join(lines).rstrip() + "\n"
        (md_dir / fname).write_text(text, encoding="utf-8")
        stats[fname] = {"items": count, "lines": text.count("\n"), "bytes": len(text.encode())}

    cache = load_cache(cache_path)
    slide_lines = render_slides(manifest, cache, base_url, wb.sheetnames)
    text = "\n".join(slide_lines).rstrip() + "\n"
    (md_dir / SLIDES_FILE).write_text(text, encoding="utf-8")
    slides = [m for m in manifest if m["category"] == "slide_or_chart"]
    no_vlm = [m["relative_path"] for m in slides if m["md5"] not in cache]
    stats[SLIDES_FILE] = {"items": len(slides), "lines": text.count("\n"), "bytes": len(text.encode())}

    for m in manifest:
        m.pop("url", None)
    (out / "image_manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    report = {
        "excel": str(Path(args.excel).resolve()),
        "excel_sha256": hashlib.sha256(Path(args.excel).read_bytes()).hexdigest(),
        "built_at": dt.datetime.now().isoformat(timespec="seconds"),
        "base_url": base_url,
        "files": stats,
        "images": {"product_photos": len(manifest) - len(slides), "slides": len(slides),
                   "slides_without_vlm": no_vlm, "vlm_failed": vlm_failed},
        "broken_images": sorted(set(BROKEN_IMAGES)),
        "unknown_sheets": unknown,
        "warnings": warns,
    }
    (out / "build_report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    for f, s in stats.items():
        print(f"  {f:<38} {s['items']:>5} 筆  {s['lines']:>5} 行")
    print(f"[Images] 產品照 {len(manifest) - len(slides)}、圖表 {len(slides)}（未解析 {len(no_vlm)}）")
    for w in warns + [f"略過壞圖片：{b}" for b in sorted(set(BROKEN_IMAGES))]:
        print(f"  ⚠️  {w}")
    print(f"[Done] {out}")


def main():
    p = argparse.ArgumentParser(description="ECG Excel → Markdown 知識庫（8 份檔案）+ 圖片 + VLM")
    p.add_argument("--excel", help="來源 Excel (.xlsx)")
    p.add_argument("--out-dir", default="./ECG_KB_Output", help="輸出資料夾（每次完整重建）")
    p.add_argument("--force", action="store_true", help="輸出資料夾已有內容時仍覆寫")
    p.add_argument("--base-url", default=os.environ.get("ECG_KB_IMAGE_BASE_URL", ""),
                   help="圖片網址前綴，例如 https://eiot.blob.core.windows.net/product/images")
    p.add_argument("--vlm-cache", default="", help="VLM 快取檔（預設 <out-dir>/vlm_cache.json）")
    p.add_argument("--import-cache", default="", help="把舊版套件資料夾的 vlm_cache.json 匯入 --vlm-cache 後結束")
    p.add_argument("--run-vlm", action="store_true", help="呼叫 VLM 解析尚未快取的圖表")
    p.add_argument("--provider", choices=["vllm", "gemini", "openai"], default="vllm")
    p.add_argument("--vllm-url", default=os.environ.get("VLLM_BASE_URL", "http://localhost:8000/v1"))
    p.add_argument("--vllm-model", default=os.environ.get("VLLM_MODEL", ""), help="留空則自動偵測")
    p.add_argument("--vllm-api-key", default=os.environ.get("VLLM_API_KEY", "EMPTY"))
    args = p.parse_args()

    if args.import_cache:
        if not args.vlm_cache:
            p.error("--import-cache 需要同時指定 --vlm-cache")
        import_old_cache(Path(args.import_cache), Path(args.vlm_cache))
        return
    if not args.excel:
        p.error("請提供 --excel")
    build(args)


if __name__ == "__main__":
    main()
