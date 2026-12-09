<!-- Linear: https://linear.app/trybe/issue/PMAX-34 -->
# Which therapists does a card-terminal tip go to?

**Answered in the MoSCoW meeting, 9 Dec 2026 (Rachel, Nufar, Mai, Lewis).**

## Question

When a guest tips on the card reader, which therapists does it go to: the whole order's, or only
those of the items being paid for? And can the guest pick a therapist on the terminal?

## Decision

* **Per-therapist tipping on the terminal is Won't.** Adyen can only do it with stepped screens
  (one therapist per screen, more taps), older terminals can't, and it would then be expected on
  Stripe and the Gantner gate too. Showing therapist and treatment names on the tip screen is Won't
  for the same reason.
* **Terminal tips stay order-level** and split by the site's rule (decision 01): by service value
  by default, or evenly.
* **A guest who wants to tip one therapist does it at the order**, not on the terminal: staff pick
  the therapist and the amount, the tip goes on the order as its own line, and any payment method
  settles it. This is the new Must "Let a guest tip each therapist separately", scoped to order level only.
  This works for every payment provider because it is just another amount on the order.

## Why

The meeting judged the terminal version not minimal or viable: provider-specific UI, more clicks,
and an inconsistent experience across providers. The order-level version covers the guest need
(ID-8695: "every terminal tip comes back as one whole-order tip") with no terminal work.

## What changes in the plan

* New in v1: tip one therapist at the order (`POST /shop/orders/{order}/direct-tips`, $ or % of
  that therapist's services before tax). Its whole amount is stored against the therapist
  (method `direct`). Built on `prototype/na-tips`.
* "Card-reader tips per guest" leaves the later list; per-guest attribution comes from paying per
  guest at the order (decision 06).

## Evidence

* `app/Payments/AdyenTerminalPaymentService.php:691-704`: the terminal tip is order-level today.
* Miro: "Let a guest tip each therapist separately" (Medium; one NA site, ID-8695; workshop;
  Boulevard does it), Must, with the note "excluding tip on terminal; split tip only via order".
* Transcript 14:37-14:43.
