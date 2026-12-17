#!/usr/bin/env python3
"""產生 ecg-kb 知識庫索引 INDEX.md。

用法：python3 -I build_index.py <knowledge 目錄> <輸出 INDEX.md>
"""
import re, sys
from pathlib import Path
from collections import defaultdict
kdir = Path(sys.argv[1]); out = Path(sys.argv[2])
files = sorted(kdir.glob("*.md"))
model_re = re.compile(r'\b(?:AIMB|SOM|MIO|MIOe|ARK|EPC|DS|AIR|ROM|RSB|AOM|EBC|PCM|PCE|ASMB|AFE|UNO|MIC|ASR|ESRP|PCA|SKY|AIW|DMS|AMAX|TPC|PPC|FWA|VEGA|AFC|RISC)-[A-Z0-9]{2,}[A-Z0-9]*\b')
lines_out = ["# 知識庫索引（INDEX）",
  "", "用 `read` 讀取檔案時，請帶 offset（起始行）與 limit（行數），只讀需要的區段。",
  "路徑都相對於 workspace，例如 `knowledge/05_Spec_Guide_AIMB_ESBC.md`。", "",
  "## 一、檔案與章節目錄（`檔名:起始行`）", ""]
models = defaultdict(lambda: defaultdict(list))
for f in files:
    text = f.read_text(encoding="utf-8").splitlines()
    lines_out.append(f"### {f.name}（共 {len(text)} 行）")
    if f.name.startswith("09_ISG_"):
        # ISG Product Life Cycle 有 600 多個型號，型號索引獨立在 09_ISG_Model_Index.md，這裡只指路
        if f.name == "09_ISG_Model_Index.md":
            lines_out.append("- IPC、Server、ITS、IVS、ECU、AIR、SKY、HPC、Blade IPC、Machine Vision、工業 GPU 等型號"
                             "（例如 IPC-、PCE-、PCA-、ASMB-、ITA-、ECU-、SKY-、HPC-、MIC-、AIMB-7xx）的索引在這一份，"
                             "下面第二節沒有列")
        else:
            for i, l in enumerate(text, 1):
                if l.startswith("## "):
                    lines_out.append(f"- L{i}: {l[3:]}")
        lines_out.append("")
        continue
    for i, l in enumerate(text, 1):
        m = re.match(r'^(#{1,3}) (.*)', l)
        if m and len(m.group(1)) >= 2:
            title = re.sub(r'\]\([^)]*\)', ']', m.group(2)).replace('[','').replace(']','')
            ind = "  " if len(m.group(1)) == 3 else ""
            lines_out.append(f"{ind}- L{i}: {title[:120]}")
        for mm in set(model_re.findall(l)):
            models[mm][f.name].append(i)
    lines_out.append("")
lines_out += ["## 二、型號索引（型號 → 出現的檔案與行號）", "",
  "每個檔案最多列 8 個行號，`…` 表示還有更多。表格型資料（04、07）的型號以表格列為單位。", ""]
for mdl in sorted(models):
    parts = []
    for fn, ls in models[mdl].items():
        s = ",".join(map(str, ls[:8])) + ("…" if len(ls) > 8 else "")
        parts.append(f"{fn[:2]}:{s}")
    lines_out.append(f"- **{mdl}** — " + "; ".join(parts))
lines_out += ["", "檔名代號：" + "、".join(f"`{f.name[:2]}`={f.name}" for f in files if not f.name.startswith("09_ISG_"))]
out.write_text("\n".join(lines_out) + "\n", encoding="utf-8")
print(len(models), "models;", out.stat().st_size, "bytes;", len(lines_out), "lines")
