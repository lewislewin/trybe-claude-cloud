<!-- Linear: https://linear.app/trybe/issue/PMAX-37 -->
# Can a guest cancel online after paying a deposit?

**Status after MoSCoW (9 Dec 2026): still needed.** Partial deposits are now a Must, so deposits switch off self-cancel for those orders. Option 1 for v1 needs product's sign-off.

## Question

When a guest has paid a deposit, can they cancel the booking themselves online, and what happens to the deposit?

## Why it matters

* **Today a part-paid order can't be self-cancelled** (`CancelBasketItemService::checkCancellable`). A deposit is a part payment, so turning deposits on would quietly switch off online cancellation for those orders.
* **Guests.** Some operators want "cancel by 48 hours and get your deposit back" (deck norms). Others keep it.
* **Refunds.** Self-cancel with a refund needs an automatic refund of the deposit.

## Options

1. **Keep today's rule. Orders with a deposit can only be cancelled by staff.**
   * For: no change. Staff decide each case.
   * Against: more calls to reception. Pushes the work back on the operator.
2. **Allow self-cancel inside the offering's existing cancellation window, refunding the deposit; outside it, the deposit is kept.**
   * For: uses the existing per-offering cancellation window, the closest thing to a policy today. Clear for guests.
   * Against: needs an automatic refund path for the deposit. "Kept" is really a fee, so it overlaps stage 2.
3. **Allow self-cancel and always keep the deposit (non-refundable deposits, as med-spas use).**
   * For: simple, and it's what deposits mean for some segments.
   * Against: wrong for spas that refund inside a window.

## Recommendation

Option 1 for v1, with the policy text saying so ("to cancel, call us"). Option 2 moves into stage 2 alongside automatic fees, since both decide what happens to money on cancellation.

If we go with 1, the plan changes: nothing extra in v1. The deposit-on-cancel rule moves to stage 2 on the options map.

## Evidence

* `app/Basket/CancelBasketItemService.php:147-164`: part-paid orders can't be self-cancelled. Lines :152-157 also look inverted for products set to "cancel if unpaid": worth its own bug ticket.
* Deck: norms by segment (AIRE-style 48h then forfeit; med-spa fixed non-refundable deposits).

## Done when

* The decision is written up: question, options, decision, why, who decided and when.
* Anyone affected has seen it, and the brief, options map and PRD reflect it.
