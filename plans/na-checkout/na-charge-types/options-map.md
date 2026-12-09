A living map of the stages NA charge types could take. Only the **next** stage is planned in detail, in its PRD and product review. Everything further out is one line and a trigger: the evidence that would make us take that branch. A branch we never take costs nothing.

**How to use it**

* When a stage ships, check its signals against the triggers below. Plan only the branch the evidence picks.
* When a decision ticket adds, removes or changes a branch, update this map in the same week.
* Mark each branch: **Done**, **Next** (PRD written), **Open** (waiting on a signal) or **Dropped** (with why).

## Outcome

Operators label and treat a mandatory charge as a service charge, not a tip, with a house share, and guests see the same total online and in the spa.

## The map

```mermaid
flowchart TD
    O([Outcome: service charge and tip are separate, one total everywhere])
    V1["Stage 1: service charge type per site, off by default<br/>label, wording, one base, online, house share,<br/>package items, custom %"]
    O --> V1

    V1 -->|"legal: all-in pricing needed at pilot sites"| AI["All-in prices online"]
    V1 -->|"resort pilot asks for a facility fee"| FEE["Operator fee<br/>several charges per order"]
    V1 -->|"service-charge tickets on couples services"| CP["Couples services"]
    V1 -->|"operators ask"| HO["House share per offering"]
    V1 -->|"NA Tips ships; 7 prospects confirm the minimal export"| PAY["Combined payroll report<br/>(NA Tips Could)"]
    V1 -->|"payment modes ship automatic fees"| NS["Charge on no-show and late-cancel fees"]
    V1 -->|"3+ sites set up the same way"| PR["Presets by operating model"]
    V1 -->|"operators ask for flat amounts"| FX["Fixed-amount charge types"]
    V1 -->|"pilot works, no support issues"| G["Enable for every NA site"]

    classDef next fill:#dbeafe,stroke:#1d4ed8;
    classDef open fill:#f4f4f5,stroke:#71717a;
    class V1 next;
    class AI,FEE,CP,NS,PR,FX,G,HO,PAY open;
```

## Branches

Thresholds marked "to set" are agreed before the pilot starts, once we have a baseline.

| Branch | Status | Trigger | Where we see it | Source |
| -- | -- | -- | -- | -- |
| **Stage 1: service charge type per site** | Next | Product signs off the final PRD (MoSCoW Musts and Shoulds) | — | PRD, PMAX-23 to PMAX-27, decisions 08-09 |
| All-in prices online | Open | A pilot site is in a state that requires all-in prices (California SB 478 likely; needs verifying) | Legal answer, pilot list | PMAX-25, M2 card |
| Operator fee (several charges per order) | Open | A resort pilot asks for a facility fee. Not on the MoSCoW board | Pilot feedback | PMAX-28, decision 08 |
| Couples services | Open | Service-charge tickets on couples services (to set). Package items moved into stage 1 | CX tickets | PMAX-29, ID-8691 |
| House share per offering | Open | Operators ask for a different share on some offerings | Requests | PMAX-27 option 2 |
| Combined payroll report | Open | NA Tips ships, and the 7 prospects confirm the minimal export | NA Tips | Tips Could |
| Charge on no-show and late-cancel fees | Open | NA payment modes ships automatic fees | Payment modes options map | Payment modes brief, Q9 |
| Presets by operating model | Open | 3+ sites set up the same way | `charge_types` rows | Deck Part 3 |
| Fixed-amount charge types | Open | Operators ask for a flat charge type (ID-5000 asked for % or $ in the modal: that part is stage 1, S3) | Requests | ID-5000 |
| Enable for every NA site | Open | Pilot: mismatches 0, no reporting errors for (to set) weeks | Signals below | — |

## Signals stage 1 must collect

* Charge types per site and their settings over time
* Online vs in-spa total mismatches
* Charges changed after payment
* House share amounts
* How many sites leave the service charge off
* Custom % use in the staff modal
* Service-charge CX tickets

## Related

* Kickoff deck: NA guest checkout (2027 Q1)
* PRD: NA charge types PRD (stage 1)
* Decisions: PMAX-23 to PMAX-29
