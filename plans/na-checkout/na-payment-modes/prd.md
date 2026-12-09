# NA payment modes: PRD (v1, final draft after MoSCoW)

Brief: `00-brief.md` · Reconciliation with the meeting: `01-reconciliation.md` · Track: v1 defined, later stages staged · Linear: https://linear.app/trybe/project/naex-payment-modes-6b4bffa5688d (P-PMAX-485)
Status: Draft for product sign-off. It follows the MoSCoW meeting of 9 Dec 2026 (Rachel, Nufar, Mai, Lewis). Slices are a first guess; they are cut properly after sign-off.
Priority: third of the three NA checkout projects. The meeting made it "contingent on time and a quick partial-deposit approach", so v1 is only the Musts and Shoulds, built as small as they allow.

## Outcome

Guests can pay part of the price when they book, and it comes off the bill on the day. Operators choose how each offering is paid for, and the site's default, without a tech ticket. Large groups pay a deposit by default.
Measures: bookings by mode, deposits taken, tech tickets to switch mode → 0, group bookings with a deposit.

## What changed since yesterday's draft

| | Yesterday | Now | Why |
|---|---|---|---|
| Mode per offering | In v1 | **In v1: Must** | "Set payment type for each offering, not per site" is a Must in the board's Tips lane: 4 sites, ID-8609, a partial churn [E] |
| Partial deposits | In v1 | **In v1: Must** | 4 sites asked; workshops say 50% is usual [E] |
| Deposit off the bill | In v1, "already true" | **In v1: Must, no build** | The sticky itself: money paid up front already counts against the total [E]; checked in the dev stack |
| Group deposit | Later | **In v1: Should** | Moved up in the meeting: protects capacity for large parties; "on by default, the operator can turn it off" |
| Site default mode, self-serve | In v1 | **In v1: Should** | "Default payment mode by segment": an operator UI and an API instead of tech tickets, defaulting to today's behaviour |
| Card guarantee | In v1 | **In v1** (inside the Should above) | It's today's $0 card save, already used by sites on the switch; no new Adyen work |
| Click-to-accept policy, stored | In v1 | **Out: Won't (Q4)** | On the board's Won't lane: weak evidence, no operator asked |
| Tiered late-cancel / no-show fees | Stage 2 | **Stage 2, first after v1** (board says Should; open question 1) | Not quick: depends on Adyen and on relaxing three guards |
| Pre-fill cancellation terms | Not planned | **Later: Could** | One operator; needs discovery |
| Peak-time payment rules | Later | **Won't** | Complexity for little impact; not NA-specific |

## Decisions (recommended, for product sign-off)

| # | Question | Answer | Status / source |
|---|---|---|---|
| 1 | Where the mode is set | Per offering, falling back to a site default. The operator sets the default in Trybe Pay settings or through `PUT payment-modes/default`. With none set it is today's behaviour (the site's card authorisation switch: pay in full unless switched), so nothing changes. ID-8609 folded in. | **Answered** in the meeting. PMAX-35 |
| 2 | Mixed basket | Each item pays its own share; vouchers and memberships are paid in full on their own line. | Open, not discussed. PMAX-22 (recommend as is) |
| 3 | What a card guarantee covers | As today: the card is saved for $0 (Adyen is sent 0) and staff can charge up to the item's price. New copy only. | Open: Dan to confirm guarantee-only orders don't break reports [V]. PMAX-36 |
| 4 | Cancelling an order with a deposit | Staff only in v1; the guest is told "to cancel, call us". Refund inside the window goes with stage 2 fees. | Still needed: deposits now switch off self-cancel for those orders. PMAX-37 |
| 5 | Policy acceptance | Not in v1. Checkout shows each item's "now and later" in Trybe's wording, with the site's terms as today. | **Obsolete for v1**: Won't on the board. PMAX-38. Reopens with fees |
| 6 | Group deposit | On by default for sites with payment modes: 5 or more guests pay at least 50% of each booked item. The operator can change it or turn it off. Online bookings only. | **New**, open questions 2-4 |
| 7 | How the deposit is recorded | No ledger change. A payment before the visit is already a Deposit ledger line, redeemed when revenue is recognised. Seen in the dev stack: a $45 deposit shows as Deposit on the order's ledger. | Dan to confirm Deposits Held returns to zero when the rest is paid on the day [V] |

## Requirements

**Operator (staff app)**
1. Trybe Pay settings show the site's default payment mode: full prepay, deposit (% or fixed), card guarantee or pay on the day. Until it is set, it shows what the card authorisation switch gives and says so.
2. Each appointment and session type has a Payment tab (area booking types in the build, same component): "Use site default (…)" or a mode of its own. A new deposit is prefilled at 50%.
3. Trybe Pay settings show the group deposit: on or off, group size (guests or more), deposit %. It is prefilled on, 5, 50% and marked as Trybe's suggested default.
4. Changes to a site default or an offering's mode are recorded with who and when, and shown under the setting.
5. The same settings can be read and set through the API: `GET/PUT shop/sites/{site}/payment-modes/default`, `…/offerings/{type}/{id}`, `…/group-deposit`.

**Guest (online shop)**
6. Checkout shows, per item, its mode, what's charged now and what's due later, and the total now and later.
7. A deposit takes its % or fixed amount now (a fixed deposit never exceeds the price); a guarantee saves the card and charges nothing now; pay on the day takes nothing.
8. A basket for at least the group size pays at least the group deposit % on each booked item. An item already asking for more keeps its own mode. A guaranteed item keeps the card saved for the rest. Checkout says the group rule applied.
9. When a basket pays something now and also saves a card, the copy says the card guarantees what's due later, not "nothing is charged".

**Staff (order)**
10. The order shows each item's mode, what it paid at booking, what's due, and the card saved, so staff take only the rest. The deposit already counts as paid, so "Pay" asks only for the rest.

**Off**
11. With the site's `payment_modes` flag off, what a basket asks the guest to pay is exactly as today, including the site-wide authorise switch, and the group deposit is ignored. Staff-made baskets are never changed.

## Shape of the build

**Module** `app/PaymentModes/`, provider `App\Providers\PaymentModesServiceProvider` (registered in `bootstrap/providers.php`). No facade: two call sites.
- `Contracts/PaymentModes`: site default and offering modes (`EloquentPaymentModes`).
- `Contracts/GroupDeposits`: the site's group deposit (`EloquentGroupDeposits`).
- `Contracts/PaymentModeBookings`: what each item was booked under (`EloquentPaymentModeBookings`).
- `BasketSplitter`: works out pay-now and card-saved per item. `GuestCount`: the largest of named basket guests, a session's quantity, or an area booking's guest count. `Checkout\CheckoutSummary`: the guest's "now and later" copy, and recording the bookings.
- Data: `PaymentModeRule`, `GroupDepositRule`, `ItemShare`, `BasketSplit`; enums `PaymentMode`, `DepositType`, `OfferingKind`.

**MySQL tables** (all new, UUIDs; Mongo ids as indexed string columns)

| Table | Holds | Keys |
|---|---|---|
| `payment_modes` | Site default (offering null) or one offering's mode, deposit type and value | unique (site_id, offering_type, offering_id); index offering_id |
| `payment_mode_changes` | Audit: before, after, who, when | FK payment_mode_id → payment_modes (null on delete); index (site, offering, changed_at) |
| `payment_mode_group_deposits` | One row per site: enabled, min_guests, deposit_percent | unique site_id |
| `payment_mode_bookings` | Per basket item: mode, deposit, cost, pay_now, card_saved, group_deposit | unique (basket_id, basket_item_id); index (site_id, mode) |

**Mongo to MySQL.**
- Moving: nothing.
- Not moving: the site's card authorisation switch, `payment_settings.auth_customer_payments` on the Mongo site. It's read through `PaymentModes::siteDefault()` as the fallback until the site saves its own default. It's a single field read in several places and admin-only today, so moving it gains nothing.
- The setting it effectively becomes, the site default, is new and in MySQL.
- Baskets, items, payments and offerings stay in Mongo.

**Hook points in existing shop code (4)**

| File | Hook |
|---|---|
| `app/Basket/BasketPaymentService.php` | `updateSubmitPaymentAmount()`: one `elseif ($this->shouldUsePaymentModes())` branch that takes pay-now and card-saved from `BasketSplitter` |
| `app/Basket/InternalBasketPaymentService.php` | Overrides `shouldUsePaymentModes()` to false: staff baskets unchanged |
| `app/Http/Controllers/Frontend/CheckoutController.php` | `store()`: one line, `CheckoutSummary::record()` |
| `resources/views/shop/checkout/show.blade.php` | Includes the payment-modes partial; hides the old auth notice when it shows |

Also `bootstrap/providers.php` (register), and a one-word docblock fix on `Basket::getSubmitAuthAmountAttribute()`. Routes, the view composer and bindings are all in the provider.

**Hook points in the staff app (4)**: new code in `src/components/PaymentModes/`, `src/api/payment-modes.ts` and `screens/OrderDetails/.../PaymentModesSection/`:

| File | Hook |
|---|---|
| `screens/Settings/Site/Integrations/Payments/index.tsx` | Renders `<SitePaymentModeBlock />` (site default plus group deposit) |
| `screens/Settings/Offerings/AppointmentTypes/Edit.tsx`, `SessionTypes/Edit.tsx` | A "Payment" tab and route, shown when the flag is on |
| `screens/OrderDetails/components/Overview/Overview.tsx` | Renders `<PaymentModesSection />` |

These use the `src/ui/components` primitives (`RadioGroup`, `Input`, `Toggle`, `Button`, `Badge`, `SettingInputBlock`).

**Switch.** The site feature flag `payment_modes`, off by default. With it off, `updateSubmitPaymentAmount()` runs exactly as today. In the build, first add the missing test for today's site-wide authorise branch, then the off-path tests (the prototype has them).

**Settings finder.** Catalogue sections `integration-trybe-pay#default-payment-mode` and `#group-deposit`, and `#payment-mode` on appointment and session types, each with eval questions.

## Prototype

Draft PR #3223 (branch `claude/na-payment-modes-final`), on top of #3184. Not for merging. Demo data: `./bin/dev artisan shop dev:seed:na-payment-modes-demo` on New York Highline Spa (USD, New York time, tax-exclusive). With `PAYMENT_MODES_ADYEN_STUB=true`, a local stand-in answers Adyen.
Left out: area bookings with a group size in the guest shop (counted, not demoed); the order card doesn't refresh after a staff payment (reload shows it); reports by mode.

## Slices (first guess, for shaping after sign-off)

Split as the meeting asked: what needs design, and what is engineering only.

| # | Slice | Design | Engineering | Tests | Video |
|---|---|---|---|---|---|
| 1 | Module skeleton and switch | — | Contracts, tables, provider, the flag; a test for today's authorise branch and the off path | Off-path tests on `BasketPaymentService` | — |
| 2 | Site default, self-serve (Should) | Default payment mode block in Trybe Pay settings; how the inherited switch is explained | Settings API, audit, fallback to the switch | Settings API tests; app tests | 1 |
| 3 | Per-offering mode and partial deposit (Musts) | Payment tab on offering settings; deposit % / fixed input | Splitter per item; offering API | Feature tests per mode with worked amounts | 1 |
| 4 | Guest checkout copy (Must) | "When you pay" section: per item now/later, totals, guarantee copy | Checkout summary partial; bookings recorded | Checkout feature tests | 2 |
| 5 | Deposit off the bill, staff view (Must) | Payment modes card on the order | Order endpoint; card refetch after payment | App tests; Dan's ledger check | 3 |
| 6 | Group deposit (Should) | Group deposit block; checkout note | `GroupDeposits`, `GuestCount`, splitter rule | Feature tests with thresholds and modes | 4, 1 |
| 7 | Mixed baskets | — | Vouchers and memberships on their own line (decision 2) | Feature tests with vouchers | — |

Design questions to settle: with Tips' per-guest checkout (trybeapp/trybe#3220), how a guest's own deposit shows when staff pay that guest's share; where the payment tab sits for area booking types; whether the group rule needs its own line on the order card or just the badge; the wording that tells guests online cancellation isn't available after a deposit (decision 4).

## Not in this build

| Item | MoSCoW | Trigger to start it |
|---|---|---|
| Automatic tiered late-cancel and no-show fees (ID-8768, ID-8806) | Should on the board (open question 1) | v1 live; a baseline of cancellations and no-shows per mode; Adyen confirms the no-show transaction type (Dan) |
| Guest self-cancel with a deposit, refund inside the window | — (decision 4) | With fees |
| Policy acceptance stored, per-mode policy text | Won't (Q4) | With fees, where consent to a fee policy matters |
| Pre-fill cancellation terms (site default copied to offerings) | Could | More operators ask, or fees need a written policy |
| Cancel to account credit | Could | Operators ask |
| Longer cancellation window for groups | Could | Operators ask, or with fees |
| Group deposit on staff-made bookings | — | Operators ask |
| Presets by segment, or a default set at onboarding from the address | — | Onboarding asks; the mode signal shows segments cluster |
| Peak-time payment rules | Won't | — (dropped: not NA-specific, complexity for little impact) |
| Auth holds for future dates, surcharging | Won't (deck) | — |

## Signals

Mode per offering and changes over time (`payment_mode_changes`); bookings by mode, deposits taken and group deposits (`payment_mode_bookings`); guarantees saved and later charged; cancellations and no-shows per mode (the baseline for fees); tech tickets to switch mode.

## Videos

1. Operator sets the site default, sees the group deposit, sets the facial to a 50% deposit and the sauna to prepay (1½ min)
2. Guest books a facial and pays a 50% deposit online (1 min)
3. Staff check the guest out: the deposit is already off the bill (1 min)
4. A group of six books massages and pays the 50% group deposit (1½ min)
