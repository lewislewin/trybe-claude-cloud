# NA charge types: reconciliation with the MoSCoW meeting (9 Dec 2026)

Sources: Granola "US Expansion MOSCOW" (`not_vdk3jloksydvql`, transcript chunks 8-9, ~14:44-14:51), the Miro
screenshot at 14:44:59 (Service charge vs gratuity section, read at 4x zoom), yesterday's PRD, brief, decisions
01-07, Linear PMAX-23 to PMAX-29 and PMAX-40, and the prototype (trybeapp/trybe #3183, `prototype/na-charge-types`).

Status: draft for Lewis. Customer and site names are left out of this copy; they are in Linear and the session scratch folder.

## How the section was placed

Nufar had already placed five stickies before the meeting (3 Must, 2 Should). Rachel moved them in without
discussion ("these are all already done, I'll just move these in") and placed the two loose ones. Final count on the
board: **Must 4, Should 3, Could 0, Won't 0.**

The only spoken placement is Rachel at 14:45: "Type a custom percentage. I mean, I think that... service charge off
by default. I think that's a must." The count settles which card is which: three Musts were already placed, so only
one more could join them. **"Service charge off by default" is the fourth Must; "Type a custom %" is the third
Should** (up from Nufar's Could). The coordinator's note had both as Musts; the count says otherwise. Mai's dot
("weak evidence, no operator request") was on "off by default"; Rachel kept it as Must, giving Nufar's reasons.
Question 1 below asks Rachel to confirm.

## The seven stickies

| # | Sticky (as written) | Lane | Evidence on the card | Yesterday's PRD | Decisions / Linear | Prototype (#3183) | Status | What changes |
|---|---|---|---|---|---|---|---|---|
| M1 | **Store tips and service charges as separate types.** Each with its own tax and reporting, and the label set separately from the type. Today: already stored apart; the gap is that a site's "Gratuity" label sits on the service charge. | Must | Medium. Gratuity label at 3 sites; workshop: treated as different things; Toast and Meevo separate them | Covered: req. 1 (kind + label), req. 6 (label on receipts, emails, order page) | PMAX-23 (existing sites), PMAX-28 (operator fee). The Tips Must "define tip / gratuity / autograt / service charge" gates the number of kinds (arrow on the board) | Covered: `charge_types.kind` (one case, `service_charge`) + `label`; label on receipts, email, order page, POS | Covered, with one gap | Make the definitions-to-kinds mapping explicit (below). Give each kind its rules in one place (`ChargeKind`: mandatory, paid as wages, house share allowed, default label) so a third kind is an enum case, not new tables or columns |
| M2 | **Add the service charge to online orders and show it in the price.** A mandatory service charge is added to online orders and shown in the total guests see when they book, so it matches what they pay at the spa. Today: online orders get no service charge; it's only worked out when staff edit an order in the app. | Must | Medium. 1 site; another built 20% into prices instead; workshop: California rule, not confirmed | Covered: req. 4-5, 7-8 (online, one base, lock) | PMAX-24 (base), PMAX-25 (online), PMAX-26 (lock) | Covered: "added at checkout" with "plus 20% Gratuity" on price cards and the booking box, own line at checkout, lock after payment, one base. "In the price" refused by the API | Covered; "in the price" wording is a question | Keep "added at checkout" as v1. Read "show it in the price" as "in the total they see when they book", which the prototype does (card body says so). All-in prices stay the first later branch, triggered by a pilot site in an all-in state. Question 2 |
| M3 | **Let operators set how a service charge is split between therapist and house.** Operators set the percentages. The split is visible at checkout and payroll gets a report. Today: no therapist or house split. Stored per item, split evenly when an item has two therapists. | Must | Strong. 7 sites (payroll reports); one splits 22% as 19/3; workshop: practitioner and house parts; Meevo only has a house share | Covered: req. 2 (preview), req. 9 (report) | PMAX-27, answered: one % per type | Covered: house share %, settings preview, therapist and house columns in the Service charge report | Covered | "Visible at checkout" means staff checkout, not the guest: the staff order page shows the split in the build (new, small; not in the prototype, which shows it in the settings preview and the report). Guest wording (S1) can say the house keeps a share |
| M4 | **Service charge off by default.** Operators can edit it. | Must | Weak. No operator; workshop: an included charge means guests may skip the tip; competitors n/a; one prospect's demo has it on; ISPA: about 65% of resort spas use an automatic fee | Not covered (the module switch is off by default, but that's the build switch, not this) | None | Not covered: turning charge types on keeps or creates a charge | **Missing** | New sites get a charge type that charges nothing until the operator sets a rate. Settings show a clear Off / On state, with 20% suggested. Sites charging today keep charging (PMAX-23: nothing changes on turn-on). Opinionated default, per Rachel and Nufar |
| S1 | **Let operators write the wording that explains a charge to guests.** Editable disclosure text on booking, receipts and confirmations. | Should | Weak. No operator; workshop: unclear charges lead guests to tip on top; Mangomint shows "fees may apply" | Out: "disclosure copy per site" was Later | Not ticketed | Not built | **Now in scope** | Add `guest_wording` to the charge type, with an opinionated default built from the settings ("This 20% Gratuity is a service charge, not a tip. The spa keeps 15%..."). Shown under the checkout line, on booking (price note), on the email summary and receipts |
| S2 | **Set the service charge on each item in a package.** Staff can break a package into its items (each treatment and therapist). Today: the whole package counts as one item. | Should | Medium. 1 site (ID-7938); workshop: not mentioned | Out: "couples and packages" was Later | PMAX-29 recommended Later | Not built | **Now in scope (packages only)** | Each treatment in a package uses its own rate, and the package's charge follows the treatments. Couples services stay later: no card asked for them. Staff editing per package item is a design question (Question 4) |
| S3 | **Type a custom % on a service charge, not just a $ amount.** Staff choose Custom and the system works out the amount. Today: Custom takes a $ amount only, so a % is worked out by hand. | Should (Nufar: Could) | Medium. 2 sites (ID-5000); workshop: should be %-based | Out: "fixed amounts (ID-5000)" was on the options map the other way round | Not ticketed | Not built | **Now in scope** | The staff modal's Custom gets a % field beside the $ field; either works out the other, on the same base as the automatic charge. Behind the module, so the modal is unchanged when it's off |

## Items in yesterday's v1 with no sticky

| Yesterday's v1 item | Sticky? | Decision |
|---|---|---|
| Operator fee (third kind in the README's v1 line; PMAX-28 already said Later) | None. Nobody raised it | **Out.** Later, trigger: a pilot resort asks for a facility fee. The kind column takes it as a new enum case |
| One base everywhere (PMAX-24) | None, but M2 needs it: online can only match the spa if both use one base | **Keep, as part of M2** |
| Lock after payment (PMAX-26) | None, but M2 needs it: a paid online total that changes on check-in is the mismatch | **Keep, as part of M2** |
| Existing "gratuity" rename sites (PMAX-23) | Indirect: M1's "Today" line names the gap | **Keep:** turn-on copies today's settings |
| Settings preview and audit with acknowledgement | Part of M3 ("operators set the percentages") and the deck's responsibility copy | **Keep** |
| All-in price display | M2's title ("show it in the price") | **Later**, legal trigger (Question 2) |

## The Tips Must that gates storage: definitions to kinds

The board's arrow runs from the Tips Must "Decide definitions and labels for tip, gratuity, autograt and service
charge" to M1. The Tips project owns the wording; this project owns what gets stored.

| Word operators use | What it is in law (US) | Stored as | Payroll / tax | House share? |
|---|---|---|---|---|
| Tip | Voluntary, the guest decides | `Tip` (NA Tips project), unchanged | Tip income [needs verifying: IRS Rev. Rul. 2012-18] | No |
| Gratuity (guest chose it) | Same as a tip (workshop: "tip and gratuity are the same thing") | `Tip` | Tip income | No |
| Autograt / auto-gratuity | Added automatically, so a service charge in law, whatever it's called (Rachel at 14:49) [needs verifying: Rev. Rul. 2012-18 factors] | Charge type, kind `service_charge`, label "Gratuity" or "Auto gratuity" | Wages | Yes |
| Mandatory service charge | A service charge | Charge type, kind `service_charge` | Wages | Yes |
| Operator / facility fee | Not paid to staff | Later: kind `operator_fee` | House revenue | n/a |

**Recommendation: two stored types in v1, tip and service charge, with autograt as a label on the service charge.**
Autograt and a mandatory service charge have the same tax, payroll and house-share rules, so a third stored type adds
nothing but a second place to get wrong. What the operator calls it is the label; what the guest is told is the
wording (S1). Yesterday's "three types" becomes: tip (Tips project), service charge (this project), operator fee
(later).

**Built so a third type isn't rework** (Lewis's ask at 14:50): the kind is a column, not a table; each kind's rules
(mandatory, paid as wages, house share allowed, default label) live on the `ChargeKind` enum; the contract and the
report take the kind; the unique key is (site, kind). Adding the operator fee then needs: a new enum case, its rules,
and a second charge on the order (the one real change: `Basket::service_charge` holds one charge today).

## Existing decisions

| Ticket | Question | Status after the meeting | Answer / recommendation |
|---|---|---|---|
| PMAX-23 (01) | Existing sites | **Still open**, unchanged | Turn-on copies today's settings, nothing changes. M4 only changes new sites: they start with no rate |
| PMAX-24 (02) | One base | **Still open**, needed by M2 | Net after all discounts, gross as an option. Known conflict: orders with an order-level discount change on turn-on (prototype finding) |
| PMAX-25 (03) | Online | **Partly answered**: online is a Must (M2) | "Added at checkout" in v1, with the price note and the guest wording. All-in prices: later, legal trigger (Question 2) |
| PMAX-26 (04) | Lock after payment | **Still open**, needed by M2 | Lock items paid online; staff can still change by hand |
| PMAX-27 (05) | House share | **Answered**: Must (M3), operators set the percentage | One % per charge type; report shows therapist and house. Matches the recommendation |
| PMAX-28 (06) | Operator fee in v1? | **Answered: no.** No sticky; nothing in Must or Should | Later, trigger: a pilot resort asks for a facility fee |
| PMAX-29 (07) | Couples and packages | **Split.** Packages answered: Should (S2). Couples: no sticky | Package items in v1 (own rate per treatment). Couples later, trigger unchanged (ID-8691 tickets) |
| PMAX-40 | Product review issue | **Superseded** by this PRD | Re-cut for Lewis after review |
| (new) 08 | Definitions to stored types | **New, joint with NA Tips** | Two stored types (tip, service charge), autograt is a label; kind rules on the enum |
| (new) 09 | Service charge off by default: what does "off" mean? | **New** | New sites: no rate until the operator sets one, 20% suggested; existing sites keep theirs |

## Open questions for Rachel and Nufar

| # | Question | Recommendation |
|---|---|---|
| 1 | Is "Type a custom %" a Must or a Should? The board count (Must 4, Should 3) says Should; the coordinator's notes say Must | Should. Its workaround (work the % out by hand) is real but not a blocker. Either way it's in v1 and small |
| 2 | Does "show it in the price" mean all-in prices (the charge inside every listed price), or the charge in the total at booking? | In the total at booking, with "plus 20% Gratuity" on every price, as the card body says. Build all-in when a pilot site is in a state that requires it: California's SB 478 is the likely one [needs verifying: legal]; the FTC's 2025 fee rule covers live events and short-term lodging, so only spa + stay packages [needs verifying: legal] |
| 3 | "Off by default": for a site that charges 18% today, does turning charge types on switch it off? | No. Existing sites keep their charge (PMAX-23); "off by default" applies to sites with no service charge today. Switching an existing site's charge off would change their staff's pay without them choosing it |
| 4 | Packages: is "own rate per treatment" enough, or must staff edit the charge on each item inside a package? | Own rate per treatment in v1; staff edit the package line as today. Per-item editing in the modal is a design question for slice D4 |
| 5 | Definitions (with NA Tips): two stored types, autograt as a label? | Yes (table above) |
| 6 | Default guest wording: who signs it off? | Product drafts with the deck's responsibility copy; legal reviews before pilot. The operator can edit it (S1), so the default only has to be safe, not perfect |

## Cross-project points

- **NA Tips:** owns the definitions wording; this project stores the result. Both feed the payroll report (Tips Could).
  This project's report already gives per-therapist service charge and house totals, with the charge type's kind, so
  the combined report can join tips (from `Tip`) and service charge (from `ServiceChargeItems`) by practitioner and
  date without new storage. What it lacks: commission in the same export, and the house share in force on the day
  (v1 reports today's share).
- **NA Tips (M4):** with the service charge off by default, guests are asked for a tip instead; the Tips project's
  checkout tip prompt should not appear on top of a mandatory charge without the wording making the difference clear.
- **NA payment modes:** whether the charge applies to deposits, no-show and late-cancel fees is still open. v1
  recommendation: the charge is on the items, so a partial deposit takes the same share of the charge as of the
  price; no-show and late-cancel fees carry no charge until payment modes' automatic fees ship.
