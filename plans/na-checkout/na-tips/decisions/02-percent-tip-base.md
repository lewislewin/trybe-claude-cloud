<!-- Linear: https://linear.app/trybe/issue/PMAX-31 -->
# What is a % tip worked out on?

## Question

When a guest tips a percentage, what is it a percentage of: the service price before tax and discounts, the price after discounts, or what's being paid?

## Why it matters

* **Today each entry point uses a different base.** The exit gate uses items' price before tax and discounts. The card reader uses the amount being charged, after tax and service charge, and maybe only part of the bill. The receipt shows a "tip %" against the total after tax and discounts.
* **Rules.** Quebec requires the % on the pre-tax price. The deck's default is pre-tax.
* **Prepaid bookings.** When the booking was prepaid, the amount being charged is 0 or a small balance, so a terminal % is meaningless.

## Options

1. **The service price before tax and discounts, for every entry point we control (POS, exit gate).**
   * For: one rule, the legal one in Quebec, and the one guests expect ("20% of the massage").
   * Against: on a discounted treatment the tip is on the full price.
2. **The service price after discounts, before tax.**
   * For: reflects what the guest paid.
   * Against: different from the exit gate today, so that would change too.
3. **Whatever's being paid (today's terminal behaviour).**
   * For: no change.
   * Against: wrong on prepaid and part-paid bookings, and includes tax.

## Recommendation

Option 1 for POS and the exit gate in v1. The card reader stays as it is in v1, because Trybe doesn't send it the tip options. Ask Dan whether Adyen can take Trybe's options (a separate engineering question), which would decide a later stage.

If we go with 1, the plan changes: POS gets % quick picks on the pre-tax price. The receipt's "tip %" uses the same base.

## Evidence

* `app/Gantner/CalculatesGratuityAmount.php:126-142` (exit-gate base).
* `app/Payments/AdyenTerminalPaymentService.php:784` (`AskGratuity`, no options sent).
* `app/Models/Basket.php:1132-1152` (receipt tip %).
* ID-8607; deck regulatory slide, point 7.

## Done when

* The decision is written up: question, options, decision, why, who decided and when.
* Anyone affected has seen it, and the brief, options map and PRD reflect it.
