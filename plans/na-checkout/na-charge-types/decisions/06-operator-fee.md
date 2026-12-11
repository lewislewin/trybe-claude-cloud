<!-- Linear: https://linear.app/trybe/issue/PMAX-28 -->
# Is the operator fee in v1?

## Question

The deck names three charge types: the mandatory service charge, the voluntary tip and an operator fee (a resort or facility fee that isn't paid to staff). Is the operator fee in v1?

## Why it matters

* **Size.** One charge per order is stored today. A fee alongside a service charge needs several charges on one order, which changes the basket's shape, revenue lines, receipts and fiscal receipts.
* **Need.** The deck's evidence is mostly about the service charge vs the tip. We have no pilot site asking for a fee yet.

## Options

1. **v1: several charges per order.**
   * For: the deck's full picture.
   * Against: probably doubles the appetite.
2. **Later. v1 has the service charge as the one charge type, and the tip stays separate (NA Tips).**
   * For: v1 stays at three to four weeks. The contract and table are built to take more types later.
   * Against: resorts with a facility fee keep doing it by hand.

## Recommendation

Option 2.

If we go with 2, the plan changes: nothing; the fee goes on the options map as "Operator fee", triggered by pilot demand.

## Evidence

* `app/Models/Basket.php:490` (one `service_charge` field).
* Deck Part 3.

## Done when

* The decision is written up: question, options, decision, why, who decided and when.
* Anyone affected has seen it, and the brief, options map and PRD reflect it.

## Status after the MoSCoW meeting (9 Dec 2026)

Answered: Later. No sticky asked for it. The kind column takes it as a new enum case (decision 08).
