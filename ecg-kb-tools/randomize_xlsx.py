#!/usr/bin/env python3
"""將一份 xlsx 內的文字與數字換成隨機內容，其餘（格式、公式、連結、圖片）保持不變。

用法：
    python3 randomize_xlsx.py input.xlsx                # 輸出 input_random.xlsx
    python3 randomize_xlsx.py input.xlsx -o out.xlsx
    python3 randomize_xlsx.py input.xlsx --seed 42      # 固定 seed，結果可重現

做法是直接改 xlsx（zip）內的 XML，不經過 openpyxl，所以沒改到的部分原封不動。
只用標準函式庫，不需安裝套件。

會換掉：儲存格文字、數字、日期、公式快取值、外部連結快取值、註解、
        文字方塊、超連結顯示文字、作者 / 最後修改者。
不會動：樣式、合併儲存格、欄寬列高、公式本身、超連結目標、文字中的 URL、
        工作表名稱、已定義名稱、資料驗證、條件式格式、圖片內容。
"""
import argparse
import hashlib
import html
import random
import re
import secrets
import sys
import zipfile
from pathlib import Path

CJK_POOL = (
    "山水木火土金日月星雲風雨花草石田林川海河湖光明青白紅綠高大小長新古東西南北"
    "春夏秋冬天地人心手足目口門窗書筆紙墨琴棋畫詩歌舞樂禮義信智仁和平安康福祥瑞"
    "松竹梅蘭菊荷柳桂楓桐鳥魚馬牛羊鹿鶴龍虎燕雁泉溪峰嶺谷原野城村橋路舟車燈鏡"
)
HIRAGANA = "".join(map(chr, range(0x3042, 0x3094)))
KATAKANA = "".join(map(chr, range(0x30A2, 0x30F4)))
HANGUL = "".join(map(chr, range(0xAC00, 0xAC00 + 500)))
UPPER = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
LOWER = UPPER.lower()
DIGITS = "0123456789"

# 不可更動的片段：網址、UNC 路徑、OOXML 的字元跳脫 (_x000D_)
KEEP_RE = re.compile(
    r"""(?:https?://|ftp://|file://|mailto:|www\.)[^\s"'<>，。；、（）]+"""
    r"""|\\\\[^\s"'<>]+"""
    r"""|_x[0-9A-Fa-f]{4}_"""
)

P = r"(?:[\w.-]+:)?"  # 可有可無的 XML namespace prefix


class Randomizer:
    def __init__(self, seed):
        self.seed = str(seed)

    def _rng(self, kind, value):
        # 同一次執行中，相同的原值一律換成相同的新值（表頭、分類值才會一致）
        h = hashlib.sha256(f"{self.seed}\0{kind}\0{value}".encode()).digest()
        return random.Random(h)

    @staticmethod
    def _char(c, rng):
        o = ord(c)
        if c.isdecimal():
            return rng.choice(DIGITS)
        if 0x4E00 <= o <= 0x9FFF or 0x3400 <= o <= 0x4DBF or 0xF900 <= o <= 0xFAFF:
            return rng.choice(CJK_POOL)
        if 0x3041 <= o <= 0x3096:
            return rng.choice(HIRAGANA)
        if 0x30A1 <= o <= 0x30FA:
            return rng.choice(KATAKANA)
        if 0xAC00 <= o <= 0xD7A3:
            return rng.choice(HANGUL)
        if c.isalpha():
            return rng.choice(UPPER if c.isupper() else LOWER)
        return c  # 標點、空白、換行、符號保留

    def text(self, s):
        rng = self._rng("text", s)
        out, pos = [], 0
        for m in KEEP_RE.finditer(s):
            out += [self._char(c, rng) for c in s[pos:m.start()]]
            out.append(m.group())
            pos = m.end()
        out += [self._char(c, rng) for c in s[pos:]]
        return "".join(out)

    def xml_text(self, escaped):
        return html.escape(self.text(html.unescape(escaped)), quote=True)

    def number(self, s, date_kind=None):
        try:
            x = float(s)
        except ValueError:
            return self.xml_text(s)
        if x == 0:
            return s
        rng = self._rng("num", s)
        if date_kind:
            day, frac = int(x), x - int(x)
            if day > 0:
                day = max(1, day + rng.choice([-1, 1]) * rng.randint(15, 540))
            if frac > 1e-9:
                frac = rng.randrange(1440) / 1440
            v = day + frac
            return str(int(v)) if v == int(v) else repr(v)
        sign = "-" if x < 0 else ""
        a = abs(x)
        if a == int(a) and a < 1e15:
            n = len(str(int(a)))
            lo = 10 ** (n - 1) if n > 1 else 1
            return sign + str(rng.randint(lo, 10 ** n - 1))
        if a < 1:  # 多半是百分比或比率，維持在 0~1
            return sign + repr(round(rng.uniform(0.01, 0.99), 4))
        dec = min(len(f"{a:.10f}".rstrip("0").split(".")[1]), 4)
        n = len(str(int(a)))
        v = rng.uniform(10 ** (n - 1), 10 ** n - 1)
        return sign + f"{v:.{max(dec, 1)}f}"


def date_styles(styles_xml):
    """回傳屬於日期 / 時間格式的 cellXfs 索引。"""
    date_ids = set(range(14, 23)) | set(range(27, 37)) | set(range(45, 48)) | set(range(50, 59))
    for tag in re.findall(rf"<{P}numFmt\b[^>]*>", styles_xml):
        i = re.search(r'numFmtId="(\d+)"', tag)
        code = re.search(r'formatCode="([^"]*)"', tag)
        if not (i and code):
            continue
        c = re.sub(r'"[^"]*"|\[[^\]]*\]|\\.|[_*].', "", html.unescape(code.group(1)))
        is_date = bool(re.search(r"[ymdhs]", c, re.I)) and c.lower() != "general"
        (date_ids.add if is_date else date_ids.discard)(int(i.group(1)))
    xfs = re.search(rf"<{P}cellXfs\b[^>]*>(.*?)</{P}cellXfs>", styles_xml, re.S)
    out = set()
    if xfs:
        for idx, tag in enumerate(re.findall(rf"<{P}xf\b[^>]*>", xfs.group(1))):
            m = re.search(r'numFmtId="(\d+)"', tag)
            if m and int(m.group(1)) in date_ids:
                out.add(idx)
    return out


def sub_element_text(xml, tag, fn):
    return re.sub(
        rf"(<({P}{tag})(?:\s[^<>]*)?(?<!/)>)([^<]*)(</\2>)",
        lambda m: m.group(1) + fn(m.group(3)) + m.group(4),
        xml,
    )


def process_sheet(xml, rz, dates, external=False):
    cell_re = re.compile(rf"(<({P}(?:c|cell))\b([^<>]*?)(?<!/)>)(.*?)(</\2>)", re.S)

    def cell(m):
        attrs, body = m.group(3), m.group(4)
        t = re.search(r'\bt="(\w+)"', attrs)
        t = t.group(1) if t else "n"
        if t == "inlineStr":
            body = sub_element_text(body, "t", rz.xml_text)
        elif t == "str":
            body = sub_element_text(body, "v", rz.xml_text)
        elif t == "n":
            s = re.search(r'\bs="(\d+)"', attrs)
            is_date = not external and (int(s.group(1)) if s else 0) in dates
            body = sub_element_text(body, "v", lambda v: rz.number(v, is_date))
        # t="s" 是 sharedStrings 索引；b / e 是布林與錯誤值，都不動
        return m.group(1) + body + m.group(5)

    xml = cell_re.sub(cell, xml)
    return re.sub(
        rf"<{P}hyperlink\b[^<>]*>",
        lambda m: re.sub(
            r'\b(display|tooltip)="([^"]*)"',
            lambda a: f'{a.group(1)}="{rz.xml_text(a.group(2))}"',
            m.group(),
        ),
        xml,
    )


def force_recalc(xml):
    if "fullCalcOnLoad" in xml:
        return xml
    return re.sub(rf"<({P}calcPr)\b", r'<\1 fullCalcOnLoad="1"', xml, count=1)


def randomize(src, dst, seed):
    rz = Randomizer(seed)
    with zipfile.ZipFile(src) as zin:
        names = zin.namelist()
        dates = date_styles(zin.read("xl/styles.xml").decode()) if "xl/styles.xml" in names else set()
        with zipfile.ZipFile(dst, "w") as zout:
            for info in zin.infolist():
                data = zin.read(info)
                n = info.filename
                new = None
                if n == "xl/sharedStrings.xml" or re.match(r"xl/(tables/.*|comments[^/]*)\.xml$", n):
                    xml = data.decode()
                    if n.startswith("xl/tables/"):
                        # 表格欄名必須與表頭儲存格一致，用同一組對應
                        new = re.sub(
                            rf'(<{P}tableColumn\b[^<>]*?\bname=")([^"]*)',
                            lambda m: m.group(1) + rz.xml_text(m.group(2)), xml)
                    else:
                        new = sub_element_text(xml, "t", rz.xml_text)
                        new = sub_element_text(new, "author", rz.xml_text)
                elif re.match(r"xl/worksheets/[^/]+\.xml$", n):
                    new = process_sheet(data.decode(), rz, dates)
                elif re.match(r"xl/externalLinks/[^/]+\.xml$", n):
                    new = process_sheet(data.decode(), rz, dates, external=True)
                elif re.match(r"xl/(drawings|charts)/[^/]+\.(xml|vml)$", n):
                    xml = data.decode()
                    new = sub_element_text(xml, "a:t", rz.xml_text)
                    if "/charts/" in n:
                        new = sub_element_text(new, "c:v", rz.number)
                elif n == "docProps/core.xml":
                    new = data.decode()
                    for tag in ("creator", "lastModifiedBy", "title", "subject", "description", "keywords"):
                        new = sub_element_text(new, tag, rz.xml_text)
                elif n == "xl/workbook.xml":
                    # 要 Excel 開檔時用新數值重算公式
                    new = force_recalc(data.decode())
                zout.writestr(info, data if new is None else new.encode(),
                              compress_type=info.compress_type)


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input", type=Path)
    ap.add_argument("-o", "--output", type=Path, help="輸出路徑（預設：<原檔名>_random.xlsx）")
    ap.add_argument("--seed", help="亂數種子；不給則每次結果不同")
    a = ap.parse_args()

    if a.input.suffix.lower() not in (".xlsx", ".xlsm"):
        sys.exit("只支援 .xlsx / .xlsm（.xls 請先另存成 .xlsx）")
    if not a.input.is_file():
        sys.exit(f"找不到檔案：{a.input}")
    out = a.output or a.input.with_name(f"{a.input.stem}_random{a.input.suffix}")
    if out.resolve() == a.input.resolve():
        sys.exit("輸出路徑不可與原檔相同")

    tmp = out.with_name(out.name + ".part")
    try:
        randomize(a.input, tmp, a.seed if a.seed is not None else secrets.token_hex(16))
        tmp.replace(out)
    finally:
        tmp.unlink(missing_ok=True)
    print(f"完成：{out}")


if __name__ == "__main__":
    main()
