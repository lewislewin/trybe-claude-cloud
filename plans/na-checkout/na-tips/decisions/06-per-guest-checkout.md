<!-- Linear: https://linear.app/trybe/issue/PMAX-21 -->
# Is per-guest checkout in v1?

## Question

Should guests in a group be able to check out and tip separately (ID-8575) in v1, or in a later stage?

## Why it matters

* **Groups are where tips go wrong most.** One order is one bill today, so guests can't each settle their own share.
* **Size.** Per-guest checkout changes payments, receipts and order status, not just tips. It would roughly double v1.

## Options

1. **v1.**
   * For: fixes group tips fully.
   * Against: doubles the appetite. Touches payment code the payment modes project is also changing.
2. **Stage 2, after v1 shows how often tips land on the wrong guest.**
   * For: v1 stays at about two weeks. Stage 2 is decided on data.
   * Against: a group keeps one bill, so tips from different guests are pooled across the order.

## Recommendation

Option 2.

If we go with 2, the plan changes: nothing; it stays in the build spec's "Not in this build" list.

## Evidence

* ID-8575; deck Part 1 MoSCoW (Must) and dependency slide ("per-guest checkout underpins group tips, group deposits and split folios").

## Done when

* The decision is written up: question, options, decision, why, who decided and when.
* Anyone affected has seen it, and the brief and build spec reflect it.
