<!-- Linear: https://linear.app/trybe/issue/PMAX-30 -->
# How is an order-level tip split between therapists?

## Question

When a tip isn't added for specific items, how is it divided between the therapists on the order: by the value of each therapist's service, evenly, or however the operator chooses?

## Why it matters

* **Payroll.** Today it's split evenly per item. A $20 tip on a $200 massage and a $20 add-on pays each therapist $10. For therapists, that's wrong pay.
* **Trust.** CX told customers different things in October 2026 about how tips split. One rule, shown in the report, ends that.
* **Build cost.** Each rule is a small class behind the same contract. An operator setting adds a setting and tests for each rule.

## Options

1. **By service value (the deck's default).** Each therapist gets the share of the tip that their services are of the order's tippable total. Within one item with two therapists, split evenly.
   * For: matches how guests think of a % tip. Matches the exit gate, which already charges on item value.
   * Against: a short add-on by a junior therapist earns little, which some spas may not want.
2. **Evenly per item (today).**
   * For: no change in behaviour.
   * Against: the cause of the complaints.
3. **Operator chooses per site: by value or even.**
   * For: covers both kinds of spa.
   * Against: another setting. "Even" keeps the payroll error for those who pick it.

## Recommendation

Option 1, with staff able to override any tip (ticket 3). Keep option 3 on the options map as a branch, triggered if operators ask for even splits.

If we go with 1, the plan changes: nothing; it's the brief's v1.

## Evidence

* `app/Reports/TipItems.php:421-448`: `allocateTo($itemCount)`, an even split, checked.
* ID-8695 (terminal tips pooled and split evenly, every day, a few sites).
* `app/Gantner/CalculatesGratuityAmount.php`: the exit gate charges on item value.

## Done when

* The decision is written up: question, options, decision, why, who decided and when.
* Anyone affected has seen it, and the brief, options map and PRD reflect it.
