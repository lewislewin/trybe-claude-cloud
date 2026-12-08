<!-- Linear: https://linear.app/trybe/issue/PMAX-32 -->
# Who can change a tip's split, and until when?

## Question

Staff need to correct a split ("the guest said the tip was all for Maria"). Who can do it, until when, and what's recorded?

## Why it matters

* **Payroll.** Once tips are exported for payroll, a later change makes the export wrong.
* **Records.** The FICA tip credit and UK tips law both need accurate per-employee tip records. A change without a record is a compliance gap.
* **Today the split isn't stored at all**, so there's nothing to change. Stored allocations (the brief's build shape) make an audit trail possible.

## Options

1. **Any staff member who can take payments, any time. Every change recorded with who and when.**
   * For: simplest. Nothing blocks a correction.
   * Against: changes after payroll go unnoticed.
2. **As option 1, plus a permission for changes after the order's day has closed.**
   * For: reception fixes mistakes on the day; managers handle later corrections.
   * Against: needs a new permission.
3. **Locked after a payroll cut-off the operator sets.**
   * For: payroll exports never change.
   * Against: needs the payroll export (a later stage) to mean anything.

## Recommendation

Option 2. Store each change in MySQL with who and when, and show "changed by" in the Tips report. The cut-off (option 3) comes with the payroll export stage.

If we go with 2, the plan changes: a new permission (for example "Change tips after the day"), and an override view in the tip modal.

## Evidence

* Deck: Should item, "tips-by-staff export for payroll, with an audit trail of tip changes".
* Deck regulatory slide, points 5 and 6; Ricky's note on UK record keeping.

## Done when

* The decision is written up: question, options, decision, why, who decided and when.
* Anyone affected has seen it, and the brief, options map and PRD reflect it.
