# <Project name>: PRD

Brief: `00-brief.md` · Track: defined · Linear: [project]
Status: Draft, for product sign-off. Slices below are a first guess; they're cut properly after sign-off (shaping).

## Outcome

[One paragraph: what changes for whom, and the measures it moves.]

## Decided

| # | Question | Answer | Source |
|---|---|---|---|
| 1 | [question] | [answer] | [deck slide / decision log / ticket / Lewis, date] |

Open decision tickets (if any): [links]. The build doesn't start the slices they block until they're answered.

## Requirements

[Numbered, testable statements, grouped by user (operator, staff, guest). Each says what happens, not how.]

## Shape of the build

- **Module:** `app/<Feature>/`: contracts, implementations, provider, facade only if several call sites.
- **Storage:** [fields on Mongo documents, with casts; MySQL tables only where they gain from relations: columns, indexes, ids pointing at Mongo records].
- **Hook points in existing code:** [file:line, what it asks the contract]. Count: [n].
- **Switch:** [site setting / flag], off by default. Off path: [what proves nothing changes].

## Slices

| # | Slice | Delivers | Tests | Video |
|---|---|---|---|---|
| 1 | Module skeleton and switch | Contracts, tables, provider, setting; nothing changes with it off | Off-path test | — |
| 2 | [slice] | [what a user can do] | [feature tests] | [story] |

## Not in this build

| Item | Trigger to start it |
|---|---|
| [later item] | [signal or ask] |

## Signals

[What v1 records so the next decision has data.]
