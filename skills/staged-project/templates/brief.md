# <Project name>: brief

Source: [deck or PRD, date, owner]
Track: [staged / defined / v1 defined, later staged]: [one sentence why, per defined.md]
Status: draft, for Lewis to confirm the split, the track and v1

## The ask in one paragraph

[What the source wants to change and for whom, and the outcome it measures.]

## Evidence

[Bullets, each tagged as the source tags it: [E] evidence, [H] hypothesis, [V] needs verifying. Include
numbers you checked yourself and how.]

## Today in the code

[What Trybe does now in each area the ask touches, with path:line references, flags and settings, and
tests that cover it.]

## Shape of the build

- **New data:** [what v1 stores, and on which Mongo document; a MySQL table only if it gains from relations, and why]
- **Mongo to MySQL:** ["none", or a small collection this feature owns that clearly gains from moving, and its cost]
- **Module:** `app/<Feature>/` with contracts [list], provider, facade [only if several call sites]
- **Hook points in existing code:** [each existing class touched, and the one-line seam]
- **Switch:** [the flag or setting, off by default]

## Split (if more than one project)

| Project | Outcome | Stands alone because | Depends on |
| -- | -- | -- | -- |
|  |  |  |  |

## v1 candidate

- **In:** [the smallest slice that moves the measure]
- **Later stages:** [Should and Could items, each a future branch on the options map]
- **Out:** [the source's Won't items]
- **Appetite:** [e.g. about two weeks of AI-assisted work]

## Open questions

| # | Question | Kind | Owner | Blocks v1? |
| -- | -- | -- | -- | -- |
| 1 |  | Decision / Engineering / Legal / Commercial |  |  |

## Signals v1 must collect

[What v1 stores or reports so the next stage can be chosen from evidence.]

## Videos to record

1. [Persona] [does what] ([~length])
