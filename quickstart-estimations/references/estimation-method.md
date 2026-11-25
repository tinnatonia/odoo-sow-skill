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

## Per-app benchmarks (base hours, column D, before × 1.3)
| App | Typical | Range | Drivers seen in notes |
|---|---|---|---|
| Purchase | 12–14 | 6–17 | Higher with approvals, landed costs, certifications |
| Inventory | 15 | 8–35 | 20–25 with large SKU counts (10k), multi-step, many locations; 35 = 4-company group |
| Sales | 15 | 5–22 | 20 with webform/eComm/Shopify; 22 with Amazon connector; connectors counted in Sales |
| Accounting | 25–28 | 15–35 | 25 for simple single-company/single-currency books; 15–20 phase 2 / light; 30–35 complex |
| CRM | 5–8 | 4–12 | 5 minimum for light CRM (often Phase 2); 10–12 with website/web form |
| Barcode | 5 | 3–6 | 6 with RFID |
| Quality | 5–6 | 5–12 | 10–12 with heavy certification/quality requirements |
| Manufacturing | 30 | 5–40 | 5 = BoM/subcontracting only; 35–40 = MPS or full shop floor |
| Invoicing | 8 | 5–10 | Used instead of Accounting |
| Project | 5–6 | 4–10 | |
| Timesheets | 2–3 | 2–3 | |
| Planning / Field Service | 5–6 | 5–6 | |
| Employees | 2 | 2 | Always 2 |
| Attendance | 3 | 2–3 | |
| Time Off | 3–4 | 2–4 | |
| Expenses | 5–8 | 4–8 | 8 at Super Bird |
| Payroll | 20–25 | 15–25 | 25 with hourly + salaried + overtime (Super Bird); "Payroll at 50 flat" for a 4-company group |
| Dashboards | 2–5 | 1–5 | |
| Helpdesk | 6–10 | 6–10 | 10 at Super Bird even with alias-only, no SLA |
| POS | 15 | 14–17 | |
| Marketing (email/social/SMS/automation) | 12–16 | 12–16 | |
| Email servers / domains | 4–5 | 2–8 | |
| Website / eComm setup | 15 | 10–16 | Web design estimated separately |
| Maintenance, Repairs, Fleet, Appraisals, PLM, Rental | 5 | 5–8 | |
| Products, Events | 10 | — | single data points |

## Email patterns from the sent samples (beyond the template)
- Phased: under the bold breakdown line, add `Phase 1: XX Hours` and list that phase's
  apps, then `Phase 2: XX Hours` and its apps. Phase hours are shown; app hours never.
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
