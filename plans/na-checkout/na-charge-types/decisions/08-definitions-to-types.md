# Definitions to stored types: how many charge types?

Joint with NA Tips (its Must: "Decide definitions and labels for tip, gratuity, autograt and service charge").

## Question

Operators use four words: tip, gratuity, autograt and service charge. How many types does Trybe store, and which word maps to which?

## Why it matters

* **Storage and reporting follow the answer** (the arrow on the MoSCoW board). Payroll, tax and the house share differ by type.
* **Rework.** If we build for two and a third comes later, the same work happens twice (Lewis, 9 Dec).

## Options

1. **Two stored types: tip (voluntary) and service charge (automatic or mandatory). Autograt is a label on the service charge.**
   * For: autograt and a mandatory service charge have the same tax, payroll and house-share rules [needs verifying: IRS Rev. Rul. 2012-18]. One place to get right.
   * Against: a site can't report "autograt" apart from another service charge (no site has asked).
2. **Three: tip, autograt, mandatory service charge.**
   * Against: two types with the same rules; operators choose between them with nothing to tell them apart.
3. **Three: tip, service charge, operator fee (yesterday's PRD).**
   * Against: no sticky asked for the fee; it needs several charges per order.

## Recommendation

Option 1, built so a third type is cheap: the kind is a column, unique per site; each kind's rules live on the `ChargeKind` enum; the contract and the report take the kind. The operator fee later adds an enum case and a second charge on the order.

## Done when

* NA Tips and this project agree the mapping; the PRD's definitions table reflects it.
