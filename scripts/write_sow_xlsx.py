#!/usr/bin/env python3
"""Write answers into a copy of a SOW .xlsx (fallback when the Google Sheets
connector is not available).

Usage: write_sow_xlsx.py SOW.xlsx ANSWERS.json OUT.xlsx [--overwrite]

ANSWERS.json: [{"row": 12, "C": "...", "D": "Standard", "flag": false}, ...]
  - "C" / "D" are written only into empty cells (or a lone "." / "-") unless --overwrite.
  - "flag": true fills column C of that row green.
Prints a summary of what was written and what was skipped.
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import openpyxl  # noqa: E402
from openpyxl.styles import PatternFill, Alignment  # noqa: E402
from common import SOW_SHEET, GREEN  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("sow")
    ap.add_argument("answers")
    ap.add_argument("out")
    ap.add_argument("--overwrite", action="store_true")
    args = ap.parse_args()

    wb = openpyxl.load_workbook(args.sow)
    ws = wb[SOW_SHEET]
    green = PatternFill(fill_type="solid", start_color=GREEN, end_color=GREEN)
    written, skipped = 0, []
    for ans in json.load(open(args.answers)):
        r = int(ans["row"])
        for col in ("C", "D"):
            if col not in ans or ans[col] is None:
                continue
            cell = ws[f"{col}{r}"]
            placeholder = isinstance(cell.value, str) and cell.value.strip() in ("", ".", "-")
            if cell.value is not None and not placeholder and not args.overwrite:
                skipped.append(f"{col}{r}")
                continue
            cell.value = ans[col]
            al = cell.alignment
            cell.alignment = Alignment(wrap_text=True, vertical=al.vertical or "top",
                                       horizontal=al.horizontal)
            written += 1
        if ans.get("flag"):
            ws[f"C{r}"].fill = green
    wb.save(args.out)
    print(f"Wrote {written} cells to {args.out}")
    if skipped:
        print("Skipped (already filled): " + ", ".join(skipped))


if __name__ == "__main__":
    main()
