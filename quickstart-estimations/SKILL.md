---
name: quickstart-estimations
description: Draft client-facing Odoo Quickstart estimations (emails to the AE) from Julia's JUEA estimation sheet. Use whenever Julia asks to write, draft, format, or turn around an estimation, quote hours for an SOW, or mentions JUEA, rounded total, safety buffer, out-of-scope items, or identified risks for an Odoo implementation — even if she doesn't say "skill" or "template".
---

# Quickstart Estimations

Turn JUEA sheet numbers + SOW scope into a client-facing estimation message for the account executive (AE).

## Where this fits
Workflow: (1) I fill the SOW with the `odoo-sow` skill, (2) Julia reviews and modifies it,
(3) **Julia does the estimation math** in her JUEA sheet, (4) I turn her numbers and the
items she indicates into the client-facing email. I do not propose hours unless she asks.

## References
| File | Use |
|---|---|
| `references/estimation-method.md` | How the JUEA sheet is built (× 1.3 PM factor, phases, multi-company %, developments), rounding, per-app hour benchmarks for discrepancy checks, extra email patterns. Read first. |
| `assets/client-estimation-template.md` | Exact wording and order of the email. |
| `~/Desktop/SOW-Skill/Sample Estimations.txt` (and `.pdf`) | Four emails Julia actually sent. Match their tone. |
| `~/Desktop/SOW-Skill/Estimation Formatting Guidelines.pdf` | Her original formatting rules. |
| `~/Desktop/SOW-Skill/JUEA Estimations.xlsx` | Snapshot of her sheet (2026-11-25). She usually sends the current block or a newer file. |
| `~/Desktop/SOW-Skill/Master Canned Responses Sheet.xlsx` → tab "Risks Bank" | Risk wording. |

## Steps
1. Read Julia's JUEA block (pasted, or from the sheet she points to; use the latest
   `REVISED` block). Compute the calculated total per `estimation-method.md` and confirm
   the rounded total and buffer with her numbers.
2. Compare each app's hours to the benchmarks; mention big gaps in chat only.
3. Collect the risks / out-of-scope items she indicated (chat or JUEA notes columns),
   word them from the Risks Bank and the filled SOW's context.
4. Write the email.
5. If I proposed hours (only when she asks) and she then shares her final block, compare
   app by app and add an entry to the calibration log in `estimation-method.md`.

## Inputs to collect (ask only for what's missing)
- AE name
- Rounded Total and calculated (fractional) total from the JUEA sheet (compute it if she gives the block)
- Number of companies; number of phases (or "No Phasing Indicated"); developments, if any
- Apps in scope
- Out of scope items, identified risks (risk wording comes from Julia's Risks Bank)

## Rules
1. **Hours:** Only ever show the Rounded Total (a multiple of 25), plus phase totals and
   development estimates when present. Never show the fractional estimate or per-app hours.
2. **Never change Julia's hours.** If one differs significantly from her past
   estimations (benchmarks), flag it to her in chat.
3. **Only write risks and out-of-scope items she indicates** (in chat or in the JUEA
   notes columns). I may suggest others in chat, never in the email unless she approves.
4. **Buffer sentence** — buffer = rounded total − calculated total. Pick exactly one:
   - < 5 hrs (including rounding down) → "No buffer" sentence (suggest adding time for training/support, later phases, or post-go-live)
   - ~5–10 hrs → "small amount of safety buffer" sentence
   - > 10 hrs → "healthy amount of buffer" sentence
5. **Breakdown line** (`XX Company - Phases - Hours`): bold, larger font than surrounding lines.
6. *Project Kickoff* and *Project Management*: always italic (not underlined).
   - **Phased estimations:** each phase gets a `Phase N: XX Hours` line (rounded, multiple of 25,
     summing to the total; when the sheet only rounds the grand total, split it into
     multiples of 25 and confirm with Julia). *Project Kickoff* + *Project Management* open
     **Phase 1**; *Project Management* also opens **every later phase** (Kickoff only in Phase 1).
7. App labels:
   - Barcode and Dashboards → `App - *Training and Support*`
   - All other apps → `App - *Implementation and Training*`
   - The label text is always italic; app name is not.
8. **Spacing:** Project Kickoff through the last app line is one block joined by line breaks (no blank lines/separate paragraphs). The two closing lines are joined the same way.
9. **Empty sections:** If no Out of Scope items or no Identified Risks, keep the heading with one bullet: "None identified".
10. Out-of-scope and risk items: lead with the item in bold.
11. Always close with "Please let me know if you have any questions on this SOW or estimation." / "Thank you and good luck!"

## Template
See `assets/client-estimation-template.md` for the exact wording and order.

## Output
Write the estimation as an HTML file (`estimation-<client>.html`) in `~/Downloads` so it pastes into email with formatting intact:
- breakdown line as `<p><strong style="font-size:1.25em">…</strong></p>`
- the Kickoff→apps block and the closing lines as single `<p>` elements using `<br>` between lines
- italics via `<em>`, bullets via `<ul><li>`
Then tell Julia the file path. Keep any chat commentary to one or two lines, plus any hour discrepancies flagged.
