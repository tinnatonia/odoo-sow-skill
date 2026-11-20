#!/usr/bin/env python3
"""Extract the v20 Master Canned Responses into JSON.

Usage: extract_master.py [MASTER_XLSX] > master.json

Each entry: row, section, question, yes (Standard 'Yes'), no (Unknown/No/Standard),
alternate (Alternate Responses), notes (internal BSA notes - never copy into a SOW).
"""
import json
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import openpyxl  # noqa: E402
from common import DEFAULT_MASTER, MASTER_SHEET, HEADER_FILL, fill_of  # noqa: E402


def extract(path):
    ws = openpyxl.load_workbook(path, data_only=True)[MASTER_SHEET]
    out, section = [], None
    for r in range(2, ws.max_row + 1):
        b = ws[f"B{r}"].value
        if not b or str(b).strip() == "Implementation Questions":
            continue
        vals = {k: ws[f"{k}{r}"].value for k in "CDEF"}
        is_header = fill_of(ws[f"B{r}"]) == HEADER_FILL or (
            not any(vals.values()) and "?" not in str(b) and len(str(b)) < 80
            and not str(b).lower().startswith(("please", "provide", "what", "how")))
        if is_header:
            section = " ".join(str(b).split())
            continue
        out.append({
            "row": r,
            "section": section,
            "question": str(b).strip(),
            "yes": vals["C"],
            "no": vals["D"],
            "alternate": vals["E"],
            "notes": vals["F"],
        })
    return out


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_MASTER
    json.dump(extract(path), sys.stdout, indent=1, ensure_ascii=False)
