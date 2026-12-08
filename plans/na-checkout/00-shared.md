# NA guest checkout: shared context for all three projects

Source: `sources/2027Q1-NA-guest-checkout-deck.pdf` (product working doc, 5 Nov 2026), Part 0 and appendix.
Umbrella Linear project: https://linear.app/trybe/project/na-guest-checkout-tips-deposits-and-service-charge-06792f866529
Projects: NA Tips (P-PMAX-484), NA payment modes (P-PMAX-485), NA charge types (P-PMAX-486).

## How NA spas take money, by segment
- Hotel / resort spas: card guarantee at booking, pay at checkout or charge to room. Automatic service charge common (~65%, usually 18-22%). Paper bill folder for tip + signature. [E]
- Day spas: card to hold, tiered late-cancel fees (50% then 100%). Voluntary 15-20% tip at checkout. [E]
- Bathhouses / thermal: often prepaid online. No checkout moment, so tips rely on exit gates, auto-charging the card on file, or gratuity in the price. [E]
- Med-spas: fixed non-refundable deposits. [E]
- Canada: tipping expected; Quebec has its own rules on tip prompts. [E]
- One model won't fit: payment timing decides where tips and service charges can happen, so it probably needs setting per offering, not per site. [H]

## Guest money journey (stage → which project)
Book online (2, 3) · Guarantee / deposit (2) · Cancel / no-show (2) · Arrive & treatment (1) · Bill / checkout (1, 3) · Tip (1) · Payout & payroll (1, 3) · Reporting & ledger (2).

## Regulatory guardrails (verify with legal)
1. Service charge ≠ tip: mandatory = service charge (wages, often taxable); only voluntary, guest-set amounts are tips. [E]
2. Disclosure varies by state (NY, MA, WA, HI). [E/V]
3. All-in pricing: CA, MN, MA, CO require mandatory fees in the first price shown; FTC fee rule likely covers spa + stay packages. [E/V]
4. Tips belong to staff (FLSA); card-fee deductions from tips banned in CA, PA, MA, BC; ON allows the card fee only. [E]
5. "No tax on tips" 2025-2028 covers massage therapists and skincare; only voluntary tips; W-2s report tips separately. [E]
6. Employer FICA tip credit (IRC 45B) extended to spas: needs accurate tip records per employee. [E]
7. Canada: ON/BC/QC treat mandatory service charges as tips for staff; GST/HST applies to service charges, not tips; Quebec tip % on pre-tax price with equal no-tip/custom options. [E]
8. Card-on-file charges need consent and a disclosed policy; surcharging restricted in several states. [E/V]
9. "Auto-gratuity" with a house share is a service charge in law: write requirements in those terms. [H]

## Decided (deck decision log, 5 Nov 2026, Nufar)
- US and Canada in scope together.
- Payment-provider integrations are a dependency, not in scope.
- One enterprise prospect informs but doesn't define requirements.
- Compliance is the operator's responsibility; Trybe makes it configurable and says so.
- Opinionated defaults: presets by operating model, operator-owned choices, fixed Trybe guardrails.

## Defaults, operator choices, guardrails (deck proposal [H])
- Defaults: tips separate from service charge; tip prompts 18/20/22% + custom + no tip, on the pre-tax price; tips split by service value; service charge off by default in NA; payment mode by segment (guarantee for resort and day spas, prepay for bathhouses); tiered cancellation 50% inside 48h, 100% inside 24h, shown and accepted at checkout.
- Operator decides: guest-facing label, house share, tax treatment, online price vs added at checkout, disclosure text, fee levels and windows, which terminals and offerings prompt for tips.
- Fixed guardrails: tips always optional, never pre-selected; charge type stored apart from its label; preview of the consequence before saving; audit log of setting changes; timestamped policy acceptance.

## Responsibility copy (deck appendix, draft)
Settings banner, preset note, label field, house share, cancellation policy, first-setup acknowledgement (timestamped), sales line. Full text on the appendix slide.

## Shared open questions
- Q1-Q2 capacity: discovery only, or discovery + Wave 1 build (gates all three).
- Size of prize vs payment providers and integrations (Vitally, HubSpot closed-lost tagging).
- Internal definitions of service charge vs tip vs fee.
- Baselines for every measure before build.

## Build shape (all three)
Per "New work in shop" in ~/.claude/CLAUDE.md: each project is a shop module with contracts, a provider and MySQL tables, off until a site setting turns it on. See each brief's "Shape of the build".
