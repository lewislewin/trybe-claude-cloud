<!-- Linear: https://linear.app/trybe/issue/PMAX-22 -->
# What does a basket with mixed payment modes take?

**Status after MoSCoW (9 Dec 2026): still open** (not discussed). Recommendation unchanged; the group deposit raises an item's share and never lowers it.

## Question

When a basket holds offerings with different modes (a prepaid sauna and a guaranteed massage), what is charged when the guest books?

## Why it matters

* **Guest trust.** The guest should see one clear "pay now" and "pay later" amount.
* **Build cost.** The checkout already handles one amount paid now plus one card saved (partial authorisation exists for enquiry items). Anything else means a new checkout flow.
* **Vouchers and memberships.** Today one of these in the basket forces full prepay for everything.

## Options

1. **Sum each item's share.** Prepay items are paid in full, deposits pay their deposit, guarantee and pay-on-the-day items pay 0. The card is saved for the rest if any item is a guarantee.
   * For: each item does what its offering says. It fits today's two amounts (`submit_payment_amount`, `submit_auth_amount`) with no new checkout flow.
   * Against: a basket can show three kinds of item at once, so the checkout copy has to explain it.
2. **The strictest mode wins.** Any prepay item means the whole basket is prepaid.
   * For: simple to explain.
   * Against: brings back the problem the churned site had.
3. **Keep today's rule for vouchers and memberships, and option 1 for everything else.**
   * For: vouchers and memberships are sold, not booked, so prepay is right for them.
   * Against: none beyond option 1's.

## Recommendation

Option 3: option 1 for offerings, and vouchers and memberships are always paid in full, alone. That needs the existing "one voucher forces full prepay" rule narrowed to the voucher's own line, which is a small change, behind the flag.

If we go with 3, the plan changes: the voucher rule (`canPayUsingAuth()`) is narrowed only for sites with the pilot on.

## Evidence

* `BasketPaymentService::updateSubmitPaymentAmount()` (:145-175) already splits items into paid now and card saved.
* `AdyenBasketCheckoutService::createPayment()` (:208-269) already creates a payment plus a second card-saved payment for partial authorisation.
* ID-8609's guardrail: "mixed baskets take full payment" today.

## Done when

* The decision is written up: question, options, decision, why, who decided and when.
* Anyone affected has seen it, and the brief, options map and PRD reflect it.
