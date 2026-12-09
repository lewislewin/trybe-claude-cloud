# NA payment modes: brief

Source: NA guest checkout deck, Part 2 (`../na-checkout/sources/`), shared context `../na-checkout/00-shared.md`
Linear: https://linear.app/trybe/project/na-payment-modes-6b4bffa5688d (P-PMAX-485)
Code map: `sources/code-map.md` · Ticket notes: `../na-checkout/sources/linear-evidence.md`
Track: v1 defined, later stages staged: per-offering modes and recording acceptance are a known change; automatic fees (stage 2) depend on Adyen and the no-show guards.
Status: superseded in part by the MoSCoW meeting of 9 Dec 2026: see `01-reconciliation.md` and `prd.md` for the final v1 scope

## The ask in one paragraph

US guests mostly expect to guarantee a booking with a card and pay on the day, not prepay. Trybe's online
shop is all or nothing per site, switched by a tech ticket. Operators want to choose per offering between
full prepay, a deposit, a card guarantee or pay on the day; to show the policy before the guest commits; and
later to charge late-cancel and no-show fees to the card automatically. Measures: fees collected vs leaked,
tech tickets to switch mode → 0, dispute rate, no-show rate.

## Evidence

- [E] ~35 sites switched to authorise-only by tech ticket since 2023, half in 2026, mostly outside NA (deck). So this isn't NA-only.
- [E] ID-8609: the switch is a script flipping `payment_settings.auth_customer_payments`, ~2 working days each way. Its guardrails: offerings only; vouchers and memberships always full payment; mixed baskets take full payment.
- [E] A day spa churned because it needed saunas prepaid but massages card-authorised only (per offering).
- [E] ID-8768: automatic tiered late-cancel fees asked for; today always manual.
- [E] No-shows need a payment method and can only be marked on the day; workarounds leave money in deposits held.
- [E/V] Visa holds last 5-10 days, so a hold at booking can't cover most lead times: $0 verification now, charge later, with consent.
- [H] Payment timing decides where tips and service charges can happen later (Parts 1 and 3).

## Today in the code (checked)

- **"Authorise" is already a $0 card save, not a bank hold.** An auth basket creates an `on_demand` payment whose amount is the order total, but Adyen is sent 0 (`app/Payments/AdyenBasketCheckoutService.php:356`) and the card is stored (`HandleAuthorisationEvent`, `STATUS_PAYMENT_METHOD_STORED`). Staff charge it later with `onDemandCharge`, capped at that amount. So the deck's "$0 verification" exists today for Adyen: the open Adyen question shrinks to the no-show transaction type for stage 2.
- **The amount to take is already split per item.** `BasketPaymentService::updateSubmitPaymentAmount()` (`app/Basket/BasketPaymentService.php:145`) sets `submit_payment_amount` (pay now) and `submit_auth_amount` (card saved). With the site switch on, everything goes to auth; otherwise auto-confirm items are paid now and enquiry items authorised. Everything downstream (Adyen and Stripe checkout, submit checks) reads those two amounts.
- Vouchers and memberships can't use auth (`canPayUsingAuth()`), so one in the basket forces full prepay.
- **No deposit concept on offerings.** But any payment before the visit is already a "deposit" in the ledger and redeemed when the order is finalised, so a part payment needs no ledger change.
- **No policy acceptance is stored.** Terms are implied ("By clicking proceed…"); only a `save_card_opt_in` boolean is saved. FreedomPay and Datatrans store card consent with a timestamp; FreedomPay also has a zero-value verification service with no production caller.
- **Cancellation and no-show guards that fees will hit (stage 2):** a part-paid order can't be self-cancelled (`CancelBasketItemService::checkCancellable`, :147-164); a no-show needs the order fully paid, and a stored card doesn't count (`OrderService::markAsNoShow` :471, test `MarkOrderAsNoShowApiTest.php:320`); charging is refused after cancel or no-show (`OrderPaymentController.php:113`). So staff must charge first, then change status.
- Auth baskets are forced onto Pay by Link rather than Adyen Web Components (`CreateSessionController.php:46`).
- Tests: `AdyenBasketCheckoutServiceTest`, `BasketPaymentServiceTest`, `CheckoutControllerTest`, `MarkOrderAsNoShowApiTest`, `CancelBasketItemServiceTest`. Gap: the site-wide auth branch has no test.

## Shape of the build

- **New MySQL tables:** `offering_payment_modes` (site_id, offering_type, offering_id → Mongo id, mode: prepay / deposit / guarantee / on_the_day, deposit_type % or fixed, deposit_value); `policy_acceptances` (basket_id, site_id, policy text hash + copy, accepted_at, source, ip). Real FKs none needed between them; indexes on site + offering and basket.
- **Mongo to MySQL, if cheap:** the site switch `payment_settings.auth_customer_payments` could become the site default row in MySQL. Small, but read in several places: propose leaving it in Mongo for v1 and reading it through the new contract as the fallback.
- **Module:** `app/PaymentModes/` with contracts `PaymentModes` (mode and pay-now share for an item) and `PolicyAcceptances`; Eloquent implementations; `PaymentModesServiceProvider`; no facade (one call site).
- **Hook points in existing code:** (1) `BasketPaymentService::updateSubmitPaymentAmount()` asks the contract per item when the module is on for the site; (2) `CheckoutController::store` records the acceptance next to `save_card_opt_in`; (3) guest checkout copy shows the policy and what's charged now vs later. Staff app: a payment section on the offering's settings.
- **Switch:** a site setting (pilot flag), off by default. With it off, `updateSubmitPaymentAmount` runs exactly as today; add the missing test for the site-wide auth branch first.

## v1 candidate

- **In:** per-offering mode (prepay, deposit % or fixed, card guarantee, pay on the day) set by the operator; the site's current switch as the default; a basket's pay-now amount is the sum of each item's share; card guarantee uses today's $0 card save; policy shown and accepted with a timestamp; deposit applied to the bill (already true).
- **Stage 2:** automatic tiered late-cancel and no-show fees charged to the saved card (ID-8768, ID-8806), with the guards above relaxed.
- **Later:** group deposits and longer windows, cancel-to-credit, peak-time payment rules (link to yield).
- **Out:** auth holds for future dates, surcharging.
- **Appetite:** about three weeks of AI-assisted work (to size with Dan).

## Open questions

| # | Question | Kind | Owner | Blocks v1? |
| -- | -- | -- | -- | -- |
| 1 | Where is the mode set, and what happens to the site switch? | Decision | Lewis / product | Yes |
| 2 | Mixed basket: sum each item's share, or strictest mode wins? | Decision | Lewis / product | Yes |
| 3 | What does a card guarantee save the card "for": the item price, the maximum fee, or nothing? | Decision | Lewis + Dan | Yes |
| 4 | Can a guest self-cancel an order with a deposit, and what happens to the deposit? | Decision | Lewis / product | Yes |
| 5 | What policy text is accepted: site terms, a cancellation policy per offering, or both? | Decision | Lewis / product | Yes |
| 6 | Is the site switch's self-serve toggle (ID-8609) shipped first, on its own? | Decision | Lewis / product | No |
| 7 | Does Adyen accept the no-show transaction type for spas? | Engineering | Dan / Adyen | Stage 2 |
| 8 | Canada: Interac debit when a card must be on file | Commercial | Sales / onboarding | No |
| 9 | Does the service charge apply to fees? | Decision | NA charge types | Stage 2 |

## Signals v1 must collect

Mode per offering and changes over time; bookings by mode; deposits taken; guarantees saved and later charged (manual, until stage 2); policy acceptances; cancellations and no-shows per mode (baseline for fees); tech tickets to switch mode.

## Videos to record

1. Operator sets the massage to card guarantee and the sauna to prepay (~1 min)
2. Guest books both online, sees the policy, accepts, pays only for the sauna (~1½ min)
3. Staff check the guest out: deposit or prepaid part taken off, guarantee card charged for the rest (~1 min)
