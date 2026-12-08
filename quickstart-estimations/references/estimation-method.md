# How Julia's JUEA estimations are built

Learned from `~/Desktop/SOW-Skill/JUEA Estimations.xlsx` (20+ past clients) and
`~/Desktop/SOW-Skill/Sample Estimations.txt` (4 sent emails), 2026-11-25. **Julia owns
every per-app hour and does the math.** Never change hours she gives me. If her number differs a
lot from the benchmarks below, flag it to her, don't fix it.

## Sheet layout (one block per client)
- Header row: `A = "<Client> - <AE code>"`, `B = Phase`, `C = App`, `D = Main Company`, `E = PM`.
- One row per app/workflow: `D` = base hours, `E = D*1.3` (the 30% covers Project
  Kickoff + Project Management).
- `B` = phase number (1, 2, 3), blank when no phasing, or `IMP` / `DEV` when
  developments are present.
- Developments: `B = DEV`, hours entered directly in the PM column (no 1.3 multiplier).
- Notes to the right (columns F–M) hold the items she wants in the email:
  `Risks: …`, `Out of Scope: …`, SKU caveats, and running totals like
  `estimate 75 with NO SAFETY BUFFER`. **Only these indicated items become risks / out
  of scope bullets.**
- A block may be repeated under `REVISED AFTER CLIENT RESPONSES`; the latest block wins.
- Julia sometimes sends a **screenshot** of the block instead of the file. A blank PM cell
  (e.g. the last app row) usually means the formula wasn't copied down: compute base × 1.3,
  use it, and mention it in chat.
- Her notes are usually close to client-ready. Use her wording, fix typos, turn
  internal references (e.g. "rows 55, 61") into feature names plus the row numbers, and
  add a bold lead-in. One note = one bullet; a comma list of out-of-scope apps stays one bullet.

## Math
- Calculated total = Σ(base × 1.3) + Σ(dev hours).
- Multi-company: each extra company adds a % of the main company's hours per app,
  usually **0.25–0.4** (Doughboy 0.25, Kienna 0.3, OES 0.35 on some apps only, Kodiak
  0.4 for a sister company and 0.35 for smaller ones). Then × 1.3. Julia picks the %.
- Website/eComm is sometimes left without the 1.3 PM factor (web design is separate).
- Phases: sometimes rounded separately then summed (Global IC: 115.7 → 125 and
  19.5 → 25 = 150), sometimes only the grand total is rounded (Super Bird: 156 + 74.1 =
  230.1 → 225). Follow what her sheet shows; ask if unclear.
- **Rounded total is a multiple of 25 and is Julia's call.** Usually rounded up, but
  she sometimes rounds down (Bright Futures 81.9 → 75 "NO SAFETY BUFFER"; Vault and
  Grace phase 2 58.5 → 50). Propose the next multiple of 25 and let her confirm.
- Buffer = rounded − calculated. ≤ 0 or < 5 → "no buffer" sentence.

## When Julia asks me to propose hours (rule set 2026-12-07)
- Size every app from **Julia's Odoo solutions (Column C)**, not the client requirements
  (Column B). A big client wish list with a standard C answer is estimated as standard.
- Then compare B against C row by row. Any client requirement that C neither solves, marks
  "Not in scope", nor marks "scoped/estimated separately" is **flagged in chat** for her review
  (row + what is missing). Flags add no hours and never go in the email unless she says so.
- Phase apps per Column C. If B gives a phase that C does not mention, flag it.

## Per-app benchmarks (base hours, column D, before × 1.3)
| App | Typical | Range | Drivers seen in notes |
|---|---|---|---|
| Purchase | 12–14 | 6–17 | Higher with approvals, landed costs, certifications; 16 with dropship + backorders + PO export per vendor + a requested PO automation (Thread Climbing) |
| Inventory | 15 | 8–35 | 15 for 1 warehouse + new locations + large SKU import (Thread Climbing); 20–25 with large SKU counts (10k), multi-step, many locations; 35 = 4-company group |
| Sales | 15 | 5–22 | 17 with Studio SO-report changes + follow-up automations (SBSE); 20 with webform/eComm/Shopify; 22 with Amazon connector; connectors counted in Sales |
| Accounting | 25–28 | 15–35 | 28 for single-company wholesale migrating off QuickBooks with payment tracking (Thread Climbing); 25 for single-company books, even with unconfirmed multi-currency, milestone billing, bank rec and credit notes (SBSE); 15–20 phase 2 / light; 30–35 complex |
| CRM | 5–8 | 4–12 | 5 minimum for light CRM (often Phase 2); 7 with lost reasons + mail plugin + department teams (SBSE); 10–12 with website/web form |
| Barcode | 5 | 3–6 | 6 with RFID |
| Quality | 5–6 | 5–12 | 10–12 with heavy certification/quality requirements |
| Manufacturing | 30 | 5–40 | 5 = BoM/subcontracting only; 8 = Kit BOMs only, with a scope caveat line (Thread Climbing); 35–40 = MPS or full shop floor |
| Invoicing | 8 | 5–10 | Used instead of Accounting |
| Project | 5–6 | 4–10 | 10 when projects are the core of the business: several department workflows, milestones, budget vs actual, portal sharing (SBSE) |
| Timesheets | 2–3 | 2–4 | 4 with weekly approvals, reminders and a payroll export (SBSE) |
| Planning / Field Service | 5–6 | 5–9 | 9 for Field Service + Planning together with site visits, worksheets, check-in/out (SBSE) |
| Employees | 2 | 2 | Always 2 |
| Attendance | 3 | 2–3 | |
| Time Off | 3–4 | 2–4 | |
| Expenses | 5–8 | 4–8 | 8 at Super Bird; 6 with project tagging + re-invoicing (SBSE) |
| Payroll | 20–25 | 15–25 | 25 with hourly + salaried + overtime (Super Bird); "Payroll at 50 flat" for a 4-company group |
| Dashboards | 2–5 | 1–5 | 5 when dashboards are a big ask but the client builds them (BSA trains/supports only) (SBSE) |
| Helpdesk | 6–10 | 6–10 | 10 at Super Bird even with alias-only, no SLA |
| POS | 15 | 14–17 | |
| Marketing (email/social/SMS/automation) | 12–16 | 12–16 | |
| Email servers / domains | 4–5 | 2–8 | |
| Website / eComm setup | 15 | 10–16 | Web design estimated separately |
| Maintenance, Repairs, Fleet, Appraisals, PLM, Rental | 5 | 5–8 | Fleet 5 with company cars + odometer/services (SBSE) |
| Products, Events | 10 | — | single data points |

## Email patterns from the sent samples (beyond the template)
- Phased: under the bold breakdown line, add `Phase 1: XX Hours`, then *Project Kickoff*,
  *Project Management* and that phase's apps; then `Phase 2: XX Hours`, *Project Management*
  and its apps (Project Management opens every phase; Kickoff only Phase 1). Phase hours
  are shown (rounded to 25s, summing to the total); app hours never.
- Developments: breakdown line becomes
  `1 Company - No Phasing Indicated - 4 Developments - 500 Hours`, and each development is
  listed after the apps as `Development: <Name> (est. XX Hours)`. Development hours are the
  one exception to "no per-line hours".
- Scope caveat under an app line, indented: e.g.
  `**No full manufacturing, only in scope to support BOM/subcontracting workflows for inventory.`
  (only when Julia indicates it).
- When developments are in scope, the standard "Custom Dev" risk wording applies (only if
  Julia lists it).
- Julia sometimes adds a personal line after the greeting ("Thanks for clarifying those
  items!"). Add it only if she asks.

## Calibration log (my proposal vs Julia's final)

### Super Bird Creations – KADI (2026-11-25)
Pet-toy manufacturer, 1 company, US/Colorado, MPS, Amazon + Shift4Shop CSV, payroll Phase 2.

| App | Mine | Julia | Lesson |
|---|---|---|---|
| Purchase | 14 (P1) | 13 | Landed costs/long lead times don't push Purchase much above 12–13. |
| Inventory | 18 | 15 | 2 warehouses + bins + 3-step + carrier labels still = 15. Don't inflate Inventory for standard config; save 20+ for 10k SKUs / multi-company. |
| Barcode | 5 | 5 | ✓ |
| Quality | 5 | 5 | ✓ |
| CRM | 4 (P1) | 5 (**Phase 2**) | Minimum CRM is 5. A "low priority" CRM moves to Phase 2 even if the SOW marks Phase 1. |
| Sales | 16 | **22** "(Includes Amazon)" | Amazon connector adds ~6 hrs on top of a ~16 base Sales. Name it in the app label. |
| Accounting | 28 | **25** | Simple single-company, single-currency US books with no analytics/budgets = 25, not 28. |
| Manufacturing | 35 | 35 | ✓ MPS + shop floor + subcontracting = 35. |
| Employees | 2 | 2 | ✓ |
| Attendance | 3 | 3 | ✓ |
| Time Off | 3 | **4** | |
| Expenses | 5 | **8** | |
| Payroll (Colorado) | 18 | **25** | I underweighted payroll: hourly + salaried + overtime + extra W2 workers → 25. Put the state in the label. |
| Helpdesk | 6 | **10** | |
| **Totals** | 162 base / 210.6 PM | **177 / 230.1** | Phase 1 I was 5 high; Phase 2 I was 20 low. HR/Payroll/Helpdesk phases need more weight. |

- Rounded total: both 225, but Julia rounded the grand total **down** (230.1 → 225) and
  noted "suggest he adds buffer" → use the **no buffer** sentence.
- Not included by either of us: Email servers (blank reqs), Maintenance (blank reqs).
- Items she chose for the email (from 6 I suggested, she kept 2 and added 1):
  - Risk **Timeline**: Feb 1 2027 requested, standard implementations 3–6 months, and
    phase 1 alone has two big apps (Manufacturing/Accounting).
  - Risk **End of life of legacy software**: discuss at kickoff and align on phasing for
    priorities and deadlines.
  - Out of scope **Integration with Shift4Shop**: only order data import training and
    support in scope.
  - Not used: Avatax/tax, MPS, data migration volume, payroll licensing.

### Groupe SBSE – ANFRA (2026-11-25)
Montreal engineering consulting firm (project-based services, 5 departments, staff across
Canada). 1 company, no phasing, no development. Payroll stays in Nethris. Julia's final block
(sent as a screenshot):

| App | Base | × 1.3 | Note |
|---|---|---|---|
| Purchase | 14 | 18.2 | Amount-based approvals (Studio), RFQ comparison for 3 quotes, every PO tied to a project |
| CRM | 7 | 9.1 | Lost reasons, mail plugin, department-based teams |
| Sales | 17 | 22.1 | Studio SO report + follow-up automations; milestone billing |
| Dashboards | 5 | 6.5 | Heavy governance-dashboard asks; client builds, BSA trains/supports |
| Accounting | 25 | 32.5 | CA, COA import, multi-currency (unconfirmed), bank rec, credit notes, auto follow-ups |
| Project | 10 | 13 | Core of the business: department workflows, milestones, budget vs actual, sharing |
| Timesheets | 4 | 5.2 | Weekly approvals, reminders, export for external payroll |
| Employees | 2 | 2.6 | |
| Field Service/Planning | 9 | 11.7 | Site visits across Canada, worksheets, check-in/out |
| Attendance | 3 | 3.9 | |
| Expenses | 6 | 7.8 | Project tagging, re-invoicing |
| Fleet | 5 | 6.5 | PM cell blank in the screenshot; computed |
| **Total** | **107** | **139.1** | → **150**, buffer 10.9 → "healthy buffer" sentence |

- An earlier email draft (before her final block) said 125 hours with 11 apps and no Fleet.
  The final added Fleet and raised Project, Timesheets and Field Service above my benchmarks.
- **Profile lesson: project-based services firms.** No Inventory/Manufacturing, so weight goes
  to Project (10), Timesheets (4) and Field Service/Planning (9). The upper end of each
  range is normal when projects are how the business makes money.
- Studio customizations are absorbed in the app hours (Sales 17, Purchase 14), not
  listed as developments. Her risk note says the estimate "accounts for some buffer time" for them.
- Items she chose for the email (from her JUEA notes):
  - Risks: **Unclarified requirements** (scope = only column C; anything new is scope
    creep, judged against MVP/phasing), **Studio customizations** (limited Studio scope,
    no dev time), **Dashboards** (client builds; BSA trains/supports).
  - Out of scope: **Inventory, Time Off, email servers, and Odoo Payroll**; **Live GPS
    tracking of employees or vehicles**.
  - Not used: the Nethris payroll risk from the SOW header. Odoo Payroll went to out of scope instead.

### Thread Climbing – SAGUI (2026-11-30)
Wholesale distributor of climbing holds/volumes (5 brands), 1 company, 2 users, Boulder CO.
Stock + made-to-order dropship + backorders, Excel order-form import, migrating off QuickBooks.
No phasing, no development. Julia's block (screenshot), every PM cell = base × 1.3:

| App | Base | × 1.3 | Note |
|---|---|---|---|
| Purchase | 16 | 20.8 | Dropship + backorders + PO-line export per brand; requested PO automation into a vendor's Odoo (not in scope) |
| Inventory | 15 | 19.5 | 1 warehouse, adding locations, large SKU import |
| Barcode | 5 | 6.5 | |
| CRM | 6 | 7.8 | Gyms vs home-wall customers |
| Sales | 17 | 22.1 | Excel order-form import to create SOs, partial shipments, tracking emails |
| Accounting | 28 | 36.4 | QuickBooks migration, payment tracking |
| Manufacturing | 8 | 10.4 | `**only in scope to support Kit BOMs` → caveat line under the app in the email |
| **Total** | **95** | **123.5** | → **125**, buffer 1.5 → "no buffer" sentence |

- **Profile lesson: wholesale distribution.** Purchase (16) and Sales (17) sit at the top of
  their ranges because of the dropship/backorder/order-import flows; Accounting 28 with a
  QuickBooks migration. Kit BOMs get a small Manufacturing line (8), not 5.
- Items she chose for the email (JUEA notes):
  - Risk: **Automated sending of POs outside the database**: full automation needs a
    development; BSA trains on OOTB import/export/send; true automation explored and estimated
    separately if required. (Matches the SOW row 24 note.)
  - Out of scope: **Customization via code/development**.
  - Not used: the SOW header risks (large SKU import, QuickBooks migration).

### Tanvi Foods USA (2026-12-04)
Frozen-snack wholesale importer (goods from a related company in India, 40–45 days in transit,
ownership passes at the vendor bill), 1 company, 12 employees, 6 warehouses plus third-party cold
storage, own truck deliveries, payroll in 6 states. No phasing was requested; Julia **proposed
phasing** herself. Julia's block (screenshot), every PM cell = base × 1.3:

| App | Phase | Mine | Julia | Lesson |
|---|---|---|---|---|
| Purchase | 1 | 16 | 17 | Ownership at the bill + vendor approval + INR + landed costs → 17 |
| Inventory | 1 | 20 | 20 | ✓ In-transit + 6 warehouses + cold storage justifies 20 |
| Barcode | 1 | 5 | 5 | ✓ |
| Quality | 1 | 5 | 5 | ✓ |
| CRM | 1 | 7 | **10** | 4 teams + location assignment + plugin + team reporting → 10, even without a web form |
| Sales | 1 | 18 | 18 | ✓ Truck sales/field invoicing absorbed in 18 |
| Accounting | 1 | 32 | **35** | Avalara + INR + analytics + budgets + assets + loans = top of the range (35) |
| Dashboards | 1 | 3 | 2 | Training only → 2 |
| Employees | 2 | 2 | **5** | Not "always 2": 5 here with Appraisals + Recruitment alongside (flagged to Julia) |
| Attendance | 2 | 3 | 3 | ✓ |
| Time Off | 2 | 4 | 4 | ✓ |
| Expenses | 2 | 6 | 5 | |
| Appraisals | 2 | 5 | 5 | ✓ |
| Recruitment | 2 | 5 | 5 | ✓ |
| Payroll (6 states) | 2 | 25 | **30** | Multi-state payroll goes above the 25 ceiling: 30 for 6 states |
| Marketing (Email, SMS, Social, Automation) | 2 | 14 | 15 | |
| **Totals** | | **170 / 221** | **184 / 239.2** | → **250** (P1 145.6, P2 93.6), buffer 10.8 → "healthy buffer" sentence |

- Grand total rounded only (239.2 → 250); phases not rounded separately in her sheet.
- **Phasing lesson:** with a large scope and a 6–8 month timeline, Julia proposes phasing:
  Phase 1 = operations + Accounting + CRM + Dashboards, Phase 2 = HR suite + Payroll + Marketing.
  This matches the split I suggested in chat.
- I was 14 base hours low overall, mostly CRM (+3), Accounting (+3), Employees (+3), Payroll (+5).
  Lean to the top of the ranges when the apps' complexity drivers stack up.
- Item she chose for the email (JUEA notes): Risk **Large scope project / phasing**: no phasing
  requested, but suggest the phasing outlined in the estimation; client/BSA sync at kickoff to
  confirm.
- **Final email Julia sent (2026-12-04):** phase hours shown as `Phase 1: 150 Hours` /
  `Phase 2: 100 Hours` (grand total 250 split into multiples of 25, even though the sheet only
  rounded the grand total). Project Management repeated at the top of Phase 2. She added a
  personal line ("Thanks for clarifying and confirming that info!") and wrote the risk in first
  person ("I suggest the phasing…"). Phase 2 Payroll label carries the states.


### Galaxy Therapeutics – HHEA (2026-12-07)
Medical device manufacturer (brain aneurysm implants), 1 company, Milpitas CA, FDA 21 CFR Part 11 /
ISO 13485, QuickBooks Online migration, international distributors. Delivery-block dev scoped
separately (not in total). Julia sent a screenshot; every PM cell = base × 1.3. My first proposal
sized from Column B (client asks); she then set the rule to size from Column C. Compared against
my Column C proposal:

| App | Phase | Mine (C-based) | Julia | Lesson |
|---|---|---|---|---|
| Purchase | 1 | 14 | 15 | |
| Inventory | 1 | 18 | **20** | Lots + serials + expiry/FEFO + quarantine + approvals + intl carriers → 20 |
| Quality | 1 | 8 | **10** | Regulated (FDA/ISO) quality → 10 even with standard C answers |
| Manufacturing | 1 | 30 | **25** | Shop floor + sub-BoMs + subcontracting, low volume, ~25 components → 25 |
| PLM | 1 | 5 | 5 | ✓ |
| Sales | 1 | 16 | 18 | Pricelists + down payments + Studio approvals → 18 |
| Accounting | 1 | 28 | **33** | QBO migration + analytics + budgets + assets + lease + WIP, audit-ready → 33 |
| Repairs | 1 | 5 | 5 | ✓ |
| Employees | 1 | 2 | 2 | ✓ |
| Email Servers | 1 | 5 | **12** | Per-user addresses (~8 users) + aliases → 12, far above the 2–8 benchmark |
| Dashboards | 1 | 2 | 3 | |
| Barcode | 2 | 5 | 5 | ✓ |
| CRM | 2 | 6 | **8** | Light CRM + plugin + Outlook calendar → 8 |
| Expenses | 2 | 5 (P1) | 5 (**P2**) | "Possibly" expenses go to Phase 2 |
| **Totals** | | **149 / 193.7** | **166 / 215.8** | P1 148/192.4 → 200, P2 18/23.4 → 25; total 225, buffer 9.2 → "small buffer" |

- Phases rounded separately in her sheet (200 + 25 = 225).
- I was 17 base hours low; biggest gaps Email Servers (+7), Accounting (+5), Manufacturing (−5).

### reUse Innovations – ARELL (2026-12-08)
Wastewater treatment design-build firm (permitting, engineering, construction, operations), 1 company,
20 salaried employees. Milestone + progress billing with 5% retainage (NetSuite failed at this), project
budgets, commissions on amount paid, Sign, Quote Calculator. No Odoo Payroll (IN/PA). Julia's block
(screenshot), every PM cell = base × 1.3:

| App | Phase | Mine | Julia | Lesson |
|---|---|---|---|---|
| Purchase | 1 | 12 | **7** | Purchase is mostly "Not in scope" rows; project/subcontract POs and vendor bills only → 7 |
| CRM | 1 | 8 | 8 | ✓ Alias + Studio fields + plugin |
| Sales | 1 | 18 | 18 | ✓ Templates, calculator, Quote Builder, commissions, Sign, Stripe |
| Project | 1 | 10 | 10 | ✓ Project-based business |
| Timesheets | 1 | 3 | 3 | ✓ |
| Employees | 2 | 2 | 2 (**P1**) | She moved Employees to Phase 1 (SOW said Phase 2) |
| Accounting | 2 | 28 | 26 | Budgets + retainage workaround + bank sync, no assets/loans → 26 |
| Attendance | 2 | 2 | 3 | Export-only attendance still 3 |
| Time Off | 2 | 3 | 4 | Time Off at 4 again (see Super Bird) |
| Expenses | 2 | 6 | 5 | Company-card journals don't push past 5 |
| **Totals** | | **92 / 119.6** | **86 / 111.8** | P1 48/62.4 → 75, P2 38/49.4 → 50 (phases rounded separately); 125, buffer 13.2 → "healthy buffer" |

- She kept Accounting in Phase 2 despite my phasing flag.
- **Profile lesson:** when most Purchase rows are "Not in scope", size Purchase at the bottom of the range (7).
- Items she chose for the email (JUEA notes): Risk **Progress billing and retainage "from day one"**
  (set expectations; needs configuration, testing, validation, training; OOTB solutions per SOW).
  Out of scope: **Payroll**, **Field Service**, **Automatic invoice generation and lien waiver tracking**,
  **Customization via code**.

### United Automation – MLIP (2026-12-08)
Industrial engineering/installation firm, New Hampshire, 1 company, 18 users, no inventory. Time-and-material,
fixed-price milestone and mixed projects billed against customer POs; parts resold at a markup. No phasing.
Julia's block (screenshot), every PM cell = base × 1.3:

| App | Mine | Julia | Lesson |
|---|---|---|---|
| Purchase | 8 | **9** | Mostly "Not in scope" rows, but project POs + Studio PO-number field → 9 |
| Sales | 16 | 16 | ✓ |
| Accounting | 26 | 26 | ✓ Analytics by customer PO + bank sync + NACHA/Wise |
| Project | 10 | 10 | ✓ |
| Timesheets | 4 | 4 | ✓ |
| Employees | 2 | 2 | ✓ |
| Time Off | 4 | 4 | ✓ |
| Expenses | 6 | 6 | ✓ |
| **Totals** | **76 / 98.8** | **77 / 100.1** | → **100** (rounded down 0.1) → "no buffer" sentence |

- Out of scope (JUEA notes): timesheet report grouped by employee (dev), Avalara, available-funds
  calculated fields (dev). Both devs also go in Risks ("not included in this estimation / estimated separately").
