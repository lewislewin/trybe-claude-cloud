# NA Tips: plan vs the 9 Dec MoSCoW meeting

Source: "US Expansion MOSCOW" (9 Dec 2026, Rachel, Nufar, Mai, Lewis), the Miro board's **Tips & Bill
splitting** section (screenshots in the meeting notes) and its transcript. Board counts: Must 5,
Should 2, Could 5, Won't 5. Priority: Tips first; all Musts and Shoulds before Christmas.

## What changed in the plan

| # | Board item | Board | Plan on 8 Dec | Now | Where |
|---|---|---|---|---|---|
| M1 | Define tip / gratuity / autograt / service charge | Must | Not a Tips item | The definitions are a product decision in the PRD. Storage of charge types stays in NAEX: Charge Types | PRD "Definitions" |
| M2 | Operator chooses how a shared tip splits, in settings | Must | Fixed rule: by value, with a staff override | Site setting: **by service value (default)** or **even**. "Custom" is the staff override on any single tip, not a third rule | Decision 01 (reworked); built |
| M3 | Let each guest check out separately from one order | Must (Nufar, not dot-voted, so it stayed) | Later (decision 06) | **In v1, in a minimal form:** pay for one guest's share on the one order. No split basket, no per-guest receipt | Decision 06 (reworked); not built yet |
| M4 | Guest tips each therapist separately, at order level | Must | Not in the plan | **In v1:** staff pick the therapist and $ or %, the tip is its own line on the order, any payment method settles it. Terminal version is Won't | Decision 05 (answered); built |
| M5 | Set payment type per offering | Must (on the Tips board) | — | Belongs to NAEX: Payment modes; not a Tips item | Flag to that project |
| S1 | Default tip prompts 15 / 18 / 20%, operators can change | Should | 18 / 20 / 22, fixed | 15 / 18 / 20 by default (built). Per-site presets: v1 if time | PRD |
| S2 | % or $ everywhere guests pay, pre-tax, custom or no tip | Should | v1 Must | v1 at the till (built). Exit-gate $ and the card reader stay as they are | Decision 02 unchanged |
| C1 | Payroll report: tips + service charge + commission | Could (moved from Should) | Later | Out of v1. Trigger: the 7 prospects confirm a minimal export covers them (Rachel) | PRD "Not in this build" |
| C2 | Tip after the visit (link / QR) | Could | Later | Out of v1 | PRD |
| C3 | Sign and tip digitally on the card terminal | Could | — | Out of v1 | PRD |
| C4 | Split one guest's charges across the group | Could | Won't | Out of v1 | PRD |
| C5 | Pre-fill checkout with a tip chosen at booking | Could | — | Out of v1 | PRD |
| W1 | Merge separate bookings so one guest pays for another | Won't | Later | Won't | PRD |
| W2 | Therapist and treatment name on the tip screen | Won't | — | Won't | PRD |
| W3 | Split a tip by who sold a retail product | Won't | — | Won't | PRD |
| W4 | Record cash tips in Trybe | Won't (moved from Could) | — | Won't | PRD |
| W5 | Record when a guest accepts a payment or cancellation policy | Won't (on the Tips board) | — | Belongs to NAEX: Payment modes | Flag to that project |

Not a Tips item: "Type a custom % on a service charge, not just a $ amount" was placed as a Must in
the meeting, but the card is about the **service charge** (it sat beside "Service charge off by
default"). It belongs to NAEX: Charge Types. Tips already takes a custom %.

## Answered by the meeting

- **Decision 05 (terminal tips):** answered. Per-therapist tipping on the terminal is Won't
  (Adyen-only stepped screens, inconsistent across Stripe and Gantner). Terminal tips stay
  order-level and split by the site's rule. A guest who wants to choose tips at the order.
- **Payroll report:** Could, not v1.
- **Service charge off by default** is a Charge Types Must. It matters to Tips because it is the
  reason guests tip at all at NA sites (the meeting's argument: tips pay therapists more than a
  service charge taxed as wages).

## Still open

1. Decision 06 in its new form: is "pay for one guest" on one order enough for the 7 sites that asked?
   Recommendation in the decision file; product to confirm.
2. Per-site tip presets (S1): v1 or straight after.
3. Is tip allocation a paid add-on (Ricky)? Not blocking.
