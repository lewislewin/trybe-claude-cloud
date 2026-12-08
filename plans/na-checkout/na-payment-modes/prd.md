# NA payment modes: PRD (v1)

Brief: `00-brief.md` · Track: v1 defined, later stages staged · Linear: https://linear.app/trybe/project/na-payment-modes-6b4bffa5688d (P-PMAX-485)
Status: Draft, for product sign-off and design discussion. Slices are a first guess; they are cut properly after sign-off (shaping).

## Outcome

Operators choose, per offering, whether guests prepay, pay a deposit, guarantee with a card or pay on the day,
without a tech ticket. Guests see and accept the policy before they commit, and the acceptance is kept.
Measures: tech tickets to switch mode → 0, bookings by mode, policy acceptances recorded.

## Decisions (recommended, for product sign-off)

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | Where the mode is set | Per offering, defaulting to the site's mode. The site's mode becomes self-serve (ID-8609 folded in). | Deck evidence (day spa churn), deck default "payment mode by segment"; PMAX-35 |
| 2 | What a card guarantee covers | As today: the card is saved for $0 and staff can charge up to the item's price. New copy says nothing is charged now. | PMAX-36; Dan to confirm guarantee-only orders don't break reports |
| 3 | Cancelling an order with a deposit | Staff only in v1; the policy says "to cancel, call us". The deposit-on-cancel rule moves to stage 2 with fees. | PMAX-37 |
| 4 | What the guest accepts | The site's terms, with a required tick box, stored with a timestamp and a copy of the text. Per-mode policy text comes with stage 2. | Deck guardrail "timestamped policy acceptance"; PMAX-38 |
| 5 | How the deposit is recorded | No ledger change: a payment before the visit is already a deposit and is redeemed at the end. | Checked in code |

Open decision ticket: [PMAX-22](https://linear.app/trybe/issue/PMAX-22) mixed baskets: sum each item's share (recommended), or full payment as
ID-8609's guardrail says. Slices 1-3 don't depend on it; slice 4 does.

## Requirements

**Operator**
1. The site's payment settings show the default mode (prepay, deposit, card guarantee, pay on the day), self-serve for sites with the switch on.
2. Each offering's settings show "Use site default (…)" or a mode of its own; a deposit is a % or a fixed amount.
3. Changing a mode is recorded with who and when.

**Guest (online shop)**
4. Checkout shows, per item, what's charged now and what's due later, and the total to pay now.
5. The guest must tick to accept the site's terms before paying or saving a card; the acceptance is stored with the text they saw.
6. A card guarantee saves the card without charging it.

**Staff**
7. The order shows each item's mode, what was paid, and the guarantee card, so staff can take the rest at checkout.

**Off**
8. With the switch off, what a basket asks the guest to pay is exactly as today, including the site-wide authorise switch.

## Shape of the build

- **Module:** `app/PaymentModes/`: contracts `PaymentModes` (mode and pay-now share for an item) and `PolicyAcceptances`; `EloquentPaymentModes`, `EloquentPolicyAcceptances`; `PaymentModesServiceProvider`. No facade.
- **MySQL tables:**
  - `payment_modes`: uuid id, site_id, offering_type, offering_id (nullable = site default), mode, deposit_type (`percent`, `fixed`, nullable), deposit_value (int), created_by, timestamps. Unique (site_id, offering_type, offering_id).
  - `payment_mode_changes`: audit rows (mode before and after, who, when).
  - `policy_acceptances`: uuid id, site_id, basket_id, text_hash, text, accepted_at, source, ip. Index (basket_id).
- **Mongo to MySQL:** the site's `payment_settings.auth_customer_payments` stays in Mongo and is read through `PaymentModes` as the default when the site has no row.
- **Hook points in existing code (3):**
  1. `BasketPaymentService::updateSubmitPaymentAmount()` asks `PaymentModes` per item when the switch is on.
  2. `CheckoutController::store` records the acceptance next to `save_card_opt_in`.
  3. Guest checkout shows the per-item copy and the tick box (shop React).
  Staff app: a payment section on offering settings and in site payment settings.
- **Switch:** site feature `payment_modes`, off by default. First, add the missing test for today's site-wide authorise branch, then the off-path test.

## Slices (first guess, for shaping after sign-off)

| # | Slice | Delivers | Tests | Video |
|---|---|---|---|---|
| 1 | Module skeleton and switch | Contracts, tables, provider; tests for today's authorise branch and the off path | Off-path tests on `BasketPaymentService` | — |
| 2 | Site default, self-serve | Site payment settings show and change the default mode, with audit | Settings feature and app tests | — |
| 3 | Per-offering mode | Mode on an offering's settings; a basket of one item pays that item's share | Feature tests per mode, with worked amounts | "Operator sets the massage to card guarantee" |
| 4 | Mixed baskets | Pay-now amount per decision 02 | Feature tests with vouchers and memberships | "Guest books a massage and a sauna" |
| 5 | Policy acceptance | Tick box, stored acceptance, per-item copy at checkout | Checkout feature tests; shop UI test | (in the video above) |
| 6 | Staff view | Mode, paid and guarantee per item on the order | App tests | "Staff check the guest out" |

## Not in this build

| Item | Trigger to start it |
|---|---|
| Automatic late-cancel and no-show fees (ID-8768, ID-8806) | v1 live; Adyen's no-show answer (Dan); staged track |
| Guest self-cancel with a deposit | With fees |
| Per-mode policy text | With fees |
| Group deposits, longer windows, cancel-to-credit | Operator asks |
| Peak-time payment rules | Yield work |

## Signals

Mode per offering over time; bookings by mode; deposits taken; guarantees saved and later charged; acceptances; cancellations and no-shows per mode (the baseline for fees).
