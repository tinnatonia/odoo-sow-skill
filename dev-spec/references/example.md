# Worked examples

# Example 1 (written by Claude, depth reference for complex flows)

## Input

WHAT: The customer wants certain purchases (hazardous materials) to be approved by the
purchasing manager before the PO is sent to the vendor, regardless of amount.

WHY: Safety compliance requires a manager sign-off on every hazardous material purchase.
Today they only use amount-based approval.

WHEN: When the buyer confirms the RFQ.

WHERE: Purchase order, product category.

API Docs: N/A

Additional remarks: Purchasing managers already approve high-value POs in Odoo.

## Output

Functional specification (Responsible: Business Analyst)

HOW: Explanation of the way Odoo can handle the business need
Odoo Purchase already supports a manager approval step ("Purchase Order Approval"), but
it is triggered only by the order total. We extend the same approval step so it is also
triggered when the RFQ contains at least one product whose Product Category is marked as
requiring approval. The approval itself (To Approve state, Approve Order button,
Purchase Manager rights) stays standard.

In the standard solution, where would we change something (AS IS)
- Purchase > Configuration > Settings > Purchase Order Approval: one company-level
  minimum amount. RFQs above it go to "To Approve" on confirmation; below it they go
  straight to "Purchase Order".
- Inventory > Configuration > Product Categories: Product Category (`product.category`)
  form view. No purchasing approval option exists here.
- Purchase > Orders > Requests for Quotation: Purchase Order (`purchase.order`) form
  view, "Confirm Order" button. The approval check only compares the untaxed total to
  the minimum amount.

What's the expected flow (TO BE)?
1. On the Product Category (`product.category`) form view, add a checkbox "Requires
   Purchase Approval" under the Logistics section. Not required; default unchecked.
2. The Purchase Manager checks it on the hazardous material categories.
3. The buyer creates the RFQ as today and clicks "Confirm Order".
4. If any RFQ line has a product whose category has "Requires Purchase Approval"
   checked, the RFQ moves to "To Approve", even if the total is below the minimum amount.
   If not, the standard amount rule applies unchanged.
5. The Purchase Manager opens the RFQ and clicks the standard "Approve Order" button;
   the order becomes a Purchase Order and follows the standard flow (send to vendor,
   receipt, bill).

For your review (not part of the spec)
- [Open question] Should the rule check the product's category only, or its parent
  categories as well (e.g. "Chemicals / Flammable" under a flagged "Chemicals")?
- [Value-add] Scheduling an activity for the Purchase Manager at step 4 would make sure
  approvals are not missed. Not requested; small addition if wanted.
- [Standard / Studio] The checkbox could be added with Studio, but the confirmation
  logic in step 4 needs development.

# Example 2 (the user's own final version, 2026-12-09; match this tone and length)

## Input

WHAT: On the standard Timesheets PDF that generates alongside invoices with billable
timesheet lines, they would like to group the timesheets by the employee who billed them.
WHY: Customer requested it, and this is how they present to their clients.
WHEN: When sending/printing invoice documents. Same time this PDF report generates by default.
WHERE: Invoice
API Docs: N/A

## Output (as finalized by the user)

Functional specification (Responsible: Business Analyst)

HOW: Explanation of the way Odoo can handle the business need
When an invoice is based on billable timesheet entries, Odoo has a Timesheets PDF report
that can be printed from the invoice.

Because many employees are working on a single project at a time, the client is
requesting that the timesheet lines be grouped by employee. Currently, they are only
ordered by the date the work was performed.

In the standard solution, where would we change something (AS IS)
Timesheets PDF Report:
Group the timesheet lines that appear on that invoice BY EMPLOYEE, and then by date.
Like this view:
[screenshot]

What's the expected flow (TO BE)?
Flow remains the same:
- Billable Project created and tied to Sales Order
- Employees do work and bill time to tasks
- User creates an invoice, and chooses the date range for timesheets to include.
- User prints "Timesheets" PDF Report
- All timesheet lines should be grouped by employee, and then by date.
