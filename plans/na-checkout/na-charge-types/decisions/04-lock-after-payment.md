<!-- Linear: https://linear.app/trybe/issue/PMAX-26 -->
# Can a paid online order's service charge change later?

## Question

Once a guest has paid online, can the service charge on their order change when the order is recalculated (a reschedule, check-in, an item added)?

## Why it matters

* **Today it can.** About 15 places in `OrderService` recalculate totals, plus kiosk check-in and reschedules. Once online orders carry a charge, any of them can change it after the guest has paid, which is the "two different numbers" complaint.
* **Some changes are right.** If staff add a treatment, the charge on that treatment should be added.

## Options

1. **Lock the charge on items the guest paid for online. New items get the charge as normal. Staff can still change it by hand.**
   * For: what the guest paid for stays what they paid. Staff keep control.
   * Against: a price change on a paid item leaves its charge at the old amount.
2. **Always recalculate.**
   * Against: the bug.
3. **Lock the whole order's charge after payment.**
   * Against: new items get no charge.

## Recommendation

Option 1.

If we go with 1, the plan changes: each item stores the charge it was paid with, and the recalculation keeps it for paid items.

## Evidence

* Code map, "Two different numbers", cause 1 (`GuestCheckInWizardController.php:199`, `AuditsRescheduleSettlements.php:115-130`).

## Done when

* The decision is written up: question, options, decision, why, who decided and when.
* Anyone affected has seen it, and the brief, options map and PRD reflect it.

## Status after the MoSCoW meeting (9 Dec 2026)

Still open, and still needed: the online Must (M2) depends on it. Recommendation unchanged.
