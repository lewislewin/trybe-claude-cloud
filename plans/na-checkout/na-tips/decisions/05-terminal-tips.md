<!-- Linear: https://linear.app/trybe/issue/PMAX-34 -->
# Which items does a card-terminal tip belong to?

## Question

When a guest tips on the card reader, which therapists does it go to: the whole order's, or only those of the items being paid for in that payment?

## Why it matters

* **The everyday problem.** In a group, each guest pays their own share on the reader and tips different amounts. Today every terminal tip is order-level, so all of them are pooled and split across every therapist (ID-8695).
* **What's known at payment time.** A payment doesn't record which items it's for (checked: `Payment` has no item ids; items are matched by revenue allocation afterwards).

## Options

1. **The whole order, split by value (ticket 1's rule).**
   * For: no change to the payment flow.
   * Against: doesn't fix ID-8695.
2. **The items the payment was sent for, when staff chose items; otherwise the whole order.**
   * For: fixes the group case whenever staff send per guest, with no new screen.
   * Against: depends on staff picking items, and on the payment carrying them (to check in the code).
3. **Per-guest checkout first, then tips follow the guest.**
   * For: the full fix.
   * Against: per-guest checkout is a bigger stage.

## Recommendation

Option 1 in v1, with option 3 as the next stage. Checked: a card-reader payment doesn't record which items it's for (items are matched to it later, by revenue allocation), so option 2 needs per-guest checkout anyway.

If we go with 1, the plan changes: nothing; it's the spec's default.

## Evidence

* `app/Payments/AdyenTerminalPaymentService.php:691-704` (the tip is order-level today).
* ID-8695 and SUP-1108.

## Done when

* The decision is written up: question, options, decision, why, who decided and when.
* Anyone affected has seen it, and the brief, options map and PRD reflect it.
