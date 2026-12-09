# NA charge types: PRD (stage 1, final draft)

Brief: `00-brief.md` · Reconciliation: `01-reconciliation.md` · Track: staged · Options map: `options-map.md` ·
Linear: https://linear.app/trybe/project/na-charge-types-6538893ba7a1 (P-PMAX-486)
Status: Final draft after the MoSCoW meeting of 9 Dec 2026, for Lewis's review. Scope is the meeting's Musts and
Shoulds for the Service charge vs gratuity section. Every open question has a recommendation.

## Outcome

Operators run a mandatory service charge that is stored, taxed and reported as a service charge, not a tip,
whatever they call it. It is off until they choose it, they decide the house's share, guests are told what it is,
and guests pay the same total online as in the spa. Measures: online vs in-spa total mismatches → 0, service charge
reporting errors, service-charge CX tickets.

## What changed since yesterday

- **In:** service charge off by default (Must); operator wording for guests (Should, was Later); each treatment's own
  rate inside a package (Should, was Later); a custom % in the staff modal (Should, was on the options map the other
  way round).
- **Out:** the operator fee (no sticky; the kind column takes it later). All-in prices stay later, behind a legal
  trigger.
- **Made explicit:** how tip, gratuity, autograt and service charge map to what's stored (decision 08), and how the
  build keeps a third type from being rework.

## Scope

| # | Story | Lane | v1 |
|---|---|---|---|
| M1 | Store tips and service charges as separate types, label set apart from the type | Must | Yes |
| M2 | Add the service charge to online orders, in the total guests see when they book | Must | Yes, "added at checkout" |
| M3 | Operators set the therapist / house split; payroll gets it in a report | Must | Yes |
| M4 | Service charge off by default; operators turn it on | Must | Yes |
| S1 | Operators write the wording that explains the charge to guests | Should | Yes |
| S2 | Each item in a package gets its own service charge | Should | Yes, own rate per treatment |
| S3 | Staff type a custom % in the service charge, not just a $ amount | Should | Yes |

The section had no Coulds or Won'ts. Later items are on the options map with their triggers (below).

## Definitions: what is stored (decision 08, joint with NA Tips)

| Word operators use | What it is | Stored as |
|---|---|---|
| Tip, gratuity (guest chooses) | Voluntary: tip income [needs verifying] | `Tip` (NA Tips project), unchanged |
| Autograt, auto-gratuity | Automatic, so a service charge in law despite the name (evidence: workshop; [needs verifying: IRS Rev. Rul. 2012-18]) | Charge type, kind `service_charge`, label of the operator's choosing |
| Mandatory service charge | Service charge: wages, can have a house share | Charge type, kind `service_charge` |
| Operator / facility fee | Not paid to staff | Later: kind `operator_fee` |

**Recommendation: two stored types (tip and service charge); autograt is a label on the service charge.** Autograt
and a mandatory service charge have the same tax, payroll and house-share rules. The operator's word is the label;
what the guest is told is the wording (S1).

**So a third type isn't rework:** the kind is a column on `charge_types`, unique per site; each kind's rules
(mandatory, paid as wages, house share allowed, default label) live on the `ChargeKind` enum; the contract and the
report take the kind. The operator fee would add an enum case and its rules. The one real change it would need is a
second charge on an order: `Basket::service_charge` holds one charge today.

## Decisions

| # | Question | Answer | Status | Ticket |
|---|---|---|---|---|
| 1 | Existing sites | Turning the module on copies today's settings into the site's charge type; nothing changes until the operator edits it | Recommended | PMAX-23 |
| 2 | One base | Net after all discounts by default; gross before discounts as an option; replaces both hidden flags | Recommended (needed by M2) | PMAX-24 |
| 3 | Online | In v1 (M2). Added at checkout as its own line, "plus 20% {label}" under every price. All-in prices later | Partly answered by the meeting | PMAX-25 |
| 4 | After payment | Lock the charge on items paid online; new items get it as normal; staff can still change it | Recommended (needed by M2) | PMAX-26 |
| 5 | House share | One % per charge type; report and staff order page show therapist and house | Answered (M3) | PMAX-27 |
| 6 | Operator fee | Later | Answered: no sticky | PMAX-28 |
| 7 | Couples and packages | Packages in v1 (S2); couples later | Answered for packages | PMAX-29 |
| 8 | Definitions to stored types | Two stored types; autograt is a label | New, joint with NA Tips | to draft |
| 9 | What "off by default" means | New sites start with no rate (20% suggested); sites charging today keep it | New | to draft |

Not tickets: does the charge apply to deposits, no-show and late-cancel fees? v1: the charge is on the items, so a
deposit carries its items' share; fees carry none until NA payment modes ships automatic fees. Legal (NY wage order,
WA RCW 49.46.160, HI §481B-14, California SB 478, FTC fee rule, DC and CT junk-fee laws) shapes the default wording
and the all-in trigger, not the build.

## Requirements

**Operator (settings)**

1. A site with the module on has one service charge type with: a label, the kind (service charge), rate (default %
   and per-offering %s), base (net or gross), house share %, tax (revenue centre, as today), how it shows online, and
   the guest wording.
2. **Off by default (M4).** A site with no service charge today gets a charge type that charges nothing: no rate,
   with 20% suggested beside the field. Settings show "Off: guests aren't charged" until the operator sets a rate.
   A site charging today keeps its rates (decision 1).
3. Before saving, the operator sees a preview: an example order with what the guest sees (line and wording) and what
   each therapist and the house get.
4. The first time, the operator accepts the responsibility copy; that and every change are recorded with who and when.
5. **Wording (S1).** The operator can write the text that explains the charge. Left blank, guests see a default built
   from the settings, e.g. "This 20% Gratuity is a service charge, not a tip. The spa keeps 15% of it and the rest
   goes to the team who looked after you. Any tip is up to you." [needs verifying: legal, before pilot]

**Guest (online shop)**

6. With "added at checkout", prices say "plus 20% {label}", checkout shows the charge as its own line with its tax,
   and the wording under it.
7. The total the guest pays online equals what the spa's order shows for the same items.

**Staff**

8. Receipts, emails and the order page show the operator's label, and receipts and emails the wording.
9. The staff modal and the automatic charge use the same base.
10. **Custom % (S3).** In the service charge modal, Custom has a % field beside the $ field; typing either works out
    the other on the same base.
11. A charge on items paid online doesn't change on check-in, reschedule or recalculation; staff can change it by hand.
12. **Packages (S2).** Each treatment in a package is charged at its own rate (its offering's rate, else the default),
    and the package's charge is the sum. Staff still edit the package's line as one.

**Reports**

13. The Service charge report shows each charge split into therapist and house parts, and package charges per
    treatment and therapist.

**Off**

14. With the module off, the service charge calculates, shows and reports exactly as today (including no charge
    online, and the modal's Custom taking $ only).

## Design questions

- Settings: the Off / On state and the suggested rate; label, base, house share, online display, wording, preview.
- The first-setup acknowledgement.
- Guest checkout: the charge line, the wording under it, and the "plus N%" note on prices.
- The modal's custom %: one field that takes either, or two fields side by side.
- Packages: does staff need to edit the charge on each item inside a package (Question 4 in the reconciliation)?
- The report's therapist and house columns.

## Shape of the build

**Module** `app/ChargeTypes/`, registered by `App\Providers\ChargeTypesServiceProvider` (in `bootstrap/providers.php`),
on the `PackageYieldServiceProvider` pattern:

- `Contracts/`: `ChargeTypes` (the site's charge type, the rate for an item, whether it charges online, turn on/off,
  update), `ChargeBase` (one base rule), `ChargeLabels` (label and wording for a site), `LockedCharges` (what each item
  was paid with online).
- Implementations: `Repositories\EloquentChargeTypes`, `Repositories\NetOrGrossChargeBase`,
  `Repositories\EloquentLockedCharges`, `Repositories\ChargeTypeLabels`; `ServiceCharge\ChargeTypeServiceChargeService`
  (a subclass of `BasketServiceChargeService` the provider binds in its place; every method falls through to the
  parent when the site's module is off); `Listeners\LockChargesPaidOnline`; `HouseShare`; `GuestWording`.
- `Enums\ChargeKind` carries each kind's rules; `Enums\ChargeBaseRule`, `Enums\OnlineDisplay`.
- Facade: `ChargeLabel`, because receipts, emails, the order resource and the guest basket all ask for the label.

**MySQL tables** (all new, `#[Connection('mysql')]`, UUIDs, FKs between them; Mongo ids as indexed strings):

| Table | Holds |
|---|---|
| `charge_types` | site_id, kind (unique with site_id), label, guest_wording, default_percent, base, house_share_percent, shown_online, enabled, acknowledged_at/by |
| `charge_type_offering_rates` | charge_type_id FK, offering_type, offering_id, percent |
| `charge_type_changes` | audit: who, when, action, before, after (acknowledgement included) |
| `charge_type_item_locks` | charge_type_id FK, basket_id, basket_item_id, amount, percent |

**What moves from Mongo and what doesn't**

- `ServiceChargeSettings` **stays in Mongo.** It's small, but most of it is tip settings (terminal tips, exit-gate tip
  choices, tip wording), read by 7 classes including Adyen terminal payments and Gantner. Only `default_percentage`
  and `offering_defaults` are the service charge's, and the module copies those into `charge_types` on turn-on. So
  the module's reads come from MySQL behind the `ChargeTypes` contract, and nothing else needs to move. Moving the
  whole collection would mean the Tips project's settings moving too: cheap in rows, not in readers. Recommendation:
  move it with the Tips project (it owns most of the fields), behind a `TipSettings` contract, as a follow-up.
- Baskets, basket items and their `service_charge` field stay in Mongo (never moved as a side effect).

**Hook points in existing files** (each a contract call or a binding; the prototype has 13 shop files):

| File | Hook |
|---|---|
| `app/Basket/BasketServiceChargeService.php` | Order-level base moved into its own protected method, so the subclass can override it |
| `app/Basket/Traits/UpdatesBasketTotals.php` | The online gate asks `ChargeTypes::chargesOnline()` |
| `ReceiptDocumentGenerator`, `OrderReceiptPrinter`, `basketsummary.blade.php` | Label and wording from `ChargeLabel` |
| `OrderResource`, `BasketResource`, `ServiceChargeListItemResource` | Charge type fields (base, label, guest line) |
| `app/Reports/ServiceChargeItems.php` | House split and kind from the contract |
| `offering-card.blade.php`, `check-availability.blade.php` | `<x-charge-types.price-note>` |
| `bootstrap/providers.php`, `routes/api.php` | Provider; settings routes |

**Frontend**

- Staff app: new files under `screens/Settings/Orders/ServiceCharge/ChargeTypeSection.tsx` and
  `screens/OrderDetails/components/charge-types/` (custom % field, house split), reached from one line each in
  `Settings/Orders/ServiceCharge/index.tsx`, `ServiceChargeModal.tsx` and `TotalsCard.tsx`. `src/ui/components`
  primitives only. API calls in `src/api/shop-site/charge-type.ts`; settings endpoints go into the OpenAPI spec and
  the SDK in the build (the prototype calls them through the SDK's request pipeline).
- Guest shop: the checkout line and wording in `CheckoutBasketAmounts.tsx`, the price note Blade component.

**Switch:** the module is off per site until turned on in settings. With it off, every path is today's; the
prototype's tests prove the off path for the guest shop, the calculation and the report.

## Slices (candidates, not issues)

Split as the meeting asked: design and engineering.

**Design**

| # | Slice | Covers |
|---|---|---|
| D1 | Charge type settings page: Off / On state, suggested rate, label, base, house share, online, preview | M1, M3, M4 |
| D2 | First-setup acknowledgement and default wording copy (with legal) | S1, decision 8 |
| D3 | Guest checkout line, wording and the "plus N%" price note | M2, S1 |
| D4 | Staff modal: custom % and package items | S2, S3 |
| D5 | Report: therapist and house columns; staff order page split | M3 |

**Engineering**

| # | Slice | Delivers |
|---|---|---|
| E1 | Module skeleton, tables, switch, turn-on copy, off by default for new sites | Off-path and "totals unchanged" tests (M1, M4) |
| E2 | Label, wording and one base | Label and wording on receipts, emails, order page; one base in modal and backend |
| E3 | Online, added at checkout, and the lock | Guest checkout line; paid-item lock (M2) |
| E4 | House share and report | Setting, preview, report split, order page split (M3) |
| E5 | Custom % in the modal | S3 |
| E6 | Package items at their own rates | S2 |

Appetite: about four weeks of AI-assisted work, plus moving existing sites (to size with Dan). If it doesn't fit,
E6 goes first (Should, medium evidence, one site), then E5.

## Not in this build

On the options map with triggers: all-in prices (legal: a pilot site in an all-in state), operator fee and several
charges per order (a pilot resort asks for a facility fee), couples services (ID-8691 tickets), charge on no-show and
late-cancel fees (payment modes ships automatic fees), presets by operating model (3+ sites set up the same way),
fixed-amount charge types (operators ask), house share per offering (operators ask), the combined payroll report
(NA Tips Could; this report gives it per-therapist service charge and house totals by kind. Each row carries the order, basket item and practitioner ids, so it joins NA Tips' `tip_allocations` on the same keys without new storage).

## Signals

Charge types per site and settings over time (including how many stay off); online vs in-spa total mismatches;
charges changed after payment; house share amounts; custom % use in the modal; service-charge CX tickets.

## Prototype and videos

Prototype: trybeapp/trybe #3219 (stacked on #3183), behind the per-site switch. Videos, one story each:

| # | Video | Story | Length |
|---|---|---|---|
| 1 | Off by default | M4 | 1 min |
| 2 | Operator settings: label, rate, house share, wording, preview | M1, M3, S1 | 1¼ min |
| 3 | Guest checkout: price note, charge line, wording, same total | M2, S1 | 1 min |
| 4 | Service charge report: therapist and house split | M3 | 50 s |
| 5 | Custom % in the staff modal | S3 | 50 s |

Not in the videos: package items (S2), because the dev seed has no packages with choices. Feature tests show it with
worked amounts instead. Not in the prototype: the split on the staff order page (it's in the settings preview and
the report), staff editing the charge per package item, the wording on PDF and printed receipts, and all-in prices.
The guest video stops at checkout, because payment providers can't be reached from the dev stack.
