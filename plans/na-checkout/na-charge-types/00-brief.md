# NA charge types: brief

Source: NA guest checkout deck, Part 3 (`../na-checkout/sources/`), shared context `../na-checkout/00-shared.md`
Linear: https://linear.app/trybe/project/na-charge-types-6538893ba7a1 (P-PMAX-486)
Code map: `sources/code-map.md` · Ticket notes: `../na-checkout/sources/linear-evidence.md`
Track: staged: legal questions, moving existing sites and all-in pricing are real unknowns, and it is the biggest of the three.
Status: draft, for Lewis to confirm v1 and the decision list

## The ask in one paragraph

NA operators use one word, "gratuity", for two things the law treats differently: a mandatory charge the
spa adds (a service charge: wages, often taxable, can have a house share) and a voluntary amount the guest
chooses (a tip: belongs to staff, not taxed the same way). Trybe has one service charge with one label and
no house share, and it only exists in the staff app. Operators want separate charge types, each with its own
label, tax and payroll treatment; the service charge on online orders with an all-in price; and a therapist
vs house split in reporting. Measures: online vs in-spa total mismatches → 0, service charge reporting
errors, service-charge CX tickets.

## Evidence

- [E] ID-8691: NY auto-gratuity law stopped a 20% automatic service charge; TRY-14479 shipped configurable % as a stopgap; the service charge doesn't work with couples services; gratuity must be legally distinct.
- [E] Deck: ~65% of NA hotel and resort spas add an automatic 18-22% service charge.
- [E] Deck: guests see "two different numbers" between booking online and paying in the spa.
- [E/V] All-in pricing laws (CA, MN, MA, CO) and likely the FTC fee rule require a mandatory fee in the first price shown.
- [H] A charge with a house share is a service charge in law, whatever the operator calls it.

## Today in the code (checked)

- **One service charge per order, one field.** `Basket::service_charge` is a single `OrderAdditionalAmount` (shared shape with the tip). There's no room for a second charge type on an order.
- **Settings are mostly tip settings.** `ServiceChargeSettings` (Mongo, per site) holds the default %, per-offering %s and staff quick picks, but most of its fields are tip and exit-gate settings, read in 7 places. Moving it to MySQL isn't cheap or owned by this project: **leave it, and add a new `charge_types` table.**
- **No guest shop service charge.** `UpdatesBasketTotals::updateServiceCharge` (:252) only runs for `OrderService` or a staff user. The guest shop shows subtotal, taxes and total.
- **The base differs by path.** Automatic charges use net (after item discounts, before order discount) unless `site.features.apply_service_charge_to_gross` (no UI) is set. The staff modal uses a different flag (`apply_service_charge_to_price`, an auth feature) and, with neither set, takes the % of the total. Order-level % uses a third base.
- **No label setting.** "Service charge" is a translation. "Gratuity" already means the tip in emails and printed receipts. The revenue centre's name is editable but receipts ignore it.
- **No house share.** The report splits each item's charge evenly across its practitioners, 100% to them.
- **Packages:** the rate is looked up on the package, never on its treatments, then spread by revenue weights.
- **Candidate causes of "two different numbers"** (engineering, separate from this pitch):
  1. a charge added to an online order after payment, by any later recalculation (check-in, reschedule);
  2. the modal and the backend using different bases;
  3. the service charge's tax left out of `total_tax` (`UpdatesBasketTotals.php:97-102`, checked) but included in `getTaxes`.
- Tests: `BasketServiceChargeServiceTest`, `ServiceChargeItemsReportTest`, `ServiceChargeSettingsControllerTest`, `RevenueCalculatorTest`. Gap: no test that guest-shop orders get no service charge.

## Shape of the build

- **New MySQL tables:** `charge_types` (site_id, kind: service_charge / operator_fee, label, tax treatment, house share %, base, shown online yes/no, applies to: offering ids or all) and `charge_type_changes` (audit of setting changes, with the acknowledgement the deck asks for). The tip stays the tip (NA Tips project); it isn't a row here.
- **Mongo to MySQL:** none in v1. The per-offering %s in `ServiceChargeSettings.offering_defaults` become the site's first `charge_types` row when the module is turned on for it; `ServiceChargeSettings` keeps its tip fields.
- **Module:** `app/ChargeTypes/` with contracts `ChargeTypes` (the types for a site and the rate for an item) and `ChargeBase` (one base rule); Eloquent implementations; `ChargeTypesServiceProvider`, which decorates `BasketServiceChargeService`'s rate and base lookups when the site's module is on.
- **Hook points:** (1) the rate and base lookups (`getServiceChargePercentageForItem` :482, `getServiceChargeBaseAmount` :415); (2) the online gate (`UpdatesBasketTotals::updateServiceCharge` :252) asks the contract whether this site charges online; (3) the label at render (receipts, emails, `OrderResource`); (4) `ServiceChargeItems::formatItems` for the house share. One charge per order stays in v1 (one service charge or one fee), so `Basket::service_charge` doesn't change shape.
- **Switch:** a site setting, off by default. With it off, the service charge calculates exactly as today; add the missing guest-shop test first.

## v1 candidate

- **In:** charge types per site (mandatory service charge; operator fee as a second kind only if decision 6 says so); a label set apart from the type, shown on receipts and emails; one base everywhere; the service charge on online orders, shown in the price and at checkout; a house share % and a therapist / house split in the Service charge report; locked once an online order is paid.
- **Later:** disclosure copy per site; couples services and package items; presets by operating model; fixed amounts (ID-5000); several charges on one order.
- **Won't:** a legal compliance engine.
- **Appetite:** about three to four weeks of AI-assisted work, plus moving existing sites (to size with Dan).

## Open questions

| # | Question | Kind | Owner | Blocks v1? |
| -- | -- | -- | -- | -- |
| 1 | What happens to existing sites' service charges and their "gratuity" wording? | Decision | Lewis / product | Yes |
| 2 | One base everywhere: net or gross, before or after discounts? | Decision | Lewis / product | Yes |
| 3 | Online: in the price shown, or added at checkout? | Decision | Lewis / product | Yes |
| 4 | Can a paid online order's charge change later? | Decision | Lewis / product | Yes |
| 5 | House share: how it's set and how the report splits it | Decision | Lewis / product | Yes |
| 6 | Is the operator fee in v1? | Decision | Lewis / product | Yes |
| 7 | Couples services and package items: v1 or later? | Decision | Lewis / product | No |
| 8 | Does the service charge apply to no-show and late-cancel fees? | Decision | with NA payment modes | Stage 2 |
| 9 | Presets by operating model: v1 or later? | Decision | Lewis / product | No |
| 10 | NY wage order, WA RCW 49.46.160, HI §481B-14, FTC fee rule, DC and CT junk-fee laws | Legal | Legal | No (shapes copy) |
| 11 | "Two different numbers" and `total_tax`: reproduce and ticket as bugs | Engineering | Dan | No |

## Signals v1 must collect

Charge types per site and their settings over time; online vs in-spa total mismatches; charges changed after payment; house share amounts; CX tickets about the service charge.

## Videos to record

1. Operator sets up a mandatory 20% charge labelled "Gratuity" with a 15% house share; the preview shows what the guest sees and what each therapist gets (~1 min)
2. Guest books online and sees the same total as the spa charges at checkout (~1 min)
3. The Service charge report shows the therapist / house split (~45 s)
