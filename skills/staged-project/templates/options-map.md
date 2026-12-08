A living map of the stages <Project name> could take. Only the **next** stage is planned in detail, in its own stage pitch. Everything further out is one line and a trigger: the evidence that would make us take that branch. A branch we never take costs nothing.

**How to use it**

* When a stage ships, check its signals against the triggers below. Write a stage pitch only for the branch the evidence picks.
* When a decision ticket adds, removes or changes a branch, update this map in the same week.
* Mark each branch: **Done**, **Next** (pitch written), **Open** (waiting on a signal) or **Dropped** (with why).

## Outcome

[One line, from the deck.]

## The map

```mermaid
flowchart TD
    O([Outcome: ...])
    V1["Stage 1, v1: ...<br/>pitch ticket"]
    O --> V1

    V1 -->|"trigger"| B1["Branch<br/>ticket"]
    V1 -->|"trigger"| B2["Branch"]
    V1 -->|"pilot works, no support issues"| G["Enable for every site"]

    classDef done fill:#d2ffe0,stroke:#1f6f43;
    classDef next fill:#dbeafe,stroke:#1d4ed8;
    classDef open fill:#f4f4f5,stroke:#71717a;
    class V1 next;
    class B1,B2,G open;
```

## Branches

Thresholds marked "to set" are agreed before the pilot starts, once we have a baseline.

| Branch | Status | Trigger | Where we see it | Source |
| -- | -- | -- | -- | -- |
| **Stage 1: v1** | Next | Product approves the pitch | — | [pitch] |
| Enable for every site | Open |  |  |  |
|  | Open |  |  |  |

## Signals v1 must collect

* 

## Related

* Kickoff deck: 
* Stage 1 pitch: 
* Build spec: 
* Decisions: 
