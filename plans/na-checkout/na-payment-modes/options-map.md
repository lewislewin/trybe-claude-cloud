A living map of the stages NA payment modes could take. v1 is planned in full in its PRD; everything after it is one line and a trigger: the evidence that would make us take that branch. A branch we never take costs nothing.

**How to use it**

* When v1 ships, check its signals against the triggers below. Plan only the branch the evidence picks.
* When a decision ticket adds, removes or changes a branch, update this map in the same week.
* Mark each branch: **Done**, **Next** (PRD written), **Open** (waiting on a signal) or **Dropped** (with why).

## Outcome

Operators choose how each offering is paid for, without a tech ticket, and fees for late cancellations and no-shows are collected rather than lost.

## The map

```mermaid
flowchart TD
    O([Outcome: the right payment mode per offering, fees collected])
    V1["v1: mode per offering, site default self-serve,<br/>policy accepted and stored"]
    O --> V1

    V1 -->|"no-show / late-cancel baseline set; Adyen confirms no-show charges"| F["Stage 2: automatic tiered fees<br/>to the saved card"]
    F -->|"with fees"| SC["Guest self-cancel with a deposit<br/>(refund inside window)"]
    F -->|"with fees"| PP["Policy text per mode"]
    V1 -->|"group bookings ask"| GD["Group deposits, longer windows"]
    V1 -->|"operators ask"| CC["Cancel to credit"]
    V1 -->|"yield work ships"| PK["Peak-time payment rules"]
    V1 -->|"pilot works, no support issues"| G["Enable for every site"]

    classDef next fill:#dbeafe,stroke:#1d4ed8;
    classDef open fill:#f4f4f5,stroke:#71717a;
    class V1 next;
    class F,SC,PP,GD,CC,PK,G open;
```

## Branches

| Branch | Status | Trigger | Where we see it | Source |
| -- | -- | -- | -- | -- |
| **v1** | Next | Product signs off the PRD | — | PRD, PMAX-22, PMAX-35 to PMAX-38 |
| Stage 2: automatic tiered fees | Open | Baseline of cancellations and no-shows per mode; Adyen accepts the no-show transaction type | v1 signals; Dan | ID-8768, ID-8806 |
| Guest self-cancel with a deposit | Open | With fees | — | PMAX-37 |
| Policy text per mode | Open | With fees | — | PMAX-38 |
| Group deposits, longer windows | Open | Group bookings ask | Requests | Deck Part 2 |
| Cancel to credit | Open | Operators ask | Requests | Deck Part 2 |
| Peak-time payment rules | Open | Yield work ships | — | Deck Part 2 |
| Enable for every site | Open | Pilot: no support issues for (to set) weeks | Signals below | — |

## Signals v1 must collect

* Mode per offering and changes over time; bookings by mode
* Deposits taken; guarantees saved and later charged
* Policy acceptances
* Cancellations and no-shows per mode (the baseline for fees)
* Tech tickets to switch mode

## Related

* Kickoff deck: NA guest checkout (2027 Q1)
* PRD: NA payment modes PRD (v1)
* Decisions: PMAX-22, PMAX-35 to PMAX-38
