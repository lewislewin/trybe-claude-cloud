<!-- Linear: https://linear.app/trybe/issue/PMAX-30 -->
# How is a shared tip split between therapists?

Reworked 9 Dec 2026 after the MoSCoW meeting, which made it a Must that the operator chooses the rule in settings.

## Question

When a tip is for more than one therapist (an order-level tip, or a tip on items two therapists
worked on), how is it divided? The meeting made it a Must that **the operator chooses** this in
settings. Which rules are offered, and which is the default?

## Why it matters

* **Payroll.** Today it's split evenly per item when the Tips report is read. A $20 tip on a $100
  massage and a $30 manicure pays each therapist $10. Some operators want that, but most of those
  who asked want it proportional.
* **Selling.** Rachel: operator control is what sells to NA operators; guests have little control today.
* **Trust.** CX told customers different things in October 2026. One stored rule, shown on the
  order and in the report, ends that.

## Options

1. **Site setting: by service value or even, defaulting to by value. Staff can change any single
   tip's split ("custom").**
   * For: covers "I just want it equal" and "Peter should get more" (the meeting's two cases).
     The board card itself says "defaulting to by price". Custom is per tip, where the reason
     ("the guest said it was all for Maria") actually is.
   * Against: doesn't offer a third rule some operators may ask for, such as fixed weights by role.
2. **As option 1, plus a site-wide "custom" rule: fixed shares per therapist or per role.**
   * For: covers pooled house rules.
   * Against: no operator asked for it, and it's a pooling rules engine, which the deck puts in Won't.
3. **As option 1, defaulting to even (today's behaviour).**
   * For: nothing changes for existing sites.
   * Against: keeps the cause of the complaints as the default for new NA sites.

## Recommendation

Option 1, default **by service value**. It matches the deck's default, the board card, how guests
think of a % tip ("20% of the massage"), and the exit gate, which already charges on item value.
"Custom" is the per-tip override staff already have, available whatever the rule.

Existing sites are unaffected: the setting only applies with the site's tip allocation switch on.
A site that wants today's behaviour picks Even.

If we go with 1, the plan changes: a `tip_allocation_settings` table (site, rule, who changed it),
a settings block on Service charge and tips, and the splitter picks the rule per site. Built on
`prototype/na-tips`.

## Evidence

* Miro card "Choose how a shared tip is split between therapists in settings": Strong, 5 sites,
  workshop "therapist keeps the tip", 3 competitors split by price; Nufar: Must.
* Meeting transcript, 14:35: operators should be able to choose an equal split, or a bigger share for the bigger
  service.
* `app/Reports/TipItems.php:421-448`: today's even split, checked.

## Done when

* The decision is written up: question, options, decision, why, who decided and when.
* Anyone affected has seen it, and the brief and PRD reflect it.
