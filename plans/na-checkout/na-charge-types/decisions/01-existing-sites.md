<!-- Linear: https://linear.app/trybe/issue/PMAX-23 -->
# What happens to existing sites' service charges?

## Question

When charge types ship, what do sites that already use the service charge become, and what about sites that call it "gratuity" to guests?

## Why it matters

* **The riskiest part of the project.** A site's charge type decides its tax and payroll treatment. Moving a site to the wrong type changes what its staff are paid and what it reports.
* **"Gratuity" already means the tip** in Trybe's emails and printed receipts. There's no per-site rename setting in the code. The renames asked for in TRY-9061, TRY-8953, TRY-11494 and TRY-12119 aren't in the code or the git log, so sites may rely on workarounds we can't see.

## Options

1. **Every existing service charge becomes a "mandatory service charge" type with today's label, rate and tax. Nothing changes until the operator opens the new settings.**
   * For: no change for anyone on day one. Each operator chooses the label and house share themselves, with the deck's acknowledgement.
   * Against: sites that should really be on a different type stay wrong until they act.
2. **CS reviews each site using the service charge and sets its type with the operator.**
   * For: right answer per site.
   * Against: CS time per site, and Trybe taking a call the deck says operators own.
3. **Leave existing sites on today's service charge. Only new sites, or sites that turn the module on, get charge types.**
   * For: no migration at all.
   * Against: two systems to support for a long time.

## Recommendation

Option 1, with option 3's switch: the module is off per site, and turning it on creates the site's first charge type from its current settings with no change in behaviour. CS then contacts the sites using the renames from those tickets.

If we go with 1, the plan changes: a one-step "turn on" that copies today's settings, and a test proving the totals don't change.

## Evidence

* `app/Models/ServiceChargeSettings.php` (today's settings); `resources/views/emails/basketsummary.blade.php:38` and `app/Printers/OrderReceiptPrinter.php:540` ("gratuity" means the tip).
* ID-8691; TRY-9061, TRY-8953, TRY-11494, TRY-12119.
* Deck decision log: "Operator decides: guest-facing label, house share, tax treatment".

## Done when

* The decision is written up: question, options, decision, why, who decided and when.
* Anyone affected has seen it, and the brief, options map and PRD reflect it.

## Status after the MoSCoW meeting (9 Dec 2026)

Still open, and still needed by M1 and M4. Recommendation unchanged; "off by default" (decision 09) applies only to sites with no service charge today.
