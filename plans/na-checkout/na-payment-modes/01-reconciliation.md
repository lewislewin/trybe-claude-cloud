# NA payment modes: reconciliation with the MoSCoW meeting (9 Dec 2026)

Sources: the "US Expansion MOSCOW" meeting (summary, transcript 14:51-15:13 and the shared-screen screenshots of the Miro board), yesterday's `00-brief.md`, `prd.md`, `options-map.md` and `decisions/01-05`, and the prototype (draft PR #3184, branch `prototype/na-payment-modes`).
Not read: the Linear decision issues PMAX-22 and PMAX-35 to PMAX-38, and the Linear PRD and options-map documents. The Linear connector wasn't authorised in this session. The decision files here are copies of those issues' text from yesterday.

## The board: Deposits & cancellation fees

The lanes as they stood at 15:13, read from the screenshots. The coordinator's count, Must 2 / Should 3 / Could 3 / Won't 1, matches.

| Sticky | Lane | Evidence on the sticky | Yesterday's PRD | Decisions | Prototype (#3184) | Change |
|---|---|---|---|---|---|---|
| Let guests pay part of the price upfront (partial deposits) | **Must** (moved up from Should) | Strong: 4 sites asked for % deposits; workshops say 50% or a set %; competitors have it | Covered: deposit % or fixed per offering | 01 | Covered, end to end: % (half-up) or fixed (capped at the price), per offering or as the site default | Keep. A new deposit now defaults to 50%, the usual one. |
| Take deposits off the bill at checkout (automatically) | **Must** | Medium. The sticky says "Today: money paid up front already counts against the total. Partial deposits don't exist yet." | Covered: "deposit applied to the bill (already true)", decision 5 "no ledger change" | — | Covered: the deposit is an ordinary payment on the order. Staff see "Pay $45.00" for the rest. The ledger books the $45 as a Deposit line, redeemed when revenue is recognised (seen in the dev stack). | No build. It comes with partial deposits. Dan to confirm one case: a 50% deposit, the rest paid on the day, and Deposits Held back to zero. |
| Charge tiered late-cancel and no-show fees automatically | **Should** | Strong: two operators asked, one of them a lost deal; competitors have it; the NA team says 2 use it all the time, 3 sometimes | Not in v1: stage 2 | 03, 04 (stage 2 parts) | Not built | **Conflict.** The board says Should, but nobody discussed it aloud and the Granola summary leaves it out. The coordinator's brief says keep it as stage 2. Recommendation: stage 2, first after v1, with its trigger (below). It isn't minimal or quick: it needs Adyen's no-show transaction type (unverified), relaxes three guards in cancel and no-show, and needs a tiered fee policy that nobody has written. **Open question for Rachel/Nufar.** |
| Automatically take a deposit for group bookings | **Should** (moved up from Could) | Medium: no operator request; workshops say deposits are usually only for groups; the NA team uses it at 2 sites all the time, 2 sometimes, 1 hardly ever | Not in v1 ("Later: group deposits") | — | Missing | **Added to v1.** A site setting: on by default for sites with payment modes, 5+ guests, 50% (the meeting: "on by default, then the operator can turn it off"; threshold plus %). The operator changes it or turns it off. Built in the prototype. |
| Default payment mode by segment | **Should** | Medium: workshops say card guarantee at hotels and resorts, prepay at bathhouses; "segment map doesn't confirm it" | Covered: the site default, self-serve, folds in ID-8609 | 01 | Covered: site default with a staff UI and `PUT payment-modes/default`. With none set it falls back to today's switch, so nothing changes. | Keep. "By segment" means only this site default (see below). |
| Pre-fill cancellation terms for operators to confirm | **Could** (down from Should) | Medium: one operator asked; 24 of 51 sites charge a saved card | Not in v1 | — | Not built | Later. Trigger: more operators ask, or stage 2 fees are built (fees need a policy to point at). The meeting's shape: a site-level default copied into each new offering. |
| Turn a timely cancellation into account credit | **Could** | Weak: one operator asked | "Later: cancel-to-credit" | — | Not built | Later, unchanged. Trigger: operators ask. |
| Give groups a longer cancellation window | **Could** | Weak: no operator; one example policy | "Later: group deposits, longer windows" | — | Not built | Later. Split from group deposits, which moved up. Trigger: operators ask, or fees are built. |
| Apply stricter payment rules at peak times | **Won't** | Weak: no request | "Later: peak-time payment rules" | — | Not built | Won't. The meeting said it adds complexity for little impact and isn't NA-specific. Remove it from the options map's open branches. |

**Elsewhere on the board: two payment-modes stickies sit in the Tips & Bill splitting lanes.**

| Sticky | Lane | Evidence on the sticky | Yesterday's PRD | Prototype | Change |
|---|---|---|---|---|---|
| Set payment type for each offering, not per site (prepay, deposit, card guarantee or pay on the day) | **Must** (Tips lane, Nufar: Must) | Strong: 4 sites and ID-8609; workshop says payment type follows segment; one partial churn | Covered: per-offering mode, decision 01 | Covered: Payment tab on appointment and session types, API | Keep. This makes per-offering modes a **Must**, not just the basis of the Should. With "default payment mode by segment" (Should), it means: per offering is the Must, and the self-serve site default is the Should. |

"Record when a guest accepts a payment or cancellation policy" is in the **Won't (Q4)** lane of the Tips section. Its evidence is weak, no operator asked, and the sticky notes that Square has a policy checkbox. Yesterday's v1 included it (decision 05, PMAX-38): a required tick box and a `policy_acceptances` table. **Removed from v1** and from the prototype.

## Card guarantee: stays in v1

The meeting's Musts don't name it. It sits inside "Default payment mode by segment" (Should): "Card guarantee for resorts/day spas". In the transcript, Lewis says the per-offering modes are needed anyway: "if we're providing the ability to Prepay or to pay on the day with a card guarantee". Rachel adds that sites must "contact Trybe" today to make card guarantee their default.

- **It costs almost nothing.** Today's "authorise" is already a $0 card save with Adyen: Adyen is sent 0 and the card is stored (`AdyenBasketCheckoutService.php:356`). The prototype uses that path unchanged. No new Adyen work, and the $0 verification question is already answered for card saving.
- **What is still unverified with Adyen** is only the no-show transaction type, which matters for stage 2 fees, not v1.
- Removing it would cost more than keeping it. The site switch already offers it, so the site default must include it, and a per-offering mode list without it would be a step back for guarantee sites.

## "By segment": the site default only

Recommendation: no presets in v1. "By segment" is the site default the operator sets in the UI or onboarding sets through the API. The default stays today's behaviour, so there's no regression. Rachel worried that segments don't follow strong enough rules, and Mai asked what a wrong default costs; the answer was "not huge". Presets by operating model (the deck's "presets") and setting a default from a US address at onboarding are later options. Trigger: onboarding asks for them, or the payment-mode signal shows segments cluster.

## Existing decisions

| # | Decision | Status after the meeting | Answer / what's left |
|---|---|---|---|
| 01 | Where the mode is set (PMAX-35) | **Answered** | Per offering (a Must on the board, in the Tips lane), with a site default the operator sets in the UI and through an API, defaulting to today's behaviour. Lewis's words in the meeting; product kept it as Should. ID-8609 is folded in. |
| 02 | Mixed basket (PMAX-22) | **Still open** (product didn't discuss it) | Recommendation unchanged: each item pays its own share; vouchers and memberships are paid in full on their own line. Built that way. The group deposit fits it: it raises an item's share, never lowers it. |
| 03 | What a card guarantee covers (PMAX-36) | **Still open, v1 part small** | v1: as today, the card is saved for $0 and staff can charge up to the item's price; only the copy changes. Dan still to confirm that guarantee-only orders counting as "paid" don't break reports. The fee-cap part moves to stage 2. |
| 04 | Cancel with a deposit (PMAX-37) | **Still needed** | Partial deposits are now a Must. A part-paid order can't be self-cancelled today (`CancelBasketItemService::checkCancellable`), so turning deposits on switches off online cancellation for those orders. Recommendation unchanged: staff only in v1, and the guest is told "to cancel, call us"; refund inside the window goes with stage 2 fees. Product should sign this off, because it's a visible change. |
| 05 | Policy acceptance (PMAX-38) | **Obsolete for v1** | Its subject is Won't (Q4). v1 shows each item's "now and later" from Trybe's own wording, with the site's terms as today. Reopen with stage 2 fees, where consent to a fee policy matters. |
| new | Group deposit: default on or off, threshold, % | **New, open** | Recommendation: on by default for sites with payment modes, 5+ guests, 50%. See the open questions. |

## Build changes (prototype, PR #3223)

- Out: tick box, `policy_acceptances` table and model, `PolicyAcceptances` contract.
- In: `payment_mode_group_deposits` table, `GroupDeposits` contract and Eloquent repository, `GuestCount`, a group rule inside `BasketSplitter`, `PUT payment-modes/group-deposit`, a staff Group deposit block on Trybe Pay settings, and a group badge on the order card. Also a settings finder catalogue entry with an eval question.
- Kept: per-offering modes, the site default (UI plus API), partial deposits, card guarantee, and the staff order card.

## Open questions for Rachel / Nufar

| # | Question | Recommendation |
|---|---|---|
| 1 | Tiered late-cancel and no-show fees are in Should on the board but weren't discussed. In v1, or first after it? | **First after v1 (stage 2).** It depends on Adyen's no-show transaction type, three guards in cancel and no-show, and a fee policy nobody has written. Deposits are third priority and "contingent on a quick partial-deposit approach". Trigger: v1 live, a no-show and late-cancel baseline per mode, and Adyen's answer. |
| 2 | Group deposit on by default for every site that turns payment modes on? | **Yes**, as Rachel put it in the meeting. It only affects bookings of 5+ guests, and a prepaid item is never charged more. The settings page says it's Trybe's suggested default. |
| 3 | What counts as a group: 5 guests? 50%? | **5+ guests, 50%** as defaults: the board's group example (longer cancellation window sticky) is "five or more guests", and 50% is the usual deposit. The operator can change both. |
| 4 | Does the group deposit apply to bookings staff make, or only online? | **Online only in v1.** Staff already decide what to take on bookings they make. A suggested deposit on staff bookings is later, if operators ask. |
| 5 | Guests can't cancel online once they've paid a deposit (decision 04). Is "to cancel, call us" acceptable for v1? | **Yes**, until stage 2 fees decide what happens to the money. |
| 6 | Presets by segment? | **No, not in v1.** A site default only, set by the operator or onboarding. |

## Cross-project points

- **Charge types:** does the service charge apply to a deposit, or to a fee later? In v1 the deposit is a share of the item price, and the service charge is worked out on the order as today. Fees are stage 2, so this waits for the charge types definitions.
- **Tips, per-guest checkout** (trybeapp/trybe#3220, branch claude/na-tips-final): staff pay one guest's share on the order. No conflict with this prototype: payment modes doesn't change the staff payment modal. Its only order-page hook is the payment modes card in `Overview.tsx`, which reads the order's total paid, so per-guest payments count towards "paid so far". The two prototypes change no file in common on the order page: Tips changes `PaymentsSection.tsx` and adds `GuestPayments/` and `TipSplit/`; payment modes adds a line to `Overview.tsx`. Payment modes are per item and per-guest payments per guest: the build should show each guest's deposit already paid when staff pay that guest's share (design question).
- **Tips:** a deposit or prepay paid online leaves no checkout moment for a tip on that share. Tips at checkout still work on what's paid on the day, and post-visit tipping is a Could in Tips.
