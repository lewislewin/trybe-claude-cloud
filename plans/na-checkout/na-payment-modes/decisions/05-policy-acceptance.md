<!-- Linear: https://linear.app/trybe/issue/PMAX-38 -->
# What policy does the guest accept, and what do we keep?

**Status after MoSCoW (9 Dec 2026): obsolete for v1.** "Record when a guest accepts a payment or cancellation policy" is in Won't (Q4). Reopen with stage 2 fees.

## Question

What does the guest accept at checkout (the site's terms, a cancellation and payment policy per offering, or both), and what does Trybe store as proof?

## Why it matters

* **Disputes.** A card-on-file charge needs consent and a disclosed policy. Click-to-accept with a timestamp helps win chargebacks (deck).
* **Today nothing is stored.** Terms are implied ("By clicking proceed…"); only a "save my card" yes/no is kept. FreedomPay and Datatrans card saves already store consent with a timestamp, so there's a shape to copy.
* **Stage 2.** Automatic fees are only safe if we can show the guest agreed to that exact policy.

## Options

1. **The site's existing terms, with a required tick box. Store who, when, and a copy of the text.**
   * For: no new settings. Proof exists from day one.
   * Against: one policy for every offering, though modes can differ per offering.
2. **A payment and cancellation policy per payment mode, written by the operator, shown for each item in the basket. Store each accepted text with a timestamp.**
   * For: matches what the guest is actually agreeing to per item.
   * Against: more settings and more checkout copy.
3. **Option 1 now, with each item's mode and its consequence ("pay $40 deposit now, rest on the day") shown in the basket from Trybe's own wording.**
   * For: guests see exactly what each item costs now and later, without operators writing policies per mode.
   * Against: operator policy wording stays site-wide until stage 2.

## Recommendation

Option 3. Store acceptances in a new MySQL table (basket, site, accepted at, source, a hash and a copy of the text). Per-mode operator policies come with stage 2 fees, where the wording matters most.

If we go with 3, the plan changes: a `policy_acceptances` table and a required tick box in v1. The per-mode policy text is a stage 2 branch.

## Evidence

* `resources/views/shop/checkout/show.blade.php:514-519` (implied terms); `CheckoutController.php:382` (only `save_card_opt_in` stored).
* FreedomPay consent `{agreed, at, source, wording}`: `app/Payments/FreedomPay/FreedomPaySavedCardService.php:93-96`.
* Deck regulatory slide, point 8.

## Done when

* The decision is written up: question, options, decision, why, who decided and when.
* Anyone affected has seen it, and the brief, options map and PRD reflect it.
