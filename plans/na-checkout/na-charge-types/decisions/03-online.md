<!-- Linear: https://linear.app/trybe/issue/PMAX-25 -->
# How does the service charge appear online?

## Question

Online orders get no service charge today. When they do, is it in the price the guest first sees, added at checkout, or both?

## Why it matters

* **All-in pricing law.** CA, MN, MA and CO, and probably the FTC fee rule for spa and stay packages, require a mandatory fee in the first price shown.
* **Guests' trust.** A charge that appears only at checkout, or only in the spa, is the "two different numbers" complaint.
* **Build cost.** Showing it in every listed price touches the shop's offering pages, the calendar and the package pages. Adding it at checkout touches only the basket.

## Options

1. **Added at checkout, as its own line, with the price list saying "plus 20% service charge".**
   * For: smallest change. Same total online and in the spa.
   * Against: not all-in pricing; not enough in the states above.
2. **All-in prices everywhere (the price shown includes the charge), with the split shown at checkout.**
   * For: meets all-in pricing.
   * Against: every price display changes. Tax shown on top of an all-in price is confusing.
3. **Operator chooses option 1 or 2 per charge type.**
   * For: lets sites in all-in states comply while others keep the familiar style.
   * Against: both builds.

## Recommendation

Option 3, but build option 1 first and option 2 in the same stage only if the legal answer on the FTC rule says it's needed for most pilot sites. The operator owns the choice (deck decision log).

If we go with 3, the plan changes: a "shown in price" setting on the charge type, and the shop's price display reads it through the contract.

## Evidence

* `app/Basket/Traits/UpdatesBasketTotals.php:252-261` (online gate).
* `resources/js/.../CheckoutBasketAmounts.tsx:92-144` (guest totals).
* Deck regulatory slide, point 3; decision log, "online price vs added at checkout".

## Done when

* The decision is written up: question, options, decision, why, who decided and when.
* Anyone affected has seen it, and the brief, options map and PRD reflect it.

## Status after the MoSCoW meeting (9 Dec 2026)

Partly answered: online is a Must. "Added at checkout" in v1; all-in prices later, behind a legal trigger (reconciliation, Question 2).
