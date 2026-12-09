---
name: dev-spec
description: Turn an Odoo customer Business Case (WHAT / WHY / WHEN / WHERE / API Docs / Additional remarks, filled by Sales) into the Functional specification section of a development request (HOW, AS IS, TO BE), written from a BSA / implementation consultant's view for Odoo Enterprise v20. Use whenever the user pastes a Business Case block, or asks to write, draft or spec out a dev spec, functional spec, development request, customization request or integration spec, even if they don't say "skill".
---

# Odoo Dev Spec (Functional Specification)

The user is an Odoo BSA / system consultant. Sales fills the **Business Case**; you write
the **Functional specification** that goes under it in the development request. All work
is for **Odoo Enterprise v20**.

## Input (from the user)

```
Business Case (Validated with the customer) (Responsible: Sale)
WHAT: the customer's need
WHY: why the feature / customization / development is needed
WHEN: when it should happen (trigger, frequency of a sync, etc.)
WHERE: where in Odoo (sale order, contact record, ...)
API Docs: third-party API docs, if it is an integration
Additional remarks
```

Any field may be blank or vague. Do not fill gaps with assumptions; list them as open
questions (see "For your review").

## Output (exact format, ready to paste)

```
Functional specification (Responsible: Business Analyst)

HOW: Explanation of the way Odoo can handle the business need
<text>

In the standard solution, where would we change something (AS IS)
<text>

What's the expected flow (TO BE)?
<text>
```

Then, **after** the spec and clearly separated under a `For your review (not part of the
spec)` heading, the flags and open questions. Never mix flags into the spec itself.

Deliver in chat. If the user asks for a file, save it to `~/Downloads/` as
`Dev Spec - <short title>.md` (or .docx if asked) and give the full absolute path.

## Rules (from the user; follow strictly)

1. **Build off standard Odoo.** Start from what Odoo v20 already does and describe the
   smallest change to it: a new field on an existing form, an extra condition on an
   existing button, a new state in an existing flow, a scheduled action feeding existing
   records. Never redesign a flow Odoo already handles.
2. **Be specific about where.** Every change names the app, the business object with its
   technical model in parentheses, the view type, and the menu path when useful. E.g.
   "Sales > Orders > Quotations: Sales Order (`sale.order`) form view, Other Info tab".
   View types: form, list, kanban, calendar, pivot/graph, search (filters / group by),
   wizard (pop-up), PDF report, email template, customer portal, website page, POS screen.
3. **Functional language.** Write as an implementation consultant: what the user sees,
   clicks and gets; what triggers what; which record gets which value. No code, method
   names, ORM, Python, XML, inheritance or endpoint jargon. Technical model names and
   field labels are fine (developers need them); field technical names only when you
   are sure of them.
4. **Core request only.** Spec exactly what the Business Case asks for. Do not add
   supporting developments, settings screens, logs, dashboards, reports, access rights,
   notifications, or error handling that were not requested.
5. **Flag, don't add.** If something extra would add value (or the request has a gap
   that will hurt), put it in "For your review", never in the spec.

## Steps

1. **Read the Business Case.** Restate the need to yourself in one sentence. Identify:
   the actor(s), the business object(s), the trigger (WHEN), the location (WHERE), and
   whether it is a UI change, a flow/logic change, a document/report change, or an
   integration.
2. **Find the standard baseline (AS IS).** Determine which v20 app, model, view and
   setting already handle this need, fully or partly, and what the standard flow looks
   like today. If unsure that a field, setting or behavior exists in v20, check the docs
   (https://www.odoo.com/documentation/20.0/ , via WebFetch or the web-fetch agent)
   instead of guessing. If standard (incl. a setting or Studio) already covers the whole
   need, say so in "For your review" before writing a spec.
3. **Write HOW.** 2-5 sentences: which standard feature it rides on and what is
   added/changed, in business terms.
4. **Write AS IS.** For each object touched: app > menu path > model > view, what the
   user sees and does today, and the exact spot that changes (tab, field, button, state,
   report section). Use bullets per object.
5. **Write TO BE.** Numbered steps of the new flow from the user's point of view, in
   order: trigger, what the user does, what Odoo does, which record/field gets which
   value, what the user sees as a result. Include for each new field: label, type in
   plain words (checkbox, date, dropdown with values X/Y, link to a Contact, etc.),
   view and placement, and whether it is required/read-only. Unchanged standard steps
   are mentioned briefly so the developer sees where the change slots in.
   For **integrations** (API docs given), cover only what the request implies:
   direction (into Odoo / out of Odoo / both), trigger or frequency (per WHEN; recurring
   = scheduled action), which Odoo records are created or updated, the matching key
   (how a record in the other system is found in Odoo), and the field mapping as a
   simple table (External field -> Odoo object / field). Reference the API docs
   section/endpoint by name only where it identifies the data source.
6. **Write "For your review".** Short bullets, each tagged:
   - `[Open question]` info missing from the Business Case that the spec depends on
     (e.g. WHEN blank for a sync; which users can override; behavior for existing records).
   - `[Value-add]` something not requested that you think is worth adding; say why in
     one line and what it would add to scope.
   - `[Standard / Studio]` parts that might be solvable without development
     (a setting, an existing module, Studio field or automation rule).
   - `[Risk]` assumptions you made, API limits, upgrade or data-volume concerns.
   Keep it to what actually matters; none is fine if there is nothing.

## Style

- Plain, short sentences. American English. No marketing tone.
- Use Odoo's v20 labels exactly as they appear in the UI (menu names, button names,
  states such as Quotation, Quotation Sent, Sales Order).
- Field labels in quotes ("Customer Reference"); models in backticks (`res.partner`).
- See `references/example.md` for worked examples. Example 2 is the user's own final
  version: match its length and tone first.

## Learned from the user's final specs

Read before writing. Newest lessons win over older text above.

**Timesheets PDF grouped by employee (2026-12-09).** The user rewrote my draft much shorter:
- **Length:** the spec is a short, readable note, not a full requirements document. Each
  section is a few lines. Leave out details the developer can see in the standard report
  or flow (column lists, totals that do not change, sort order of groups, Send vs Print
  variants) unless the Business Case asks about them.
- **HOW:** one line on the standard feature it builds on, then one or two lines on the
  client's business reason and what standard does today ("Because many employees work
  on a single project at a time... Currently, they are only ordered by date").
- **AS IS:** name the object as the user sees it (e.g. "Timesheets PDF Report:"), then
  state the change in one or two lines. Use emphasis for the key point ("BY EMPLOYEE").
  When a picture explains it better, add a line like "Like this view:" so the user can
  paste a screenshot or mockup under it. Write `[insert screenshot/mockup]` there.
- **TO BE:** start with "Flow remains the same:" when standard is unchanged. Then list the
  end-to-end business flow as short bullets, starting upstream (e.g. billable project
  tied to the Sales Order > employees log time on tasks > user creates the invoice and
  picks the timesheet date range > user prints the report). Put the change as the last bullet.
- **Naming:** UI names (app, record, report, view) are enough when the object is
  obvious. Technical model names and menu paths only when the object could be ambiguous.
- **For your review:** keep it, but only items that matter. Do not flag choices the
  user is likely to answer themselves (sort order details, columns).
