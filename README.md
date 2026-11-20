# odoo-sow

A Claude Code skill that fills out Odoo Enterprise v20 Scope of Work (SOW) spreadsheets
using the Master Canned Responses file.

## Install

```
git clone https://github.com/tinnatonia/odoo-sow-skill ~/.claude/skills/odoo-sow
```

The skill reads its source files from `~/Desktop/SOW-Skill/`:
- `Master Canned Responses Sheet.xlsx` (tab "v20 Revised Responses", plus "Risks Bank")
- `PRES BU - SOW Template (Sept 26).xlsx`
- `Sample SOW 1-4.xlsx` (optional reference)

These files are not stored in this repo.

## Use

In Claude Code: "Fill out this SOW: <Google Sheet link or .xlsx>", or `/odoo-sow <link>`.

Claude fills Column C (Odoo Solution) and Column D (Functionality) with verbatim canned
responses, writes `Not in scope.` for declined items, flags non-standard or development
rows green, and lists the flagged rows and risks in chat.

Writing directly to Google Sheets requires the Google Sheets connector. Without it,
download the sheet as .xlsx and Claude saves a filled copy to `~/Downloads`.
