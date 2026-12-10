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
- **Teams:** the squad's team (Profitus Maximus) leads, and the Design team is added to every
  project that has design work. Add it **before** creating or moving a design ticket: a ticket
  in a team that isn't on the project loses its project.
- **Status follows the stage:** Discovery while decisions are open, Shaping once they're settled
  and design is under way, then Building, Rolling out, Released. The parent project is started
  as soon as any child is.
- **Dates:** start and target come from the milestones (target = Released). The parent spans
  its children. Order sibling projects in the order the team agreed to ship them.
- **Priority:** set it on every project, from the agreed order.
- **Description and docs stay in step:** the PRD, options map and reconciliation are project
  documents, linked in one "Planning docs" line near the top of the description. When the scope
  changes, the description's scope section changes in the same pass.

## Milestones: stages and MoSCoW together

Every project gets these seven, with target dates:

| Milestone | Holds | Done when |
|---|---|---|
| Discovery | Decision tickets and the product review | Decisions settled, review signed off |
| Shaping | Design tickets | Designs agreed with engineering |
| Build: Musts | Engineering tickets labelled Must | Every Must built, behind the switch, off by default |
| Build: Shoulds | Engineering tickets labelled Should | The Shoulds built |
| Coulds | Tickets labelled Could (no date) | Picked up only if time allows |
| Rolling out | Pilot tickets | On for pilot sites, feedback collected |
| Released | Release tickets | Available to every site that wants it |

Every ticket is on exactly one milestone. Coulds stays, even empty, so the board shows the lane.
This gives the Gantt-style view (AYM: Packages is the example): stages left to right, with the
Must / Should split visible inside the build.

## Design tickets

- **In the Design team (`DES-`), inside the project.** Create them there; don't create them in
  the squad's team and move them (moving changes the identifier). Design's work is then visible
  across squads, and design PRs carry `DES` in their branch names.
- **The prototype link is the first line**, before anything else:
  `**Prototype:** [trybeapp/trybe#NNNN](https://github.com/trybeapp/trybe/pull/NNNN) (working code on GitHub you can pull into your own design prototype)`.
  The designer pulls that code to design from, and Claude reads it when given the ticket.
  The videos and screenshots further down stay too.
- Then: what to design, questions to settle, done when, the provisional design (screens from
  the prototype, "starting point, not the design"), what the prototype got wrong, references.
- Say where staff **see** the result of the behaviour, not only how it's built: for every
  calculation (a split, a charge per package item), which screen or report shows it. Designers
  flag the gaps as comments; fold each one back into this file.
- Labels `Design` plus the MoSCoW label of the story it serves. Estimates are for a designer.
  The Design team has no cycles: leave the cycle empty.

## Engineering tickets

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
  AI-assisted build plus review and QA, design for a designer. One line of reason each. Split an
  XL before it goes in a cycle. Open decisions and reviews are S. Give Lewis the totals per
  project (design and engineering apart).
- **Cycles** (the squad's are monthly): open decisions, reviews and conflict tickets go in the
  current cycle. Build tickets go in cycles by the agreed project order, Musts before Shoulds,
  sized by the estimate totals. Say when a cycle looks overfull rather than quietly spreading it.
- **Statuses:** a ticket in a cycle is Todo; the rest Backlog. Design tickets due in Shaping are
  Todo.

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
- There's no delete: cancel a stray ticket with a comment and take it out of the project.
- Responses echo full descriptions. For more than a handful of updates, hand an exact list to a
  subagent and have it verify with `list_issues`.
