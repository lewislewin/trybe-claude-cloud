# Shaping into Linear: projects, tickets, milestones

How a project is set up in Linear once its tickets are written. The `issues` skill writes each
ticket's content; this file sets everything around it: teams, milestones, labels, priority,
estimates, cycles, links. The worked example is the NA guest checkout projects (NAEX: Tipping,
NAEX: Service Charge, NAEX: Deposits) as set up on 10 Dec 2026, with AYM: Packages for the
milestones.

Publish only when Lewis asks in the current conversation, as everywhere in this skill.

## Projects

- **Name projects with the words the team already uses**, the section names on the MoSCoW board
  ("Tipping", "Service Charge", "Deposits"), not names made up while splitting an epic ("Charge
  Types", "Payment Modes"). Prefix them with the epic's short name (`NAEX: `).
- **Teams:** the squad's team (Profitus Maximus) only. Design tickets live in it too (see
  below), so the Design team isn't added to the project.
- **Status follows the stage:** Discovery while decisions are open, Shaping once they're settled
  and design is under way, then Building, Rolling out, Released. The parent project is started
  as soon as any child is.
- **Dates:** start and target come from the milestones (target = Released). The parent spans
  its children. Order sibling projects in the order the team agreed to ship them.
- **Priority:** set it on every project, from the agreed order.
- **Description and docs stay in step:** the PRD, options map and reconciliation are project
  documents, linked in one "Planning docs" line near the top of the description. When the scope
  changes, the description's scope section changes in the same pass.

## Milestones: outcomes, in the order they happen

Milestones say what happens in what order, each named for what's true once it's done. MoSCoW is a
scoping tool: it stays in the PRD and the review, and on tickets as labels, not as milestones.
AYM: Packages is the example, as set up on 11 Dec 2026:

| Milestone | Holds | Done when |
|---|---|---|
| Discovery | Decision tickets and the product review | Decisions settled, review signed off |
| Shaping | Design tickets | Designs agreed with engineering |
| Pilot-ready | The Musts | A pilot site can switch it on (behind the switch, off by default) |
| Pilot live | Pilot tickets: pick sites, worked examples, help guide, switch on | On for the pilot sites, and someone reads the signals each week |
| *the next outcome* (AYM: "Quiet slots and dashboard") | The Shoulds | Named for what they add |
| Later | The Coulds, no date | Picked up only when the pilot or the options map gives a reason |
| Released | The release ticket | Available to every site that wants it |

- Name the middle milestones for the project's own outcomes. Each milestone's description says
  in one sentence what "done" means.
- Every ticket is on exactly one milestone. Later stays, even when empty.
- Linear's API can't reorder milestones. Create them in order. To reorder existing ones, rename
  them in place and move the tickets to match.

## Design tickets

The designer's structure (Rachel, 10 Dec 2026). Follow it exactly.

- **In the squad's team, not the Design team.** The Design team has no cycles, so a ticket there
  drops out of the sprint. A design ticket is a PMAX ticket with the `Design` label, "Design: " at
  the start of its title, and the MoSCoW label of the story it serves. Design's load across
  squads is a filter on the `Design` label.
- **It blocks the build tickets it designs** (`blocks`), and it's in a cycle like any other
  ticket, on the Shaping milestone.
- **The description, in this order:**

  ```
  **Prototype:** [trybeapp/trybe#NNNN](https://github.com/trybeapp/trybe/pull/NNNN)

  ## Problem
  2 to 3 sentences: what staff or guests can't do today, or get wrong, and why it matters.

  ## Goal
  1 to 2 sentences: what's true once it's done.

  ## Success
  Bigger tickets only (L or more, guest-facing, or about money): one line on what good looks
  like, plus anything engineering needs to track.

  ## Checklist
  - **Rough design time:** N days (S about 1, M about 2, L 3 to 4), matching the estimate.
  - **A better way than the existing pattern?** Name the pattern it would reuse. We don't have
    to change it, but if we can improve it we should.
  - **Works the same everywhere it should?** Every place the same thing appears (till, exit
    gate, card reader, receipts, emails, guest checkout, order page, reports) and what must match.
  - **Overlaps:** tickets that overlap or could change this one, across sibling projects too,
    and the order to design them in. Relate them, and order the tickets to match.
  - **Open questions:** short questions, answered TBC.

  >>> Prototype notes and screens
  Screenshots, videos, what the prototype got wrong, the MoSCoW sticky, decision tickets.
  >>>
  ```

- Short and plain. Put **TBC** rather than guessing: copy, placement or behaviour that only the
  prototype chose is a starting point, not a decision.
- Say where staff **see** the result of each calculation (a split, a charge per package item),
  not only how it's built.
- The designer adds gaps as comments rather than editing the ticket. Fold each one back into
  this file.

## Engineering tickets

- **The description follows `engineering-tickets.md`**: a plain "why" first, behaviour as rules,
  notes on traps checked in the prototype or today's code, checks that can fail, and Agent notes
  as "where to look".
- In the squad's team, labels `Feature` plus one MoSCoW label (`Must`, `Should` or `Could`; the
  MoSCoW group is single-select).
- **Decision tickets carry `Decision` only**, never a MoSCoW label. Answered ones are Done;
  obsolete ones are Canceled with a comment saying why.
- **Blockers:** set `blockedBy` for every real dependency the ticket's text names (a table,
  splitter or setting another ticket adds; copy from a design ticket). Check each ticket that
  shows a value against the ticket that stores it.
- **Across sibling projects:** relate tickets that change the same screens. When two sibling
  PRDs disagree, write one decision ticket, related to the tickets on both sides, with options and
  a recommendation. Don't let both PRDs ship as written.

## Priority, estimates, cycles, statuses

- **Priority:** Must High, Should Medium, Could Low. Open decisions and the product review High.
- **Estimates:** T-shirt sizes, S=2, M=3, L=5, XL=8. S is the smallest; never XS. Estimate with
  AI assistance: read every ticket (description and relations) and size engineering for
  AI-assisted build plus review and QA, design for a designer (the design ticket's "rough
  design time" matches it). One line of reason each. Split an
  XL before it goes in a cycle. Open decisions and reviews are S. Give Lewis the totals per
  project (design and engineering apart).
- **Cycles** (the squad's are monthly): open decisions, reviews and conflict tickets go in the
  current cycle. Build tickets go in cycles by the agreed project order, sized by the estimate
  totals. Say when a cycle looks overfull rather than quietly spreading it.
- **Statuses: Todo means ready to pull, Backlog means not committed yet.** Only the current
  milestone's tickets are Todo, in a cycle. Later milestones' tickets stay in Backlog, with no
  cycle, until the milestone before them is done. Then the team's "ready to pull" view never shows
  a Should while Musts are left. Design tickets go in the cycle before the build tickets they
  block.
- **Real dependencies are `blockedBy` relations.** Don't add gate tickets ("Musts done") to hold
  a group back: Backlog does that.

## Customer needs

Attach the customer requests behind the project (the `ID-` issues) as customer needs on the
project: customer, one line on what they asked for, the `ID-` issue as the source, Important
when they're a pilot candidate. Linear links one source URL once per project, so a second need
from the same `ID-` issue names it in the text instead. Leave out requests that turn out not to
be about this project.

## Gotchas

- `save_issue` responses can echo the issue as it was before the update. Check with
  `list_issues` (fields `status`, `priority`, `estimate`, `projectMilestone`, `cycleId`,
  `labels`) rather than trusting the response, and re-apply only what didn't land.
- Don't move tickets between teams: the identifier changes each time. Create them in the right
  team.
- There's no delete: cancel a stray ticket with a comment and take it out of the project.
- Responses echo full descriptions. For more than a handful of updates, hand an exact list to a
  subagent and have it verify with `list_issues`.
