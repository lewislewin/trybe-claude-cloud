# NA charge types: PRD (stage 1)

Brief: `00-brief.md` · Track: staged · Options map: `options-map.md` · Linear: https://linear.app/trybe/project/na-charge-types-6538893ba7a1 (P-PMAX-486)
Status: Draft, for product sign-off and design discussion. Covers stage 1 only; later stages are on the options map.

## Outcome

Operators can call a mandatory charge what they like ("Gratuity", "Service charge") without it being treated as a tip,
keep a house share of it, and charge it online with the same total the guest pays in the spa. Measures: online vs
in-spa total mismatches → 0, service charge reporting errors, service-charge CX tickets.

## Decisions (all recommendations, for sign-off)

| # | Question | Recommended answer | Ticket |
|---|---|---|---|
| 1 | Existing sites | Turning the module on copies today's settings into the site's first charge type; nothing changes until the operator edits it | PMAX-23 |
| 2 | One base | Net after all discounts by default; gross before discounts as an option per charge type; replaces both hidden flags | PMAX-24 |
| 3 | Online | Operator chooses per charge type: added at checkout, or in the price shown. Build "added at checkout" first; all-in if legal says so | PMAX-25 |
| 4 | After payment | Lock the charge on items paid online; new items get it as normal; staff can still change it | PMAX-26 |
| 5 | House share | One % per charge type; report shows therapist and house; therapists' part split by service value | PMAX-27 |
| 6 | Operator fee | Later | PMAX-28 |
| 7 | Couples and packages | Later | PMAX-29 |

Not tickets: whether the charge applies to no-show fees (waits for NA payment modes' automatic fees); presets by
operating model (options map). Legal (NY, WA, HI, FTC fee rule, DC, CT) shapes copy, not the build.

## Requirements

**Operator (settings)**
1. A site with the module on has one charge type, created from its current service charge settings, with: a label shown to guests and staff, kind (mandatory service charge), rate (default % and per-offering %s, as today), base (net or gross), house share %, tax (revenue centre, as today), and "how it shows online" (added at checkout / in the price).
2. Before saving a change, the operator sees a preview: an example order with what the guest sees and what each therapist and the house get.
3. The first time the operator sets it up, they acknowledge the responsibility copy (deck appendix); the acknowledgement and every setting change are recorded with who and when.

**Guest (online shop)**
4. With "added at checkout", the price list says "plus N% {label}" and checkout shows the charge as its own line with its tax. With "in the price", prices include it and checkout shows the split.
5. The total the guest pays online equals what the spa's order shows for the same items.

**Staff**
6. Receipts, emails and the order page show the operator's label for the charge; "gratuity" keeps meaning the tip only where the label isn't set.
7. The staff modal and the automatic charge use the same base.
8. A charge on items paid online doesn't change on check-in, reschedule or recalculation; staff can change it by hand.

**Reports**
9. The Service charge report shows each charge split into therapist and house parts.

**Off**
10. With the module off, the service charge calculates, shows and reports exactly as today (including no charge online).

## Shape of the build

- **Module:** `app/ChargeTypes/`: contracts `ChargeTypes` (the site's charge type, the rate for an item, how it shows online) and `ChargeBase` (one base rule); `EloquentChargeTypes`, `NetOrGrossChargeBase`; `ChargeTypesServiceProvider`, which decorates `BasketServiceChargeService`'s rate and base lookups when the module is on for the site. No facade unless the label lookup has many call sites (receipts, emails, fiscal): then `ChargeLabel` facade.
- **MySQL tables:** `charge_types` (uuid, site_id, kind, label, base, house_share_percent, shown_online, default_percent, timestamps), `charge_type_offering_rates` (charge_type_id FK, offering_type, offering_id, percent), `charge_type_changes` (audit and acknowledgement). `ServiceChargeSettings` stays in Mongo: most of it is tip settings with 7 readers.
- **Hook points in existing code:** rate and base lookups (`BasketServiceChargeService` :415, :482); the online gate (`UpdatesBasketTotals::updateServiceCharge` :252); the paid-item lock (`setItemServiceChargeAmounts`); the label at render (receipts, emails, `OrderResource`); `ServiceChargeItems::formatItems` for the house share; guest checkout totals.
- **Switch:** a site setting, off by default. First add the missing test that guest-shop orders get no service charge today.

## Slices (first guess)

| # | Slice | Delivers |
|---|---|---|
| 1 | Module skeleton, switch, turn-on copy | Tables, contracts, provider; turning on copies today's settings; off-path and "totals unchanged" tests |
| 2 | Label and one base | Label on receipts, emails, order page; one base in modal and backend |
| 3 | Online, added at checkout | Guest checkout line; paid-item lock |
| 4 | House share and report | Setting, preview, report split |
| 5 | In the price (if legal needs it) | All-in price display |

## Not in this build

See the options map: operator fee, couples and packages, presets by operating model, fixed amounts (ID-5000), several charges per order, charge on no-show fees, disclosure copy per site.

## Signals

Charge types per site and settings over time; online vs in-spa total mismatches; charges changed after payment; house share amounts; service-charge CX tickets.
