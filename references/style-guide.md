# SOW style guide (learned from the user's Sample SOWs 1-4)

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
