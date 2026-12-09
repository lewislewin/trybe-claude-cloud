<!-- Linear: https://linear.app/trybe/issue/PMAX-35 -->
# Where is the payment mode set?

**Status after MoSCoW (9 Dec 2026): answered.** Option 2. Per offering, with a site default the operator sets in the UI or through an API, defaulting to today's behaviour.

## Question

Is the payment mode (full prepay, deposit, card guarantee, pay on the day) set per offering, per site, or both? And what happens to today's site-wide card authorisation switch?

## Why it matters

* **Churn.** A day spa left because it needed saunas prepaid and massages card-authorised only. A site-wide switch can't do that.
* **Tech tickets.** Today the site switch is flipped by a script, about two working days each way (ID-8609). About 35 sites have asked since 2023, most of them outside North America.
* **Build cost.** The amount to take is already worked out item by item (`BasketPaymentService::updateSubmitPaymentAmount()`), so asking per offering costs little more than asking per site.

## Options

1. **Per site only. Ship the self-serve toggle from ID-8609.**
   * For: smallest change. Removes the tech tickets.
   * Against: doesn't fix the mixed case (sauna prepaid, massage guaranteed). Deposits would apply to the whole site.
2. **Per offering, with the site switch as the default.**
   * For: what operators asked for. Sites that never set an offering's mode behave exactly as today.
   * Against: one more setting on each offering. Two places to look when a price seems wrong, unless the offering page shows the inherited default.
3. **Per offering only. Retire the site switch.**
   * For: one place to look.
   * Against: a migration for every site using the switch today, and every offering must be set.

## Recommendation

Option 2. Each offering's payment settings show "Use site default (card guarantee)" until changed. The site default becomes self-serve in the same build, for operators with the pilot flag on.

If we go with 2, the plan changes: ID-8609 is folded into v1 rather than shipped on its own.

## Evidence

* Deck Part 2 and the churn evidence slide.
* ID-8609: the switch, its guardrails and the ~2-day turnaround.
* `app/Basket/BasketPaymentService.php:145`: the amount to take is already split per item.

## Done when

* The decision is written up: question, options, decision, why, who decided and when.
* Anyone affected has seen it, and the brief, options map and PRD reflect it.
