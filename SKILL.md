---
name: odoo-sow
description: Fill out an Odoo Enterprise v20 Scope of Work (SOW) with Odoo solutions from the Master Canned Responses file. Use whenever the user shares a SOW (a Google Sheets URL or an .xlsx based on the "PRES BU - SOW Template") and asks to fill it out, complete it, answer it, add Odoo solutions or responses, or review client requirements against canned responses. Writes Column C (Odoo Solution) and Column D (Functionality), flags non-standard rows in green, and reports flagged rows and risks in chat.
---

# Fill an Odoo v20 Scope of Work

The user is an Odoo BSA/presales consultant. Sales reps fill the SOW's Column B
(Client Requirements) with the client. Your job is to fill Column C (Odoo Solution)
and Column D (Functionality) **using the Master Canned Responses verbatim**, flag
anything non-standard in green, and report flags and risks in chat. All work is for
**Odoo Enterprise v20**.

Read `references/style-guide.md` before writing any answer. It records the exact
conventions from the user's own completed SOWs.

## Resources

| Path | What |
|---|---|
| `~/Desktop/SOW-Skill/Master Canned Responses Sheet.xlsx` | Source of every answer. Use tab **"v20 Revised Responses"** only (the 19.4 tab is obsolete). Columns: B Implementation Questions, C Standard 'Yes', D Unknown / No / Standard, E Alternate Responses, F Notes (internal, never copy into a SOW). Tab **"Risks Bank"** has standard risk wording. |
| `~/Desktop/SOW-Skill/Sample SOW 1-4.xlsx` | The user's completed examples. Consult when unsure how a row is usually answered. |
| `~/Desktop/SOW-Skill/PRES BU - SOW Template (Sept 26).xlsx` | Blank template. |
| `scripts/read_sow.py` | Reads a SOW (.xlsx, or a JSON dump of Google Sheets values) and pairs every question with its master entry (yes / no / alternate / notes + match score). |
| `scripts/extract_master.py` | Dumps the master to JSON. |
| `scripts/write_sow_xlsx.py` | Writes answers + green flags into a copy of an .xlsx SOW. |

Run scripts with `python3 -I <skill-dir>/scripts/<name>.py`. If the master file is not
at the default path, ask the user where it is and pass `--master`.

## Step 1: Get the SOW

The user normally gives a Google Sheets URL. Work on the tab **"1. SOW"** only.

**Path A: Google Sheets connector available** (search deferred tools for "google sheets").
Load the `google-workspace` skill and read its `references/sheets.md` first. Read
`'1. SOW'!A1:E260` with the values tool, save the 2-D array to a JSON file in the
scratchpad, and run `read_sow.py <that file>`.

**Path B: no Sheets connector.** Do not build a workaround on your own. Tell the user,
in one short message, that you can't open the Google Sheet directly and give the two options:
1. Connect Google Sheets (claude.ai → Settings → Connectors → Google Drive / Google
   Sheets), then start a new Claude Code session; answers and green flags then land in their sheet directly.
2. Download the sheet (File → Download → Microsoft Excel .xlsx) into `~/Downloads`
   and tell you the file name. You fill a copy and save it as
   `~/Downloads/<original name> - Filled.xlsx` for them to upload or copy back.

Only continue once they pick one.

## Step 2: Understand the business

Before answering any row, read rows 2-9 (Company Name, Size, Industry, Number of
Companies, Timeline, Possible Risk, Summary of Business Operations, Pain Points) and
all of Column B. Build a mental picture of their operations and core software needs.
Requirements in one row often affect another (e.g. reordering rules or MTO make
vendor pricelists necessary even if the client said "No" to vendor pricelists).

## Step 3: Decide each row

For every question row, use the matched master entry from `read_sow.py` (check
`match.score`; below ~0.7, confirm the match by reading the question yourself).

| Column B says | Column C | Column D |
|---|---|---|
| Blank, whole section/app never filled in and not in scope | Leave blank | Leave blank |
| Blank, but the app is in scope | Baseline for that app (employee import, standard invoice report, fleet odometer…) → Yes text, `Standard`; optional feature nobody asked for → `Not in scope.` | as left |
| "No", "N/A", "None", "Not discussed", "TBD", "unspecified", "Not in scope", or otherwise declines | `Not in scope.` (unless the item is still a baseline or dependency, see style guide) | Blank |
| Needs the feature and the canned response solves it | Master **Standard 'Yes'** text, verbatim | `Standard` |
| Simpler/baseline need, unknown, or the "No/Standard" variant fits better | Master **Unknown / No / Standard** text, verbatim | `Standard` |
| Needs extra info the master gives in Alternate Responses **and the client asked for it directly** | Chosen response, then a blank line, then the **Alternate** text, verbatim. Alternates are opt-in: don't append one just because a related app is in scope (e.g. no dropship margin note on the margins row unless the client asks about dropship margins) | `Standard` |
| A **standard** Odoo feature the master has no canned text for (often the "Other requirements" rows), or a canned response that covers only part of a standard need | A short, plain standard solution in the user's voice (see style guide, "Learned from final SOWs"), or a cross-reference to the row that already answers it. Append it after the canned text when both apply. Not green. | `Standard` |
| Customization that Studio can handle (approval rules, automated follow-ups, report tweaks, extra fields) | Canned text for the standard part, then a short note that Studio only is in scope and details are set at kickoff (see style guide, Groupe SBSE). Not green. | `Customization` |
| Reporting/dashboard wishes (KPIs, governance dashboards, drill-downs) | Standard reporting canned text + Dashboards canned text (client builds dashboards, BSA trains/supports) + one line per named need. Not green. | `Standard` |
| Automation/integration with no connector, where the rest of the need is standard (e.g. auto-sending POs into a vendor's own Odoo) | Standard solution for the manual part, a blank line, then a note that the automation may require customization and custom code, is not in scope, and BSA and client will discuss OOTB options vs customization (style guide, Thread Climbing). Not green. | `Standard` |
| Clearly a code development (no Studio path) | The canned text for the standard part if one applies, otherwise leave C blank. **Fill C green.** Never write a custom or development solution in the SOW. | Blank |

Rules:
- **OVERRIDE (user, 2026-12-03): Column C holds ONLY master canned text, verbatim.** No own sentences, notes, cross-references, Studio notes or "may require customization" lines, even where the table above says to write or append them. If Column B asks for anything the canned text doesn't cover, write the canned text, fill C green (D blank), and list the uncovered items in chat.
- **Never modify canned text.** Only replace explicit placeholders (`COUNTRY`, `___`,
  `________`) with the client's value. Do not trim, reword, merge, or add sentences.
- Confirm the canned response actually solves the stated requirement. If it only
  partly does, use it for the standard part and append a short standard line or a
  `Note:` that sets expectations (what Odoo won't do). Flag green only when the gap
  needs code development.
- Never change Columns A/B, rows 1-9, the Phase column (E), or any other tab.
- If Column C already has content, leave it alone and mention it in chat, unless the
  user says to overwrite.
  A lone placeholder such as `.` or `-` counts as empty.
- Do not be verbose and take no creative liberty: no extra notes, tips or
  suggestions in the SOW.

## Step 4: Write

**Path A (connector):** write C/D values as raw strings (not parsed input, so text
like "1" or dates stay as typed) and set the background of each flagged C cell to
green `#B6D7A8`, following the google-workspace sheets reference. Re-read the range afterwards to verify.

**Path B (.xlsx):** put the answers in a JSON list
`[{"row": 12, "C": "...", "D": "Standard", "flag": false}, ...]` in the scratchpad, then run
`write_sow_xlsx.py <downloaded.xlsx> <answers.json> "~/Downloads/<name> - Filled.xlsx"`.
Spot-check a few rows by re-reading the output with `read_sow.py`.

## Step 5: Report in chat

Keep it short and scannable:

1. **Flagged for review:** one line per row: `Row N – <short question>: <why>`. List
   green (code development) rows first, then `Customization` (Studio) rows so the user
   can check that the Studio scope is realistic. For development, add a 1-2 sentence
   suggested solution (this goes in chat only, never in the SOW).
2. **Risks:** anything that threatens success: an aggressive go-live timeline,
   required developments, large data/SKU volumes or historical data imports,
   integrations or third-party apps, multi-company/multi-country, budget sensitivity,
   unclear requirements, key-user availability, and so on. Use your own judgment too.
   Where a "Risks Bank" entry fits, reuse its wording so the user can paste it.
3. **Notes:** rows you could not match confidently, pre-filled cells you skipped,
   and where the output is (sheet link or file path).

## Next step
After Julia reviews the filled SOW and does her estimation math, the
`quickstart-estimations` skill (folder `quickstart-estimations/` in this repo) writes the
estimation email. Keep the Step 5 risk list handy; she picks which risks go in it.
