<!-- Linear: https://linear.app/trybe/issue/PMAX-36 -->
# What does a card guarantee save the card for?

**Status after MoSCoW (9 Dec 2026): still open, small.** Card guarantee stays in v1 inside "default payment mode by segment" (Should). Option 1 for v1; Dan to confirm reports. The fee cap moves with stage 2.

## Question

When a guest guarantees a booking with a card, what amount is the saved card "for": the item's full price, the most a fee could be, or no amount at all?

## Why it matters

Today's card authorisation is not a bank hold. Adyen is sent 0 and the card is saved, but Trybe records a payment for the full order amount. That amount does two jobs:

* **It caps what staff can charge later** (`AdyenPaymentService::onDemandCharge()`).
* **It counts towards "paid" when working out the balance** (`Basket::getOutstandingPaymentAmount()`), but not when marking a no-show (`OrderService::markAsNoShow()` needs real payments).

So the amount decides what the guest sees ("we'll authorise $180"), what staff can charge, and whether reports call the order paid.

## Options

1. **The item's full price, as today.**
   * For: no change to checkout or charging. Staff can take the whole bill from the card after the visit.
   * Against: the guest sees "we'll authorise $180" for a guarantee, which reads like a hold. The order looks paid when it isn't.
2. **The most the cancellation policy could charge (e.g. 100% inside 24h = the item price; 50% = half).**
   * For: matches what the guest agreed to. Needed for stage 2 fees anyway.
   * Against: needs the policy in v1. The guest still pays on the day by another method.
3. **A separate "card on file" record with no amount, and charges with their own consent and reason.**
   * For: honest in reports and to the guest ("your card is saved, nothing is charged now").
   * Against: new payment handling. Most of the build cost of v1.

## Recommendation

Option 1 for v1, with new copy ("Your card is saved to guarantee your booking. Nothing is charged now."). Revisit with option 2 when stage 2 fees are built, which is when the cap starts to matter. Ask Dan whether the "counts as paid" behaviour breaks anything in reports for guarantee-only orders.

If we go with 1, the plan changes: only the checkout copy changes in v1. Stage 2 takes on option 2.

## Evidence

* `app/Payments/AdyenBasketCheckoutService.php:356`: Adyen is sent 0 for card-saved payments.
* `app/Models/Basket.php:968-994` (balance) and `app/Basket/OrderService.php:471` with `tests/Feature/MarkOrderAsNoShowApiTest.php:320` (no-show).

## Done when

* The decision is written up: question, options, decision, why, who decided and when.
* Anyone affected has seen it, and the brief, options map and PRD reflect it.
