<!-- Linear: https://linear.app/trybe/issue/PMAX-24 -->
# What is the service charge worked out on?

## Question

The service charge is worked out on different amounts depending on how it was added. Which one base should every path use, and does the operator choose?

## Why it matters

* **It causes "two different numbers".** Automatic charges use the price after item discounts and before tax. The staff modal, with no flag set, uses the order total. An order-level % uses a third base. The same 20% can give different amounts for the same order.
* **Two hidden flags already change it:** `apply_service_charge_to_gross` (site, no UI) and `apply_service_charge_to_price` (auth, modal only).
* **Rules.** In Canada GST/HST applies to the service charge, so tax must not be in its base.

## Options

1. **Net (before tax), after all discounts, everywhere. No choice.**
   * For: one number. Guests pay a charge on what they actually paid for. Matches most US practice.
   * Against: sites on the gross flag today see a smaller charge.
2. **Net or gross (before discounts), chosen per charge type, applied everywhere.**
   * For: covers the sites that want the charge on the full price. Replaces both hidden flags with one visible setting.
   * Against: one more setting to explain.
3. **Keep today's bases.**
   * Against: keeps the bug.

## Recommendation

Option 2, defaulting to net after all discounts. The turn-on step sets a site already on the gross flag to gross, so nothing changes for it.

If we go with 2, the plan changes: one `ChargeBase` contract used by the automatic charge, the staff modal and the order-level %. The modal stops reading the auth flag when the module is on.

## Evidence

* `app/Basket/BasketServiceChargeService.php:415-422` and :513-529 (bases).
* `packages/app/src/screens/OrderDetails/components/ServiceChargeModal.tsx:166, 319, 399` (modal base).
* Deck regulatory slide, point 7.

## Done when

* The decision is written up: question, options, decision, why, who decided and when.
* Anyone affected has seen it, and the brief, options map and PRD reflect it.

## Status after the MoSCoW meeting (9 Dec 2026)

Still open, and still needed: the online Must (M2) depends on it. Recommendation unchanged.
