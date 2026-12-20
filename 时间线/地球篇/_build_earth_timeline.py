"""把 地球篇时间线.md 解析成页面与 Excel 用的数据。

产物（都在本目录）：
- 地球篇时间线数据.js：「四、详细时间线」的事件，供时间线页与原表页使用
- 影实地球篇时间线.xlsx：Excel 原表（事件 / 纪年与推算 / 文库疑点 三张表）

用法（在本目录下）：python _build_earth_timeline.py
兼容 Python 3.9；生成 xlsx 需要 openpyxl。改了 md 后重新跑一次即可。
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "地球篇时间线.md"
OUT_JS = HERE / "地球篇时间线数据.js"
OUT_XLSX = HERE / "影实地球篇时间线.xlsx"


def split_row(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def is_separator(cells):
    return all(set(c) <= set("-: ") for c in cells)


def plain(text):
    """去掉 md 标记，用于 Excel 单元格。"""
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = text.replace("**", "").replace("`", "")
    return text


def parse_events(lines):
    in_section = False
    era = ""
    sub = ""
    groups = []
    current = None
    for line in lines:
        if line.startswith("## "):
            in_section = line.startswith("## 四、")
            continue
        if not in_section:
            continue
        if line.startswith("### "):
            era = line[4:].strip()
            sub = ""
            current = None
            continue
        if line.startswith("#### "):
            sub = line[5:].strip()
            current = None
            continue
        if not line.startswith("|"):
            continue
        cells = split_row(line)
        if len(cells) != 3 or cells[0] == "时间" or is_separator(cells):
            continue
        if current is None:
            current = {"era": era, "sub": sub, "events": []}
            groups.append(current)
        current["events"].append({"time": cells[0], "text": cells[1], "source": cells[2]})
    return groups


def parse_tables(lines, prefixes):
    """取 prefixes 开头的 ## 小节里的所有表，返回 [(小节标题, [rows...])]。"""
    result = []
    section = None
    rows = None
    for line in lines + ["## END"]:
        if line.startswith("## "):
            if section and rows:
                result.append((section, rows))
            section = line[3:].strip() if any(line.startswith("## " + p) for p in prefixes) else None
            rows = []
            continue
        if section is None:
            continue
        if line.startswith("|"):
            cells = split_row(line)
            if is_separator(cells):
                continue
            rows.append([plain(c) for c in cells])
        elif rows and rows[-1] != []:
            rows.append([])  # 表与表之间空一行
    return result


def write_xlsx(groups, tables_info, tables_doubt):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter

    head_fill = PatternFill("solid", fgColor="1F2937")
    time_fill = PatternFill("solid", fgColor="F3F4F6")
    head_font = Font(color="FFFFFF", bold=True, name="Microsoft YaHei", size=11)
    body_font = Font(name="Microsoft YaHei", size=10)
    title_font = Font(name="Microsoft YaHei", size=14, bold=True, color="111827")
    wrap = Alignment(wrap_text=True, vertical="top")

    wb = Workbook()

    ws = wb.active
    ws.title = "事件"
    ws["A1"] = "《想要成为影之实力者》地球篇时间线（文库版 · ECC 纪年）"
    ws["A1"].font = title_font
    ws["A2"] = "文库版；动画版（剧场版《残响篇》）可能改动较大。出处：篇1～篇4 = 第四章～终章；外 = 动画官网 / 设定卡。"
    ws["A2"].font = body_font
    header = ["阶段", "日", "时间", "事件", "出处"]
    for col, name in enumerate(header, 1):
        cell = ws.cell(row=4, column=col, value=name)
        cell.fill = head_fill
        cell.font = head_font
        cell.alignment = wrap
    row = 5
    for g in groups:
        for event in g["events"]:
            values = [g["era"], g["sub"], event["time"], plain(event["text"]), plain(event["source"])]
            for col, value in enumerate(values, 1):
                cell = ws.cell(row=row, column=col, value=value)
                cell.font = body_font
                cell.alignment = wrap
                if col <= 3:
                    cell.fill = time_fill
            row += 1
    for col, width in enumerate([26, 14, 20, 80, 14], 1):
        ws.column_dimensions[get_column_letter(col)].width = width
    ws.freeze_panes = "A5"

    def sheet_from_tables(title, tables):
        sheet = wb.create_sheet(title)
        r = 1
        for name, rows in tables:
            sheet.cell(row=r, column=1, value=name).font = title_font
            r += 1
            first = True
            for cells in rows:
                if not cells:
                    r += 1
                    first = True
                    continue
                for col, value in enumerate(cells, 1):
                    cell = sheet.cell(row=r, column=col, value=value)
                    cell.alignment = wrap
                    if first:
                        cell.fill = head_fill
                        cell.font = head_font
                    else:
                        cell.font = body_font
                first = False
                r += 1
            r += 1
        for col, width in enumerate([30, 60, 40, 20], 1):
            sheet.column_dimensions[get_column_letter(col)].width = width

    sheet_from_tables("纪年与推算", tables_info)
    sheet_from_tables("文库疑点", tables_doubt)
    wb.save(str(OUT_XLSX))


def main():
    lines = SRC.read_text(encoding="utf-8").splitlines()
    groups = parse_events(lines)
    OUT_JS.write_text(
        "window.shadowEarthTimeline = " + json.dumps({"groups": groups}, ensure_ascii=False, indent=1) + ";\n",
        encoding="utf-8",
    )
    total = sum(len(g["events"]) for g in groups)
    print("wrote %s: %d groups, %d events" % (OUT_JS.name, len(groups), total))

    info = parse_tables(lines, ["一、", "二、", "三、"])
    doubt = parse_tables(lines, ["五、"])
    try:
        write_xlsx(groups, info, doubt)
        print("wrote %s" % OUT_XLSX.name)
    except ImportError:
        print("未安装 openpyxl，跳过 xlsx（pip install openpyxl）")


if __name__ == "__main__":
    main()
