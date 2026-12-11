# NA Tips: PRD

Brief: `00-brief.md` · Reconciliation with the 9 Dec MoSCoW: `01-reconciliation.md` · Track: defined ·
Linear: https://linear.app/trybe/project/naex-tips-f9da14702663 (P-PMAX-484)
Status: Draft, revised 9 Dec 2026 after the MoSCoW meeting, for product sign-off. Slices are a first guess.

## Outcome

Every tip reaches the therapist who earned it, in the amount the guest meant, split the way the
operator chose. Guests in a group can each pay and tip their own therapist. Operators stop working
out splits by hand. Measures: CX tickets about tip splits, tips in the Unassigned line, staff
overrides per week (falling means the site's rule fits), share of tips given directly.

## Definitions (product decision)

Tips depends on these; their storage and settings belong to NAEX: Charge Types.

| Term | What it is | Who sets it | Where the money goes | In Tips? |
|---|---|---|---|---|
| **Tip** = **gratuity** | Voluntary. The guest chooses whether and how much. One thing with two names | Guest (staff key it in for them) | All to staff. Tip revenue centre, apart from the service charge | Yes: this is all Tips allocates |
| **Auto-gratuity ("autograt")** | Added automatically, so legally a **service charge** in the US, whatever it's called on the bill [V: legal] | Operator | As a service charge: may have a house share, paid as wages | No: a charge type |
| **Mandatory service charge** | Added automatically, operator-set % or amount | Operator | House share and staff share; wages, often taxable | No: a charge type |

Rules that follow:
1. Only voluntary amounts go through tip allocation. Anything automatic is a charge type, even if
   its label says "Gratuity" (Charge Types moves existing "gratuity"-labelled sites).
2. A tip is never pre-selected and always has a no-tip option.
3. Tips is already stored apart from the service charge (`Tip` entity, its own revenue centre), so
   Tips v1 needs nothing new from Charge Types. If Charge Types adds a third type, Tips is
   unaffected as long as that type is automatic.

## Decisions (recommended, for product sign-off)

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | How a shared tip splits | **The operator chooses in settings:** by service value (default) or evenly. Staff can change any single tip's split (custom). | MoSCoW Must; PMAX-30 (reworked) |
| 2 | What a % tip is worked out on | Items' price before tax and discounts, at the till, the exit gate and for a direct tip. The card reader keeps its own %. | Deck; PMAX-31 |
| 3 | Who can change a split, until when | Anyone who can take payments, on the order's day; after that, a new permission. Every change keeps who and when. | PMAX-32 |
| 4 | Tips on items with no therapist | An Unassigned line per site. | PMAX-33 |
| 5 | Card-reader tips | Order-level, split by the site's rule. Per-therapist on the terminal is **Won't**; guests tip a therapist at the order instead. | MoSCoW (answered); PMAX-34 |
| 6 | Per-guest checkout | **v1, minimal:** pay for one guest's share on the one order, recorded against the guest. No split basket, no per-guest receipt. | MoSCoW Must [E: 7 sites]; that the minimal form is enough is [H]; PMAX-21 (reworked), product to confirm |
| 7 | Default tip prompts | 15 / 18 / 20%, with custom % and $. Per-site presets if time (Should). | MoSCoW Should [E: workshop, 2 competitors] |

## Requirements

**Operator settings (Must)**
1. On Service charge and tips, the operator chooses how shared tips split: by service value
   (recommended, the default) or evenly, with an example of each. Who changed it is kept.

**Staff, at the till and on the order (Must)**
2. Staff can add a tip for the order or chosen items as a % (quick picks, default 15 / 18 / 20, plus
   custom) or as $, or record "no tip". Nothing is pre-selected.
3. A % tip shows its $ amount before it's saved, worked out on the pre-tax price of the items it's for.
4. **Tip one therapist:** staff pick a therapist on the order and a $ amount or a % of that
   therapist's services. The tip is added to the order as its own line, all of it for that therapist,
   and is paid like anything else on the order, by any payment method. No terminal changes.
5. When a tip is saved, the order shows how it splits per therapist, and how ("by service value",
   "evenly", "tipped directly", or "changed by Sam, 9 Dec 14:02").
6. Staff can change any tip's split in $ or %, as long as the parts add up to the tip. After the
   order's day this needs the new permission.

**Pay per guest (Must, decision 6)**
7. Staff pick a guest on a group order and see what that guest owes: their items, their share of
   shared items, their tips, less what's been paid for them. They take a payment for it with any
   method, and the payment is recorded against that guest.

**Exit gate (Should)**
8. An exit-gate tip for one guest splits across that guest's therapists by the site's rule.

**Reports**
9. The Tips report reads the stored split: a row per therapist per tip, an Unassigned row, the
   method, and who changed it and when.
10. Report totals equal the sum of its rows, refunds included.

**Off**
11. With the site's switch off, tips are split and reported exactly as today.

## Shape of the build

- **Modules:** `app/TipAllocation/` and `app/GuestPayments/` (pay per guest, its own switch).
- **TipAllocation:** Contracts `TipSplitter`, `TipAllocations`,
  `TipAllocationSettings`. `SiteTipSplitter` picks `ByValueTipSplitter` or `EvenTipSplitter` by the
  site's rule. `DirectTips` adds a tip for one therapist. `TipAllocationServiceProvider` binds them
  and listens for `TipAdded` / `TipRemoved`.
- **MySQL tables:**
  - `tip_allocations`: one row per therapist per tip (site, order, tip, item, practitioner or null
    for Unassigned, amount, currency, method `by_value` / `even` / `direct` / `override`, created_by).
    An override soft-deletes the old rows, which keeps the audit trail.
  - `tip_allocation_settings`: one row per site (split rule, updated_by). No row means by value.
  - `guest_payments`: one row per payment taken for a guest (site, order, guest, payment id
    unique, amount, created_by). The payment itself is untouched.
- **What stays in Mongo, and why.** The tip itself stays on the order (`baskets.tips`): its id
  drives revenue lines, refunds, the ledger and Elasticsearch, so moving it isn't cheap. The
  existing tip settings (terminal prompt, exit gate %s, tip wording) stay on `ServiceChargeSettings`,
  which they share with the service charge; moving that document is Charge Types' candidate move.
  Past tips don't need moving: a tip with no stored split is split by the site's rule when the report
  is read. So no existing tip data moves in v1.
- **GuestPayments:** contract `GuestPaymentLinks`, `GuestShares` (what each guest owes),
  `GuestPaymentsServiceProvider`. Read and link endpoints only; no payment code changes.
- **Hook points in existing shop files (all one or two lines):**
  - `OrderService::setTip` / `removeTip`: fire `TipAdded` / `TipRemoved`.
  - `TipItems::formatItems`: read stored splits through the contract when the switch is on.
  - `OrderTipController`: accept `percentage` and `declined` when the switch is on.
  - `bootstrap/providers.php`: register the two providers.
- **Hook points in existing app files:**
  - `OrderDetails/components/TipModal.tsx`: % choices, the split rows and the "Tip one therapist"
    option. In the build this becomes a slot that renders `TipSplit/` components, so the modal
    itself only gains the slot.
  - `Overview/components/PaymentsSection/PaymentsSection.tsx`: one `<PayForGuestButton />` next to
    Add payment.
  - `Settings/Orders/ServiceCharge/index.tsx`: one `<TipSplitRuleSetting />`.
  - New code lives in `OrderDetails/components/TipSplit/`, `OrderDetails/components/GuestPayments/`,
    `Settings/Orders/ServiceCharge/TipSplitRuleSetting.tsx`, `api/tip-split.ts`, `api/guest-payments.ts`,
    using the `src/ui/components` primitives. Each renders nothing when its endpoint 404s (switch off).
- **Switches:** site features `tip_allocation` and `guest_payments`, off by default. Off-path tests
  on the Tips report and on every new endpoint.

## Prototype status (draft PR trybeapp/trybe#3220, on top of #3182)

Built: requirements 1-7 and 9-11, behind the switches, with feature tests and a seeded demo
(`dev:seed:na-tips-demo`: a till order, a paid tipped order, and a two-guest order).
Not built: requirement 8 (exit gate per guest by the site's rule); pay per guest with the card
reader, saved card or pay by link (manual and custom payment types only); order-level service
charge and discounts in a guest's share; per-site tip presets; locales other than English.

## Work split: design and engineering (candidate slices, not issues)

**Design**
| # | Piece | Question to settle |
|---|---|---|
| D1 | Split rule setting on Service charge and tips | Wording of the two rules and their worked examples; where it sits on the page |
| D2 | Tips modal: % choices, "Tip one therapist", split rows | One modal or two steps? How staff see "for Peter" vs "for the order" |
| D3 | Change split editor | $ / % toggle, the "must add up" state, the after-the-day permission message |
| D4 | Pay for a guest | Where it lives (payments card, checkout overlay), how a guest's share reads, how "paid" shows |
| D5 | Tips report columns | Method, changed by / at, Unassigned row |

**Engineering**
| # | Piece | Depends on |
|---|---|---|
| E1 | Module skeletons, tables, switches, off-path tests | — |
| E2 | Split rule setting and splitters (by value, even), stored splits | E1 |
| E3 | Tips report reads stored splits | E2 |
| E4 | % tips at the till (15 / 18 / 20, custom, no tip) | E1, D2 |
| E5 | Tip one therapist endpoint and modal option | E2, D2 |
| E6 | Change split with audit and permission | E2, D3 |
| E7 | Guest shares and guest payments, every payment method | E1, D4 |
| E8 | Exit gate per guest by the site's rule | E2 |
| E9 | Translations for every base locale; settings finder catalogue | each UI slice |

## Slices (first guess, for shaping after sign-off)

| # | Slice | Delivers | Video |
|---|---|---|---|
| 1 | Module skeleton and switch | Contracts, tables, provider, events; nothing changes with the switch off | — |
| 2 | Split rule setting, stored splits | Operator picks by value or even; each new tip stored per therapist | "Choose how tips split" |
| 3 | Report reads the split | Rows per therapist, Unassigned, method, totals equal rows | "Where each tip went" |
| 4 | % tips at the till | Quick picks 15 / 18 / 20, custom, no-tip, on the pre-tax price | "Staff add an 18% tip" |
| 5 | Tip one therapist | Pick a therapist, $ or %, its own line on the order | "A guest tips Peter, not Rachel" |
| 6 | Override with audit | Change a split in $ or %, permission after the day | "Fixing a split" |
| 7 | Pay per guest | Guest's share at the till, payment recorded against the guest | "Two guests pay separately" |
| 8 | Exit gate per guest | Each guest's tip split across their therapists by the rule | — |

Appetite: about three weeks of AI-assisted work with slice 7; about two without it.

## Not in this build

| Item | MoSCoW | Why / trigger to start it |
|---|---|---|
| Payroll report: tips + service charge + commission | Could | Reports grow ("with VAT", "gross"). Trigger: the 7 prospects confirm a minimal export covers them (Rachel) |
| Tip after the visit (link / QR) | Could | No operator request. Trigger: a prepaid / bathhouse site asks |
| Sign and tip digitally on the card terminal | Could | Adyen-only and touchscreen-only; would need doing per provider |
| Split one guest's charges across the group | Could | Weak evidence, no operator request |
| Pre-fill checkout with a tip chosen at booking | Could | No operator request |
| Per-guest receipts and order status | — | Basket remodel. Trigger: operators ask once pay-per-guest is live |
| Sending tip options to the card reader | — | Adyen answer (Dan) |
| Tip-only order (ID-8690) | — | Support volume |

## Won't

| Item | Why |
|---|---|
| Per-therapist tipping on the card terminal | Adyen-only stepped screens and more taps; inconsistent across Stripe and Gantner. Tip one therapist at the order instead |
| Therapist and treatment names on the tip screen | Not supported natively by Adyen; would only work on one provider |
| Merge separate bookings so one guest pays for another | Everything hangs off one basket; merging means remodelling it. Happens only sometimes to hardly ever. Workaround: pay each booking separately |
| Split a tip by who sold a retail product | It's commission, not a tip (5 of 6 of the NA team) |
| Record cash tips in Trybe | No operator request, no liability benefit, therapists report cash tips themselves. A manual tip paid with cash already works, if needed |
| Pooling rules engine, direct payouts, one item split across payers | Deck Won'ts, unchanged |

Not Tips items on the Tips board: "Set payment type per offering" and "Record when a guest accepts a
policy" belong to NAEX: Payment modes; "Type a custom % on a service charge" and "Service charge off
by default" belong to NAEX: Charge Types.

## Signals

Tips by entry point and as % vs $; share of tips given directly; split rule per site; overrides per
site per week; Unassigned amount per site; payments taken per guest; CX tickets about tips.
