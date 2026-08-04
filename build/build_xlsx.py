#!/usr/bin/env python3
"""Build Coding_Tables.xlsx from the CSV files in tables/ and examples/.

The CSVs are the single source. This script only reformats them for readers who
would rather open a workbook than four text files. Never edit the workbook by
hand: edit the CSV and re-run this.

    python build/build_xlsx.py

Requires openpyxl.
"""

import csv
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "tables" / "Coding_Tables.xlsx"

# sheet name -> (path, subtitle shown under the sheet title)
SHEETS = [
    ("Table 2 Categories", "tables/01_activity_categories.csv",
     "The 14 learning activity categories (article Table 2)"),
    ("Table A1 Indicators", "tables/02_operational_indicators.csv",
     "Observable indicators, segment boundary rules, and code disambiguation (article Table A1)"),
    ("Table 3 Query Scheme", "tables/03_cognitive_query_scheme.csv",
     "Cognitive query and feedback categories (article Table 3). Only the four inquiry codes were applied."),
    ("Table 4 SRL Mapping", "tables/04_srl_phase_mapping.csv",
     "Activity code to Self-Regulated Learning phase (article Table 4). Interpretive layer, not a measurement."),
    ("Example Sequence", "examples/sample_coded_sequence.csv",
     "Constructed illustration, NOT study data. See examples/README.md."),
    ("Example Queries", "examples/sample_cognitive_queries.csv",
     "Constructed illustration, NOT study data. Joins to Example Sequence on segment_index."),
]

FONT = "Arial"
HEADER_FILL = PatternFill("solid", fgColor="D9D9D9")
THIN = Side(style="thin", color="A6A6A6")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)

# Column widths are capped so long rule text wraps instead of running off-screen.
MIN_W, MAX_W = 12, 60


def add_sheet(wb, name, csv_path, subtitle, first):
    rows = list(csv.reader((ROOT / csv_path).open(newline="", encoding="utf-8-sig")))
    if not rows:
        raise SystemExit(f"empty: {csv_path}")

    ws = wb.active if first else wb.create_sheet()
    ws.title = name

    ws["A1"] = name
    ws["A1"].font = Font(name=FONT, size=13, bold=True)
    ws["A2"] = subtitle
    ws["A2"].font = Font(name=FONT, size=9, italic=True, color="595959")
    ws["A3"] = f"Source: {csv_path} — edit the CSV, then re-run build/build_xlsx.py"
    ws["A3"].font = Font(name=FONT, size=8, color="808080")

    header, *body = rows
    top = 5

    for j, cell_text in enumerate(header, start=1):
        c = ws.cell(row=top, column=j, value=cell_text)
        c.font = Font(name=FONT, size=10, bold=True)
        c.fill = HEADER_FILL
        c.border = BORDER
        c.alignment = Alignment(vertical="center", wrap_text=True)

    for i, row in enumerate(body, start=top + 1):
        for j, cell_text in enumerate(row, start=1):
            c = ws.cell(row=i, column=j, value=cell_text)
            c.font = Font(name=FONT, size=10)
            c.border = BORDER
            c.alignment = Alignment(vertical="top", wrap_text=True)

    for j in range(1, len(header) + 1):
        longest = max(
            [len(str(ws.cell(row=r, column=j).value or "")) for r in range(top, top + len(body) + 1)]
        )
        ws.column_dimensions[get_column_letter(j)].width = max(MIN_W, min(MAX_W, longest + 2))

    ws.freeze_panes = ws.cell(row=top + 1, column=1)
    ws.auto_filter.ref = (
        f"A{top}:{get_column_letter(len(header))}{top + len(body)}"
    )
    return len(body)


def main():
    wb = Workbook()
    total = 0
    for k, (name, path, subtitle) in enumerate(SHEETS):
        total += add_sheet(wb, name, path, subtitle, first=(k == 0))
    OUT.parent.mkdir(exist_ok=True)
    wb.save(OUT)
    print(f"wrote {OUT.relative_to(ROOT)} — {len(SHEETS)} sheets, {total} data rows")


if __name__ == "__main__":
    main()
