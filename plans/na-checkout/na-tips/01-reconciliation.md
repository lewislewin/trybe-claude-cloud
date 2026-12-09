# NA Tips: reconciliation with the 9 Dec MoSCoW meeting

Sources: Granola "US Expansion MOSCOW" (9 Dec 2026; Rachel, Nufar, Mai, Lewis), its transcript, and
the shared-screen screenshots of the Miro board's **Tips & Bill splitting** section (Must 5,
Should 2, Could 5, Won't 5, Questions 0). Compared with yesterday's brief, PRD, decisions 01-06,
and the prototype (`prototype/na-tips`, trybeapp/trybe#3182).

Linear wasn't readable from this session (the Linear connector needs signing in), so Linear issues
are covered through the decision files, which mirror PMAX-21 and PMAX-30 to PMAX-34.

Tags: [E] evidence, [H] hypothesis, [V] needs verifying.

## 1. Every Tips sticky

| # | Sticky | Lane | Where it stood (PRD / decisions / prototype) | Status | What changes |
|---|---|---|---|---|---|
| M1 | Decide definitions and labels for tip, gratuity, autograt and service charge | Must | Not a Tips item; Charge Types owned service charge | Missing | PRD "Definitions": tip = gratuity, voluntary; autograt is legally a service charge; mandatory service charge. Only voluntary tips go through tip allocation. Storage stays in Charge Types. The Miro arrow to the first Charge Types Must records that this gates how many charge types are stored |
| M2 | Choose how a shared tip is split between therapists in settings ("evenly or by the price of each service, defaulting to by price") | Must | Decision 01: fixed by value + staff override. Prototype: by value only | Conflicts | Decision 01 reworked: site setting, **by value (default)** or **even**; "custom" = staff override per tip. Built |
| M3 | Let each guest check out separately from one order | Must (Nufar: Must; not dot-voted, so it stayed) | Decision 06: later | Conflicts | Decision 06 reworked: **v1, minimal**: pay for one guest's share on one order, payment recorded against the guest; no basket split, no per-guest receipt. Built (manual / custom payment types) |
| M4 | Let a guest tip each therapist separately ("excluding tip on terminal; split tip only via order") | Must (added in the meeting) | Not in the plan. Decision 05 recommended order-level terminal tips | Missing | New requirement: **tip one therapist** at the order, $ or %, its own line, any payment method. Built. Decision 05 answered |
| M5 | Set payment type for each offering, not per site | Must (placed in the Tips lane) | Not a Tips item | Out of scope | Belongs to NAEX: Payment modes. Flagged to the coordinator |
| S1 | Default tip prompts to 15 / 18 / 20%; operators can change them | Should | PRD: 18 / 20 / 22 quick picks, fixed | Conflicts | Default changed to 15 / 18 / 20 (built). Per-site presets: v1 if time |
| S2 | Let guests tip in % or $ everywhere they pay; pre-tax; custom or no tip | Should | PRD: Must, at the till; decision 02 pre-tax | Covered (lane differs) | Stays in v1 at the till (built) and for direct tips. Exit-gate $ and the card reader unchanged |
| C1 | One payroll report with tips, service charge and commission, with an audit trail | Could (moved from Should) | PRD: later | Covered | Out of v1. Trigger: the 7 prospects confirm a minimal export covers them (Rachel) |
| C2 | Let guests tip after their visit, by link or QR code | Could | PRD: later | Covered | Out of v1. Trigger: a prepaid or bathhouse site asks |
| C3 | Let guests sign and tip digitally on the card terminal as well as on paper | Could | Not in the plan | Missing | Out of v1. Reason: touchscreen only, per provider |
| C4 | Split one guest's charges between the rest of the group | Could | Not in the plan | Missing | Out of v1. Weak evidence |
| C5 | Pre-fill checkout with a tip chosen at booking | Could | Not in the plan | Missing | Out of v1. No operator request |
| W1 | Merge separate bookings so one guest can pay for another | Won't (moved from Could) | PRD: later | Conflicts | Won't. Basket model. Workaround: pay each booking separately |
| W2 | Show the treatment and therapist on the tip screen | Won't | Not in the plan | Missing | Won't. Terminal-only, Adyen doesn't support it natively |
| W3 | Split a tip by who sold a retail product | Won't | Not in the plan | Missing | Won't. It's commission (5 of 6 of the NA team) |
| W4 | Cash tips are recorded in Trybe | Won't (moved from Could) | Not in the plan | Missing | Won't. No operator request, no liability benefit; manual tip + cash payment already works |
| W5 | Record when a guest accepts a payment or cancellation policy | Won't (placed in the Tips lane) | Not a Tips item | Out of scope | Belongs to NAEX: Payment modes |

Not on the Tips board but discussed:
- "Type a custom % on a service charge, not just a $ amount" and "Service charge off by default"
  were placed as Musts in the **Service charge** section. Not Tips items. Tips already takes a custom %.

## 2. Decisions

| Decision | Status | Answer |
|---|---|---|
| 01 How a shared tip splits (PMAX-30) | Answered by the meeting, reworked | Operator chooses in settings. Recommend default by value (the card says so) |
| 02 What a % tip is worked out on (PMAX-31) | Still open, unchanged; consistent with S2 ("pre-tax") | Recommend: price before tax and discounts |
| 03 Who can change a split, until when (PMAX-32) | Still open | Recommend: payment-takers on the order's day, a permission after |
| 04 Tips on items with no therapist (PMAX-33) | Still open | Recommend: an Unassigned line per site |
| 05 Card-terminal tips (PMAX-34) | Answered by the meeting | Terminal tips stay order-level; per-therapist on the terminal is Won't; guests tip a therapist at the order |
| 06 Per-guest checkout (PMAX-21) | Reopened by the meeting (Must) | Recommend the minimal form for v1; product to confirm it covers the 7 sites |

## 3. Open questions for Rachel / Nufar

| # | Question | Recommendation |
|---|---|---|
| 1 | Does "pay for one guest on one order" meet the per-guest checkout Must, or do the 7 sites need a receipt per guest? | Ship the minimal form; add per-guest receipts only if operators ask once it's live |
| 2 | Default split rule: by service value? | Yes. The card says "defaulting to by price"; it matches how guests think of a % tip |
| 3 | Is "custom" a third site-wide rule, or the per-tip override? | The per-tip override. A site-wide custom rule is a pooling engine (deck Won't) |
| 4 | Per-site tip presets (S1): v1 or straight after? | v1 if the before-Christmas window allows; the default 15 / 18 / 20 ships either way |
| 5 | Should a tip to one therapist ask which guest it's from when the therapist treated several guests? | No for v1: it follows the therapist's items; staff can change it with the override |
| 6 | Card-reader, saved-card and pay-by-link payments for one guest | In the build, yes; the prototype shows manual and custom payment types only |

## 4. Cross-project points

- **Charge Types:** M1's definitions gate how many charge types are stored; Tips needs nothing stored
  from Charge Types in v1. "Custom % on a service charge" and "service charge off by default" are theirs.
- **Payment modes:** M5 (payment type per offering) and W5 (policy acceptance) sat on the Tips board.
  Pay-per-guest touches the payment screens they're also changing.
- **Payroll report (Could)** combines tips and service charge; it would read `tip_allocations`.
