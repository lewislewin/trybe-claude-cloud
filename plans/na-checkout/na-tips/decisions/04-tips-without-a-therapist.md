<!-- Linear: https://linear.app/trybe/issue/PMAX-33 -->
# Where do tips on items with no therapist go?

## Question

A guest tips on a day pass, a session or a product, with no therapist attached. Who gets that tip in the report?

## Why it matters

* **Money goes missing.** The exit gate charges tips on day passes and sessions, but the Tips report drops items with no practitioner. A bathhouse guest's per-guest tip on a day pass is credited to nobody.
* **Tips belong to staff.** A tip can't be kept by the house (FLSA), so it has to land somewhere staff can be paid from.

## Options

1. **An "Unassigned" line in the Tips report, per site, for the operator to distribute.**
   * For: nothing disappears. The operator decides who gets it (front desk, attendants).
   * Against: manual work for the operator.
2. **Split across the order's other therapists.**
   * For: automatic.
   * Against: gives a sauna tip to a massage therapist who wasn't involved.
3. **Let operators name staff (attendants) for sessions and day passes.**
   * For: right answer long term.
   * Against: a new staffing concept. Too big for v1.

## Recommendation

Option 1 for v1. Option 3 goes on the options map, triggered by how much lands in Unassigned.

If we go with 1, the plan changes: the report adds an Unassigned row, and the allocation table allows no practitioner.

## Evidence

* `app/Gantner/CalculatesGratuityAmount.php:96-100` (sessions and day passes are tippable).
* `app/Reports/TipItems.php:429-435, 459-467` (items with no practitioner are left out).
* Deck regulatory slide, point 4.

## Done when

* The decision is written up: question, options, decision, why, who decided and when.
* Anyone affected has seen it, and the brief, options map and PRD reflect it.
