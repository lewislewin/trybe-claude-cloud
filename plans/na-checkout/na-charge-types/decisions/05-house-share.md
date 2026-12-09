<!-- Linear: https://linear.app/trybe/issue/PMAX-27 -->
# How is the house share set and reported?

## Question

Operators want part of the service charge kept by the business (the house) and the rest paid to therapists. How is the share set, and how does the Service charge report split it?

## Why it matters

* **Payroll.** Today the report gives 100% of each item's charge to its practitioners, split evenly. Sites with a house share work it out by hand.
* **Law.** A charge with a house share is a service charge, not a tip, so a house share can only be set on a service charge type, never on a tip.

## Options

1. **One house share % per charge type. The report shows therapist and house columns. The therapists' part splits by service value (as NA Tips decides for tips).**
   * For: simple, and matches the deck ("19 / 3").
   * Against: no per-offering share.
2. **A house share % per charge type, overridable per offering.**
   * For: covers spas that keep more on retail-heavy offerings.
   * Against: more settings for a need we haven't seen.

## Recommendation

Option 1. Option 2 goes on the options map, triggered if operators ask.

If we go with 1, the plan changes: `ServiceChargeItems::formatItems` reads the share from the contract and adds a house row.

## Evidence

* `app/Reports/ServiceChargeItems.php:201-233` (even split, no house share).
* Deck Part 3 Should items; responsibility copy, "house share".

## Done when

* The decision is written up: question, options, decision, why, who decided and when.
* Anyone affected has seen it, and the brief, options map and PRD reflect it.

## Status after the MoSCoW meeting (9 Dec 2026)

Answered: Must. Operators set the percentage; matches the recommendation.
