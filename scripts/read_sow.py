#!/usr/bin/env python3
"""Read a client SOW and pair every question with its Master Canned Responses entry.

Usage:
  read_sow.py SOW.xlsx [--master MASTER_XLSX] > sow.json
  read_sow.py VALUES.json [--master MASTER_XLSX] > sow.json

VALUES.json is the 2-D array of rows from the '1. SOW' tab as returned by a Google
Sheets get_values call (row 1 first, columns A..E), or {"values": [[...], ...]}.

Output: {"context": {label: value} for rows 2-9,
         "rows": [{row, section, question, requirement, solution, functionality,
                   phase, match: {master_row, score, yes, no, alternate, notes}}]}
"""
import argparse
import difflib
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (DEFAULT_MASTER, SOW_SHEET, HEADER_FILL, SUBHEADER_FILL,  # noqa: E402
                    SUBSECTION_FILL, norm, fill_of)
from extract_master import extract  # noqa: E402


def load_rows(path):
    """Return list of (row_number, [A..E values], is_header)."""
    if path.endswith(".json"):
        data = json.load(open(path))
        values = data.get("values", data) if isinstance(data, dict) else data
        rows = []
        for i, vals in enumerate(values, start=1):
            vals = (list(vals) + [None] * 5)[:5]
            a = str(vals[0] or "")
            # Without fills, a header is a row with text only in A and no "?".
            is_header = bool(a) and not any(vals[1:]) and "?" not in a and i > 9 \
                and len(a) < 80 and not a.lower().startswith(("please", "provide", "what", "how", "is ", "do", "are", "will", "if", "interested", "other", "e-mail:", "social:", "sms:", "marketing automation:"))
            rows.append((i, vals, is_header))
        return rows
    import openpyxl
    ws = openpyxl.load_workbook(path)[SOW_SHEET]
    rows = []
    for r in range(1, ws.max_row + 1):
        vals = [ws[f"{k}{r}"].value for k in "ABCDE"]
        f = fill_of(ws[f"A{r}"])
        rows.append((r, vals, f in (HEADER_FILL, SUBSECTION_FILL) and r > 9))
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("sow")
    ap.add_argument("--master", default=DEFAULT_MASTER)
    args = ap.parse_args()

    master = extract(args.master)
    mkeys = [norm(m["question"]) for m in master]

    context, out, section = {}, [], None
    for r, vals, is_header in load_rows(args.sow):
        a, b, c, d, e = vals
        if not a:
            continue
        if r < 2:
            continue
        if 2 <= r <= 9:
            context[" ".join(str(a).split())] = b
            continue
        if is_header:
            section = " ".join(str(a).split())
            continue
        if str(a).strip() == "Implementation Questions":
            continue
        q = norm(a)
        scores = [difflib.SequenceMatcher(None, q, k).ratio() for k in mkeys]
        best = max(range(len(scores)), key=scores.__getitem__) if scores else None
        match = None
        if best is not None:
            m = master[best]
            match = {"master_row": m["row"], "master_section": m["section"],
                     "score": round(scores[best], 2), "yes": m["yes"], "no": m["no"],
                     "alternate": m["alternate"], "notes": m["notes"]}
        out.append({"row": r, "section": section, "question": a, "requirement": b,
                    "solution": c, "functionality": d, "phase": e, "match": match})

    json.dump({"context": context, "rows": out}, sys.stdout, indent=1,
              ensure_ascii=False, default=str)


if __name__ == "__main__":
    main()
