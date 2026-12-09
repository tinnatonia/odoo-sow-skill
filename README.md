# odoo-sow

Two Claude Code skills for Odoo presales:
- `odoo-sow` (repo root) fills out Odoo Enterprise v20 Scope of Work (SOW) spreadsheets
  using the Master Canned Responses file.
- `quickstart-estimations` (folder `quickstart-estimations/`) turns the JUEA estimation
  numbers into the client-facing estimation email for the AE.
- `dev-spec` (folder `dev-spec/`) turns a Sales Business Case (WHAT / WHY / WHEN / WHERE /
  API Docs) into the BA Functional specification (HOW, AS IS, TO BE) of a dev request.

Workflow: Claude fills the SOW → you review and modify it → you do the estimation math
in the JUEA sheet → Claude writes the estimation email.

## Install

```
git clone https://github.com/tinnatonia/odoo-sow-skill ~/.claude/skills/odoo-sow
ln -s ~/.claude/skills/odoo-sow/quickstart-estimations ~/.claude/skills/quickstart-estimations
ln -s ~/.claude/skills/odoo-sow/dev-spec ~/.claude/skills/dev-spec
```

The skill reads its source files from `~/Desktop/SOW-Skill/`:
- `Master Canned Responses Sheet.xlsx` (tab "v20 Revised Responses", plus "Risks Bank")
- `PRES BU - SOW Template (Sept 26).xlsx`
- `Sample SOW 1-4.xlsx` (optional reference)
- `JUEA Estimations.xlsx`, `Sample Estimations.txt/.pdf`, `Estimation Formatting Guidelines.pdf` (estimations)

These files are not stored in this repo.

## Use

In Claude Code: "Fill out this SOW: <Google Sheet link or .xlsx>", or `/odoo-sow <link>`.

Claude fills Column C (Odoo Solution) and Column D (Functionality) with verbatim canned
responses, writes `Not in scope.` for declined items, flags non-standard or development
rows green, and lists the flagged rows and risks in chat.

Writing directly to Google Sheets requires the Google Sheets connector. Without it,
download the sheet as .xlsx and Claude saves a filled copy to `~/Downloads`.
