---
name: staged-project
description: Take a project from a kickoff deck, PRD or brief to an approved plan and build. Two tracks - staged (unknown or big, the way AYM Packages was run - decision tickets, a v1 prototype behind a flag, narrated videos, an options map and a one-screen stage pitch for product review) or defined (outcome already fixed - decision tickets, one PRD for the whole project, a prototype and videos as drafts for product review, then shaping into slices and the real build). Use when Lewis hands over a deck or PRD and asks to plan, scope, split, prototype or pitch a project, or names one of these steps ("make the decision tickets", "write the options map", "stage pitch", "product review ticket").
---

# Staged project

Plan in stages without committing to the whole thing. Only the **next** stage is planned in detail;
everything further out is one line and a trigger on an options map. The worked example is the
**AYM: Packages** project in Linear (team Profitus Maximus):

| Artifact | Example |
|---|---|
| Decision ticket | [PMAX-13](https://linear.app/trybe/issue/PMAX-13) "Does v1 need the 3-item cap?" |
| Options map | [AYM: Packages options map](https://linear.app/trybe/document/aym-packages-options-map-1b998c328de2) |
| Stage pitch / product review | [PMAX-20](https://linear.app/trybe/issue/PMAX-20) |
| Pitch template | [Template: stage pitch](https://linear.app/trybe/document/template-stage-pitch-6f16d4798dad) |
| Prototype | trybeapp/trybe draft PR #3177, not for merging |

Read those before writing your own: the tone (short sentences, plain words, a recommendation on
every question) matters as much as the structure.

## Two tracks

Pick one at the end of phase 1 and write it in the brief's `Track:` line. The criteria are in
`defined.md`.

- **Staged:** the right thing to build is still uncertain, or it's big. Plan only the next stage,
  prototype it, pitch it. The path below.
- **Defined:** the outcome is fixed (law, a commitment, decided defaults), nothing found would change
  the shape, and it fits one appetite. One PRD for the whole project, with decision tickets, a
  prototype and videos as drafts for product review; shaping and the real build after sign-off.
  See `defined.md`.

A project can be both: v1 defined, later stages staged. Move it to staged if the build turns up a
real unknown.

## The path (staged track)

Each phase has a reference file in this folder. Do them in order; the **gate** is where Lewis
decides, so stop there and ask.

| # | Phase | Output | Gate (Lewis's job) | Reference |
|---|---|---|---|---|
| 0 | Scaffold | `/home/user/trybe/.scratch/<slug>/` | Name the project and slug | `bash scaffold.sh <slug> "<Project name>"` |
| 1 | Explore | `00-brief.md`: what the deck asks, evidence, what the code does today, gaps, track | Confirm the split, the track and the v1 candidate | `explore.md` |
| 2 | Decide | `decisions/NN-*.md` drafts, then Linear tickets labelled Decision | Answer each ticket (pick an option) | `decisions.md` |
| 3 | Prototype | A branch with v1 behind a flag, seeded demo data, tests | Steer anything the build turns up | `prototype.md` |
| 4 | Videos | `videos/*.mp4`, one user story each | Watch and approve | the `story-videos` skill |
| 5 | Pitch | Options map doc + stage pitch issue, videos uploaded | Approve, then hand to product | `review.md` |
| 6 | Build spec | The PRD rewritten as requirements for the approved stage | — | `review.md` (After approval) |
| 7 | Shape into Linear | Design and engineering tickets, milestones, estimates, cycles, customer needs | Lewis checks the board and the cycle load | `linear-setup.md`, `engineering-tickets.md` |

Several projects from one deck (e.g. `plans/na-checkout/README.md` in this repo): scaffold one slug per
project, share one `00-shared.md` for context that applies to all, and keep one options map each.

## Rules

- Drafts live in `.scratch/<slug>/` (gitignored in trybe, opens in the Claude app). Publish to
  Linear only when Lewis asks in the current conversation; until then show him the drafts.
- Every decision ticket recommends one option and says what changes in the plan if it's taken.
- Mark claims from the deck as the deck tags them: evidence, hypothesis, or needs verifying
  (legal, engineering). Don't upgrade a hypothesis to a fact because the code seems to agree.
- On the staged track the prototype is evidence for the pitch, not the build. Its PR says "prototype, not for merging".
- Customer names, revenue figures and anything from production data stay in Linear and `.scratch/`,
  never in this repo or the trybe repo.
- Prototypes and builds follow "New work in shop" in `~/.claude/CLAUDE.md`: data on the
  document it describes, MySQL only where it gains from relations, contracts behind a service provider, small hook points in existing code, off by default.
  The brief's "Shape of the build" says how before anything is built.
- Plans and pitches are estimated as appetites ("about two weeks of AI-assisted work"): if it
  doesn't fit, cut scope. Tickets get T-shirt sizes (S to XL, never XS), as in `linear-setup.md`.
- Projects, tickets and milestones in Linear follow `linear-setup.md`: design tickets in the
  squad's team with the `Design` label and the designer's structure (prototype link first),
  outcome milestones in order (MoSCoW stays as labels), later milestones in Backlog, every ticket
  estimated.
- Engineering tickets follow `engineering-tickets.md`: a plain "why" first, behaviour as rules,
  notes on traps checked in the prototype or today's code, checks that can fail. The prototype's
  class names are "where to look", never requirements. To bring an existing project's tickets up
  to this, use the `flesh-out-project` skill.
