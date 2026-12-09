<!-- Linear: https://linear.app/trybe/issue/PMAX-29 -->
# Couples services and package items: v1 or later?

## Question

Should v1 fix the service charge on couples services and on treatments inside packages?

## Why it matters

* **Known bugs.** ID-8691 says the service charge doesn't work with couples services. In packages, the rate is looked up on the package, so a treatment's own rate never applies.
* **Size.** Packages spread the charge by revenue weights. Changing that touches package revenue allocation, which the AYM Packages work also uses.

## Options

1. **v1.**
   * For: fixes complaints at hotel spas, where couples and packages are common.
   * Against: adds about a week, and overlaps with packages work.
2. **Later, as its own stage.**
   * For: v1 stays focused.
   * Against: hotel spas with packages keep today's behaviour.

## Recommendation

Option 2, unless a pilot site's main use is packages.

If we go with 2, the plan changes: nothing; on the options map as "Couples and packages".

## Evidence

* `app/Basket/BasketServiceChargeService.php:239-272, 491`; `tests/.../BasketServiceChargeServiceTest.php:667-920` (couples).
* ID-8691.

## Done when

* The decision is written up: question, options, decision, why, who decided and when.
* Anyone affected has seen it, and the brief, options map and PRD reflect it.

## Status after the MoSCoW meeting (9 Dec 2026)

Split. Package items are a Should: each treatment at its own rate in v1. Couples services: no sticky, so later (trigger unchanged).
