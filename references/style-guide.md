# SOW style guide (learned from the user's Sample SOWs 1-4)

> **OVERRIDING RULE (user, 2026-12-03): Column C contains ONLY master canned text, verbatim**
> (fill explicit placeholders such as COUNTRY / ___ only). Do not append your own sentences,
> notes, cross-references ("see row X"), Studio notes, "Note:" expectation lines, or
> "may require customization" lines. If the requirement in Column B has items the canned text
> does not cover, write the canned text, **fill C green** (D blank), and list the uncovered
> items in the chat report. Where the sections below say to write a short standard sentence,
> append a Note, or use D = `Customization` instead of green, this rule wins.

## What the samples show
- About 85% of filled Column C cells are canned responses copied **verbatim** from
  the master (Standard 'Yes' or Unknown/No/Standard). The rest are short client-specific
  values (localization country, warehouse count). From now on, the user wants anything
  beyond canned text flagged instead of written.
- Paragraph breaks inside a cell are kept exactly as in the master (blank line between
  paragraphs, single line breaks inside lists).

## Exact strings
- Declined / not relevant: `Not in scope.` (capital N, lowercase "in scope", trailing
  period). This is the dominant form in the samples.
- Column D for every answered row: `Standard`. Column D stays **blank** for
  `Not in scope.` rows and for green-flagged rows.
- Column E (Phase): never touch.
- Placeholders: `Install COUNTRY Localization.` → `Install US Localization.` (or the
  client's country; use `CA` for Canada as in the samples). `Install ___ Marketing app`
  → the app name. `________ will be out of scope...` → the out-of-scope item.

## When a "No" still gets a standard answer (Unknown / No / Standard column)
Write `Not in scope.` for a "No" **unless** the item is a baseline that still applies,
or a dependency of something else in scope. Examples from the samples:
- "Special reporting requirements?" → No → `Standard <app> reporting will be used
  without customization. BSA to train client on grouping & filtering the reports.`
- "Is the default Sale order / invoice printed report usable?" → Yes → the standard
  report response.
- "Do they use vendor pricelists?" → No, but reordering rules / MTO / dropship are in
  scope → the master's No/Standard response ("They will need to use vendor
  pricelists for ...").
- "Summary of workflow" rows → the master's standard training response.
- 1 warehouse with no locations → `Configure 1 warehouse⏎⏎No locations indicated.
  Warehouse locations not included in scope`.
- 1-step receipts/deliveries → `Enable 1-step receipt on warehouse` /
  `Enable 1-step delivery on warehouse`; 2- or 3-step → same wording with the number.
- Existing COA → Yes text (import); no COA → No/Standard text (standard COA).
- Single currency → `System currency to be used for all purchases & sales.`

## Combining responses
- When both a Yes and an Alternate response apply (e.g. small SKU count → manual
  product creation), write the main response, a blank line, then the alternate text.
- Do not stitch together sentences from different questions.

## What gets flagged green (Column C) and reported in chat
- A requirement with no matching canned response (including small standard features
  the master does not mention).
- A development or customization: custom reports/labels/printouts beyond branding,
  Studio-heavy changes, integrations without an approved connector, blocking negative
  POS stock, custom approval logic, advertisements from Social Marketing, unsupported
  payroll states/forms, and so on.
- A canned response that only partly solves the stated requirement.

## Learned from final SOWs (user's own corrections)
Source: Super Bird Creations SOW, my filled draft vs. the user's final (2026-11-25).
The user kept ~95% of the draft unchanged. Corrections:

- **"Unspecified" / not discussed → `Not in scope.`** Do not infer a Yes from other rows
  (3-way matching was marked "unspecified"; I answered Yes, the user changed it to
  `Not in scope.`).
- **"Are there any other requirements…?" → "No" → `Not in scope.`**, not the master's
  `Nothing to Implement`. D blank.
- **Standard features with no canned text are answered, not flagged.** Write one short
  BSA-style sentence and set D = `Standard`. Examples the user wrote:
  - Year-end cycle counts → `BSA to train on setting cycle count frequency per storage
    location, cycle counts, and applying inventory adjustments.`
  - Requirement already answered in another row → `Landed costs are covered natively,
    solutions at row 41.`
  Green is only for development/customization or truly unsupported needs.
- **Partial canned answer for a standard need → append a short standard sentence and
  mark `Standard`**, don't flag. E.g. Amazon connector text, a blank line, then for
  CSV-imported web orders (Shift4Shop): `BSA to provide import template and training for
  client to import orders from Shift4Shop via a CSV or Excel file. No integration in
  scope. Note these orders will need to be confirmed, deliveries validated, invoices
  created, and payment created for full processing of these orders. Each of these
  workflows can be performed in a batch, BSA to train.`
- **Small clarifications on canned text are fine:** `System currency to be used for all
  purchases & sales (USD)`; `Not in scope, landed costs only in inventory.` when a
  "No" needs a reason that points elsewhere.
- **Set expectations where Odoo doesn't do what the client imagines.** On material-usage
  forecasting the user appended to the standard reporting text: `Note: Odoo does not
  forecast for material usage, all Odoo forecasting is based on real demand from
  Manufacturing. BSA to train on the inventory reports and forecasting methods…`
  Don't claim the replenishment "i" icon covers usage-based forecasting.
- **Column D:** blank when the answer configures nothing (e.g. the "only inventory
  administrators can post adjustments" access-rights text), and on rows the user moved
  to a later phase (Helpdesk → Phase 2). Trailing spaces in the user's "Standard " are
  incidental; keep writing `Standard`.
- **Accepted as drafted (keep doing):** `Configure 2 warehouses`; `Enable 3-step
  delivery on warehouse`; Yes + blank line + Alternate/No combos (reordering suggestions,
  v20 packaging barcodes, MPS); dropping the "Note for Presales BSAs" paragraph on the
  payroll tax-forms row; `[STATE]` → state name; answering Phase-2/optional items
  (assets, expenses, payroll) with the Yes text; `Not in scope.` for explicit No/optional-
  out items.

### Groupe SBSE (ANFRA) final, 2026-11-25
Engineering consulting firm (project-based services, Canada). The user removed **all 13**
of my green flags and kept no green at all. Main corrections:

- **Studio-level customization → Column D = `Customization`, no green.** Write the canned
  text (or a short note), say that Studio only is in scope, and leave the details for kickoff.
  Examples the user wrote:
  - Approval rules by amount with "whoever gets to it first" approvers → canned Yes text,
    a blank line, then `BSA Note: Clarify precise requirements at kickoff` (D = `Customization`).
  - Follow-up reminders (quote not answered, waiting on client info) → `BSA to show client
    existing email templates, and automatic follow-ups in Accounting app. Odoo can automate
    SMS/Email outreach on past due invoices at fixed dates.⏎⏎Studio automations in scope to
    support prompting a follow up. BSA and client to discuss precise approach to solution
    (…). Studio customization only is in scope.`
  - SO report "add some of their own things" → `BSA to train on studio modifications of the
    sales order report, some modifications can be made. This estimation assumes a small
    number of feasible Studio changes.⏎⏎If there is a large number of changes made, or if
    changes required are not feasible with Studio, a development may be needed. This
    estimation does not include extensive customization or customization via development.`
  Green is now only for real code development, which this SOW had none of.
- **Reporting/dashboard wishes (governance dashboards, KPIs, drill-downs) are Standard.**
  Canned standard-reporting text + a blank line + the Dashboards canned text (row "custom
  reporting needs not replicable from an existing model": `Data from all models can be
  exported, or opened in Odoo Spreadsheets/Dashboards…Client is responsibile to build any
  required dashboards…`). In the Sales app, a short `Dashboards app to be used for further
  reporting needs.` Add specific training lines for named needs: `Include training on
  creating/reporting on Lost Reasons for CRM opportunities.`; drill-down bill → receipt →
  PO → `Include training on traceability and connectivity of all related documents through
  sales, procurement, invoicing, receiving, delivery`.
- **"Does the client want training on the Dashboards app?" → Yes text** (`BSA to show client
  how to navigate through Dashboards app and change the date periods…`), not the "create
  custom dashboards per user" text. The client builds dashboards; the BSA trains and supports.
- **Partial standard fits get a `Note:` that sets expectations**, then D = `Standard`:
  - 3 quotes over $2,000 → RFQ comparison text + `Note: Odoo will not require 3 quotes, but
    will support RFQ comparison, users must follow company guidelines to get 3 quotes for
    relevant orders.`
  - Expenses under $500 without approval / flag personal car use → `Note: OOTB, all expenses
    regardless of amount need to be approved by the assigned manager per Odoo configurations.
    Odoo is not able to automatically flag when an employee specified they used a personal
    vehicle. Customization of these features is not included in scope.`
  - Live GPS / late check-ins → `Live view of GPS employee/vehicle locations is not in scope.
    Odoo will not report on "late" checkins, however managers will be able to see when
    employees clocked in/out…`
- **"Other requirements" rows are answered with standard training lines, not flagged:**
  - Every PO tied to a project / overhead codes / subcontracting → analytic accounting and
    project reporting training + subcontracted services that auto-create a PO, tracked to
    the project/analytic account.
  - Bank rec / which projects got paid → `BSA to train on Bank Sync, Automated Bank
    Reconciliation and reconciliation models, as well as reconciliation of multiple
    projects/payments against a single deposit.` External payroll → add training on
    manual entries for payroll impacts after payroll runs in the external system.
- **Multi-part requirements get one short line per part appended** after the canned text
  (invoices: `Milestone billing in scope, see projects section for more information.` /
  `Automatic follow up on unpaid invoices.` / credit notes + reconciliation training).
  Project workflow with milestones → append the OOTB milestone sentence (no customizations).
  User restrictions by role → append training on personalized filters ("My tasks") and
  project sharing/task assignment, D = `Standard`.
  Expenses re-invoiced to the client → `Include training of re-invoicing expenses to a
  customer, covered natively.`
- **Timesheets for payroll/costing, not billing:** keep the canned text, add
  `(if relevant)` after "based on timesheets". Approver reminders: append email-blast
  training for timesheet due dates. D = `Standard`.
- **Currency "brought up multicurrency, not confirmed" → Yes (foreign currency) text**, not
  the single-currency text. A mention of a need without confirmation still counts as in scope.
- **Blank Column B inside a section that's in scope:** the user did not leave these blank.
  - Baseline for an app in scope → the Yes text: Employees master data import; standard
    invoice report (header/footer); Fleet odometer/services; equipment not tracked as a
    vehicle → `Maintenance app should be installed`.
  - Optional features nobody asked for (dropship, vendor pricelists, lead times, Time Off,
    Recruitment, consolidation, out-of-scope list) → `Not in scope.`
  The "blank → leave blank" rule still applies only to whole sections/apps nobody filled in.
- **Simple UoM "yes"** → the No/Standard variant (UoM imported with product master data).
- **Pre-filled placeholders** (a lone `.` or `-` in Column C) count as empty; overwrite them.
  `write_sow_xlsx.py` now does this.
- Column D on the mail-plugin and sales-teams rows was left blank by the user. This looks
  incidental, so keep writing `Standard`.

### Thread Climbing final, 2026-11-30
Wholesale distributor (climbing holds, 1 company, 2 users, dropship + stock + backorders).
The user kept almost everything. Corrections:

- **Alternate responses are opt-in. Only add one when the client's requirement directly asks
  for it.** Margins row ("Do they want to use margin calculations?" → Yes): write only the
  Yes text (`Margins are now toggled ON by default…If Invoice Margin Analysis is a
  requirement, enable this in settings.`). Do **not** append the Alternate (`Enable Margins…
  Note that when using Dropshipping the margin will reflect the average / FIFO / standard
  cost…`), even when dropshipping is in scope elsewhere. Use it only if the client asks
  about dropship margins specifically.
- **A plain "No" gets `Not in scope.`, not a "No"-flavoured Alternate.** Inventory approvals →
  No → `Not in scope.` (not `Only inventory administrators can post inventory adjustments
  with standard access rights.`).
- **Automation with no connector → no green.** Write the standard manual workaround, a blank
  line, then a scope note, and set D = `Standard`. The user's wording (automate sending
  vendor orders into the vendor's own Odoo + export PO lines per brand):
  `BSA to train client on filtering purchase order lines by vendor and exporting them to
  Excel for upload to manufacturer portals.⏎⏎Automation of sending these orders may require
  additional customization and custom code. This is not currently included in scope, BSA
  and client to discuss OOTB options vs potential for customization.`
  The development still goes in the chat report as a flag/risk, just not green in the SOW.
- **Column D blank on "No" rows answered with a default statement** (custom email templates →
  No → `Default email templates to be used. No customization is in scope.`, D blank). Same as
  the earlier rule: D blank when nothing is configured.
