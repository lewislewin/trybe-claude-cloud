# NA Tips: brief

Source: NA guest checkout deck, Part 1 (`../na-checkout/sources/`), shared context `../na-checkout/00-shared.md`
Linear: https://linear.app/trybe/project/na-tips-f9da14702663 (P-PMAX-484)
Code map: `sources/code-map.md` · Ticket notes: `../na-checkout/sources/linear-evidence.md`
Track: defined: the deck decided the defaults (split by value, pre-tax %, tips apart from the service charge) and the code change is known.
Status: draft, revised 9 Dec 2026 after the MoSCoW meeting. `01-reconciliation.md` lists what changed; `prd.md` is the current plan

## The ask in one paragraph

Therapists rely on tips, and a tip credited to the wrong person is a payroll error. Trybe splits an order's
tips evenly, so separately paying guests and multi-therapist bookings get tips misattributed, and % vs $
differs by entry point. The deck wants every tip to reach the right staff member with no manual
reallocation, and guests to tip in % or $ on the pre-tax value. Measures: manual reallocations at NA sites
→ 0, tip CX tickets down, no churn citing tipping.

## Evidence

- [E] ID-8695: terminal tips on multi-guest orders are pooled and split evenly across practitioners. CX calls it intended. Every day, a few sites. A churned day spa cited it.
- [E] ID-8607: POS tips are $ only; staff work out % by hand, every day.
- [E] Several NA sites need tips credited per therapist; one built its own report on our API.
- [E] Rules: 15-20% at day spas; tips belong to staff; Quebec % on the pre-tax price with equal no-tip option; only voluntary tips qualify for "no tax on tips"; FICA tip credit needs accurate tip records per employee.
- [V] Ricky (Nov 2026): the pain is allocating, recording and paying out, not taking tips. UK law needs the same records (3 years).

## Today in the code (checked)

- **Tips live in the order** (Mongo `baskets.tips`), one `Tip` per tip with optional item ids and a guest id. Its id drives revenue lines, refunds and the ledger, so it stays where it is.
- **Every tip goes through one place:** `OrderService::setTip()` (`app/Basket/OrderService.php:1150`), from staff, the card terminal and the exit gate. No event is fired, only an audit log entry.
- **The split happens only when the Tips report is read** (`app/Reports/TipItems.php`). An order-level tip is split **evenly per item** with a practitioner (`allocateTipToAllItems`, :421-448, checked), not by value. Nothing about the split is stored, so it can change if the order changes.
- **% vs $ and the base differ by entry point:** staff POS takes $ only; the card reader works out its % on the amount being charged (after tax, maybe a part payment) and the tip has no item; the exit gate takes % only, on items' pre-tax price, per guest when "ask each guest" is on. The Tip's `percentage` field is never filled in.
- **Tips on items with no practitioner (day passes) disappear from the report**, and the report never reads `guest_id`.
- Smaller: the report's totals aren't refund-scaled like its rows; the exit-gate endpoint accepts any % (negative untested); Toast gratuities are order items, not tips.

## Shape of the build

- **New MySQL tables:** `tip_allocations` (tip_id, basket_id → Mongo ids, basket_item_id, practitioner_id, amount, method: by_value / even / override, created_by, timestamps). Overrides write new rows with who and when (an audit trail for payroll).
- **Mongo to MySQL, if cheap:** the attribution itself moves to MySQL (that's the table above). The Tip stays on the order. Tip settings stay on `ServiceChargeSettings` for v1 (shared with service charge config).
- **Module:** `app/TipAllocation/` with contracts `TipSplitter` (how a tip is split) and `TipAllocations` (storage); `TipAllocationServiceProvider`; a `TipAdded` event fired from `OrderService::setTip` so the module listens rather than being called. No facade.
- **Hook points in existing code:** (1) fire `TipAdded` / `TipRemoved` in `OrderService::setTip` / `removeTip`; (2) `TipItems::formatItems` reads stored allocations through the contract when the site has the module on; (3) `OrderTipController` accepts a percentage, worked out on the pre-tax price; (4) staff app tip modal: % quick picks and an override view.
- **Switch:** a site feature flag, off by default. Off = today's even split at read time, unchanged.

## v1 candidate (revised 9 Dec, see `01-reconciliation.md`)

- **In:** the operator chooses how shared tips split (by service value, default, or even); stored splits with a staff override per tip; tip one therapist at the order ($ or %, its own line, any payment method); % and $ tips at the till on the pre-tax price (15 / 18 / 20, custom, no tip); pay for one guest's share on a group order; the Tips report reads stored splits.
- **Later (Could):** payroll export (tips + service charge + commission); post-visit tip link / QR; digital signature on the terminal; split one guest's charges across a group; tip chosen at booking; per-guest receipts.
- **Won't:** per-therapist tips on the terminal; therapist names on the tip screen; merge bookings; tip by retail seller; cash tips; pooling rules, direct payouts.
- **Appetite:** about three weeks of AI-assisted work (two without pay-per-guest).

## Open questions

| # | Question | Kind | Owner | Blocks v1? |
| -- | -- | -- | -- | -- |
| 1 | How is an order-level tip split: by value, evenly, or operator's choice? | Decision | Lewis / product | Yes |
| 2 | What's the base for a % tip? | Decision | Lewis / product | Yes |
| 3 | Who can change a split after the bill is closed, and until when? | Decision | Lewis / product | Yes |
| 4 | Where do tips on items with no therapist go? | Decision | Lewis / product | Yes |
| 5 | Card-terminal tips: attribute to the items being paid for, or the whole order? | Decision | Lewis / product | Yes |
| 6 | Per-guest checkout: v1 or later? | Decision | Lewis / product | No (recommend later) |
| 7 | Is tip allocation a paid add-on? | Commercial | Product (Ricky) | No |
| 8 | Can Adyen take Trybe's tip options (pre-tax base) on the reader? | Engineering | Dan | No |
| 9 | Fix the exit-gate % validation and report totals now, separately? | Engineering | Tech | No |

## Signals v1 must collect

Tips by therapist with method (by value / override); overrides made, by whom; tip rate at prepaid venues; tips with no therapist; % vs $ usage per entry point. Baseline before build: manual tip reallocations at live NA sites.

## Videos to record

1. Staff add a 20% tip in POS on a two-therapist booking; it splits by value (~1 min)
2. Staff override the split for one therapist (~45 s)
3. The Tips report shows each therapist's share (~45 s)
