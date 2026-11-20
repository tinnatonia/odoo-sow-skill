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
