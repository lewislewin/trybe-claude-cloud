# NA guest checkout: three staged projects

Source: "2027 Q1 discovery: NA guest checkout: tips, deposits & service charge" (product working
doc, 5 Nov 2026, 36 slides). Ask Lewis for the PDF and put it in each project's `sources/`.
Customer names and figures from the deck stay in Linear, not here.

Run each with the `staged-project` skill. Slugs and the scaffold:

```bash
bash ~/.claude/skills/staged-project/scaffold.sh na-tips "NA Tips"
bash ~/.claude/skills/staged-project/scaffold.sh na-payment-modes "NA payment modes"
bash ~/.claude/skills/staged-project/scaffold.sh na-charge-types "NA charge types"
```

Put the deck's Part 0 (guest money journey, regulation, defaults and guardrails, the appendix's
responsibility copy) in `/home/user/trybe/.scratch/na-checkout/00-shared.md` and link it from each
brief, so it's written once.

## Build shape (all three)

Per "New work in shop" in `~/.claude/CLAUDE.md`. Each project is a module in shop with its own
contracts, provider and MySQL tables, off until a site setting turns it on:

- **NA Tips** (`app/TipAllocation/`): tip allocations per therapist in MySQL (tip id, basket item,
  practitioner, amount, how it was split, overrides with who and when). Hook into
  `BasketTipService` where a tip is recorded. Candidate move if cheap: whatever per-guest tip
  data the July 2026 work added, if it's small and only tips use it.
- **NA payment modes** (`app/PaymentModes/`): payment mode per offering, deposit rules, policy
  acceptances (timestamp, policy text version, card reference) in MySQL. Hook into where the
  shop decides prepay vs authorise today. The ledger stays as it is in v1.
- **NA charge types** (`app/ChargeTypes/`): charge type definitions (type, label, tax treatment,
  distribution) in MySQL, replacing reads of `ServiceChargeSettings` behind a contract. Candidate
  move: `ServiceChargeSettings` itself, if it's per-site config with few readers, since the new
  types are its replacement.

## Tracks (staged-project `defined.md`)

- **NA Tips:** defined. The deck decided the defaults; the code change is known.
- **NA payment modes:** v1 defined; stage 2 (automatic fees) staged, as it depends on Adyen and the no-show guards.
- **NA charge types:** staged. Legal questions, moving existing sites and all-in pricing are real unknowns.

## Order

- Build **NA Tips** and **NA payment modes** first: they're the deck's Wave 1 (stop churn at live NA
  sites) and neither needs the new charge types, since tips are already stored apart from the
  service charge (`app/Entities/Tip.php`, `app/Basket/BasketTipService.php`).
- Start **NA charge types**' decision tickets and legal questions now; they have the longest lead
  time. Build it third (deck Wave 2).
- One ticket gates all three: the Q1-Q2 capacity decision (discovery only, or discovery plus a
  Wave 1 build).
- Appetites are guesses to size with Dan (payments and ledger): tips ~2 weeks, payment modes ~3
  (depends on Adyen), charge types ~3-4 plus moving existing sites.

## 1. NA Tips: every tip reaches the right therapist (deck Part 1)

**v1:** an order's tip splits across therapists by service value, with a $ / % override; % and $
tips at every entry point (POS gets %), on the pre-tax price, with custom and no-tip.
**Later:** per-guest checkout in a multi-guest order; post-visit tip link / QR; tips-by-staff
payroll export with an audit trail; merge separately booked guests. **Won't:** one item split
across payers, pooling rules engine, direct payouts.

Decision tickets to draft:
1. Split by value as the default, or an operator choice of value / even?
2. Four hands and add-ons: how does a tip split when two therapists serve one guest?
3. Who can change a tip after close, and is there a payroll cut-off?
4. Prepaid bookings: is a % tip worked out on the service price, pre-tax?
5. Per-guest checkout: v1 or stage 2?

Engineering facts to find first (yourself, in the code): how the split is calculated today (the
deck says customers got different answers in Oct 2026); what "tips per item / per guest" (Jul
2026) covers; TRY-13673 and TRY-14337; ID-8607 (% in POS), ID-8695 (per-practitioner), ID-8575
(per-guest checkout), ID-8690 (tip-only order).
Commercial, not blocking: is allocation a paid add-on (Ricky's proposal)?
Baseline before build: manual tip reallocations at live NA sites.
Signals: tips by therapist with how they were split, overrides made, tip rate at prepaid venues.

Code starting points (unreviewed): `app/Basket/BasketTipService.php`, `app/Entities/Tip.php`,
`app/Payments/TipRefundAllocations.php`, `app/Reports/TipItems.php`,
`app/Payments/AdyenTerminalPaymentService.php` (terminal tip prompt),
`app/Entities/ExitGratuityOfferingSettings.php` (exit gate).

Videos: staff add a 20% tip in POS on a two-therapist booking and it splits by value; staff
override the split; the tips report shows each therapist's share; operator settings.

## 2. NA payment modes: deposits, card guarantees and cancellation fees (deck Part 2)

**v1:** payment mode set per offering (full prepay, deposit % or fixed, card guarantee, pay on the
day) by the operator, replacing the site-wide ID-8609 tech-ticket switch; card guarantee by $0
verification with click-to-accept policy and a timestamp; deposits applied to the bill.
**Stage 2:** automatic tiered late-cancel and no-show fees (ID-8768, ID-8806). **Later:** group
deposits and windows, cancel-to-credit, peak-time payment rules. **Won't:** auth holds for future
dates, surcharging.

Decision tickets to draft:
1. A basket with mixed modes (prepaid sauna + guaranteed massage): what's charged at booking?
2. Card on file: saved to the client profile or only the order?
3. The ID-8609 site switch: retire it or keep it as the site default?
4. Deposits in the ledger and deposits-held report when modes vary by offering.
5. Group bookings: same mode as single bookings in v1, or out?

Blocking engineering questions (owner Dan, plus Adyen): is today's card authorisation a true bank
hold or a stored card; can we do $0 verification; does Adyen allow the no-show transaction type
for spas; what breaks in reporting and the ledger if mode varies by offering. Canada: Interac debit
when a card must be on file.
Prototype note: $0 verification will likely need a stubbed Adyen response in the dev stack; say
so in the pitch. Also check `app/Payments/FreedomPay/FreedomPayCardVerificationService.php` for an
existing verification shape.
Signals: fees collected vs leaked, tech tickets to switch payment mode, dispute rate on fees,
no-show rate before and after.

Code starting points (unreviewed): `app/Basket/OrderService.php`, `app/Basket/BasketService.php`,
`app/Models/Payment.php`, `app/Entities/DepositExposure.php`, `app/Enums/DepositRevenueCentres.php`,
`app/Jobs/GenerateBasketLedgerLines.php`, `app/Entities/ShopFeatures.php`.

Videos: an operator sets the massage to card guarantee and the sauna to prepay; a guest books
both online, sees the policy and accepts; staff check out with the deposit taken off.

## 3. NA charge types: service charge and gratuity as separate types (deck Part 3)

**v1 (final, after the MoSCoW meeting of 9 Dec 2026):** a mandatory service charge type per site, off by
default; the label set apart from the type (autograt is a label, the tip stays a `Tip`); online with the same
total as the spa (added at checkout); the therapist / house split in the Service charge report; operator wording
for guests; each treatment's own rate inside a package; a custom % in the staff modal. See
`na-charge-types/prd.md` and `01-reconciliation.md`.
**Later:** all-in prices (legal trigger); the operator fee and several charges per order; couples services;
presets by operating model; fixed-amount charge types; the combined payroll report (NA Tips Could).
**Won't:** a legal compliance engine.

Decision tickets to draft:
1. Existing sites using the "gratuity" rename (TRY-9061, TRY-8953, TRY-11494, TRY-12119): which
   type does each move to? Riskiest: it changes their tax and payroll.
2. Service charge base: net or gross, before or after discount?
3. Does the service charge apply to no-show and late-cancel fees?
4. Couples services and package items: v1 or later?
5. Presets by operating model: v1 or later?

Legal (long lead time, start now): NY wage order, WA RCW 49.46.160 and HI §481B-14 on hotel-spa
treatments; FTC fee rule on spa + stay packages and who carries liability; DC and CT junk-fee laws.
The pitch can rest on the deck's decided rule (operators own the legal calls, Trybe owns the
guardrails); legal shapes the settings banner and preset wording.
Engineering: reproduce and ticket the "two different numbers" bug (online vs in-spa totals).
Signals: online vs in-spa mismatches, service charge reporting errors, service-charge CX tickets.

Code starting points (unreviewed): `app/Models/ServiceChargeSettings.php`,
`app/Entities/ServiceChargeOfferingSettings.php`, `app/Entities/OrderAdditionalAmount.php`,
`app/Basket/Traits/UpdatesBasketTotals.php`, `app/Basket/RevenueCalculator.php`,
`app/Reports/ServiceChargeItems.php`, `app/Enums/SystemRevenueCentres.php`.

Videos: the operator labels a mandatory charge "Gratuity" and the preview shows what the guest sees
and what each therapist gets; a guest sees the same total online as in the spa; the payroll report
shows a 19 / 3 therapist / house split.

## Lewis's job, per project

1. Confirm the split and the v1 candidate after Explore.
2. Answer the decision tickets (or get product to); chase the named owners for engineering, legal
   and commercial questions.
3. Steer the prototype when the build turns up something the plan missed.
4. Watch and approve the videos.
5. Approve the options map and stage pitch, then hand the pitch to product.
