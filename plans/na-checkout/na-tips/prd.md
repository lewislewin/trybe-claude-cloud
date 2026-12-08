# NA Tips: PRD

Brief: `00-brief.md` · Track: defined · Linear: https://linear.app/trybe/project/na-tips-f9da14702663 (P-PMAX-484)
Status: Draft, for product sign-off and design discussion. Slices are a first guess; they are cut properly after sign-off (shaping).

## Outcome

Every tip reaches the therapist who earned it, in the amount the guest meant. Operators stop working out
splits by hand and stop fielding "where did my tip go" questions. Measures: CX tickets about tip splits, tips
in the Unassigned line, staff overrides per week (a falling number means the default is right).

## Decisions (recommended, for product sign-off)

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | How an order-level tip splits | By the value of each therapist's services on the order. Two therapists on one item share that item's part evenly. | Deck defaults ("tips split by service value"); PMAX-30 |
| 2 | What a % tip is worked out on | The items' price before tax and discounts, at the till and the exit gate. The card reader keeps its own % in v1 (Trybe can't send it options yet). | Deck defaults and regulatory point 7 (Quebec); PMAX-31 |
| 3 | Who can change a split, until when | Anyone who can take payments, on the order's day. After that, a new permission. Every change keeps who and when. | Deck Should item (audit trail); PMAX-32 |
| 4 | Tips on items with no therapist | An "Unassigned" line in the Tips report per site. | Deck regulatory point 4 (tips belong to staff); PMAX-33 |
| 5 | Card-reader tips | Split across the whole order by value. The payment doesn't record its items, so per-guest attribution waits for per-guest checkout. | Checked in code; PMAX-34 |
| 6 | Tips are separate from the service charge | Yes: no change to the service charge here. | Deck decision log |

Open decision ticket: [PMAX-21](https://linear.app/trybe/issue/PMAX-21) per-guest checkout, v1 or later. The deck lists ID-8575 as a Must; the
recommendation is later. Slices 1-5 don't depend on it.

## Requirements

**Staff (till and order page)**
1. Staff can add a tip as a % (quick picks 18 / 20 / 22 from the site's settings, plus custom) or as $, and can record "no tip". None is pre-selected.
2. A % tip shows its $ amount before it's saved, worked out on the pre-tax price of the tippable items.
3. When a tip is saved, the order shows how it splits per therapist.
4. Staff can change the split per therapist in $ or %, as long as the parts add up to the tip. After the order's day, this needs the new permission.

**Exit gate**
5. An exit-gate tip for one guest splits across that guest's therapists by value; a lead-booker tip splits across the order's.

**Reports**
6. The Tips report reads the stored split: one row per therapist per tip, plus an Unassigned row, with "changed by" and "changed at" where a split was overridden.
7. Report totals equal the sum of its rows, refunds included.

**Off**
8. With the site's switch off, tips are split and reported exactly as today.

## Shape of the build

- **Module:** `app/TipAllocation/`: contracts `TipSplitter` (tip + order → parts) and `TipAllocations` (store, replace, read); `ByValueTipSplitter`, `EloquentTipAllocations`; `TipAllocationServiceProvider` binds them and listens for `TipAdded` / `TipRemoved`. No facade.
- **MySQL table:** `tip_allocations`: uuid id, site_id, basket_id, tip_id, basket_item_id (nullable), practitioner_id (nullable = Unassigned), amount (int, minor units), currency, method (`by_value`, `override`), created_by (nullable), timestamps. Indexes on (site_id, created_at), (basket_id), (tip_id), (practitioner_id). An override replaces the tip's rows and keeps the old ones soft-deleted, which is the audit trail.
- **Hook points in existing code (4):**
  1. `OrderService::setTip` / `removeTip` fire `TipAdded` / `TipRemoved`.
  2. `TipItems::formatItems` reads `TipAllocations` when the site's switch is on.
  3. The order tip endpoint accepts `percentage`, worked out through the module.
  4. Staff app: the tip modal gets % quick picks and a split view.
- **Switch:** site feature `tip_allocation`, off by default. Off-path test: an order with two therapists and a tip gives today's even split in the report.

## Slices (first guess, for shaping after sign-off)

| # | Slice | Delivers | Tests | Video |
|---|---|---|---|---|
| 1 | Module skeleton and switch | Contracts, table, provider, events fired; nothing changes with the switch off | Off-path test on `TipItems` | — |
| 2 | Split by value, stored | Each new tip stored per therapist by value; Unassigned for items with no therapist | Splitter unit tests with worked amounts; event → rows feature test | — |
| 3 | Report reads the split | Tips report from stored rows, Unassigned row, totals equal rows | Report feature tests | "Where each tip went" |
| 4 | % tips at the till | % quick picks and custom on the pre-tax price, no-tip | Endpoint and app tests | "Staff add a 20% tip" |
| 5 | Override with audit | Change a split in $ or %, permission after the day, changed-by in the report | Feature tests incl. permission | "Fixing a split" |
| 6 | Exit gate per guest | Each guest's tip split across their own therapists | Gantner feature test | — |

## Not in this build

| Item | Trigger to start it |
|---|---|
| Per-guest checkout (ID-8575) | Decision ticket 06 |
| Card-reader tips per guest | Per-guest checkout ships |
| Sending tip options to the card reader | Adyen answer (Dan) |
| Post-visit tip link / QR | Bathhouse pilot asks |
| Tips-by-staff payroll export, with a cut-off | Slice 5 in use; operators ask |
| Tip-only order (ID-8690) | Support volume |

## Signals

Tips by entry point and as % vs $; overrides per site per week; Unassigned amount per site; CX tickets about tips.
