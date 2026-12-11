---
name: flesh-out-project
description: Bring a project that's already in Linear up to the staged-project standard, so each engineering ticket can be picked up without re-deriving the plan. Adds a plain "why", behaviour as rules, notes on traps checked in the prototype or today's code, and checks that can fail, and puts the milestones and statuses in line. Use when Lewis asks to flesh out, firm up, tidy or make "ready to pick up" the tickets of an existing project (e.g. NAEX Tipping, Service Charge, Deposits), or asks whether a project's tickets have enough detail.
---

# Flesh out a project

Bring a project that's already in Linear up to the standard new projects get from the
`staged-project` skill. That standard is set by two files in `~/.claude/skills/staged-project/`.
Read both first:

- `engineering-tickets.md`: how an engineering ticket reads, what goes in and what stays out,
  and where the notes come from.
- `linear-setup.md`: outcome milestones, Backlog until the previous milestone is done, blockers
  as relations, and the Linear gotchas.

The worked example is the AYM: Packages Pilot-ready tickets (PMAX-102 to 115), done on
11 Dec 2026.

Publish to Linear only when Lewis asks in the current conversation. Until then, show him the
draft.

## Steps

### 1. Gather

- The project: `get_project` with milestones, its description and its documents (PRD, options
  map, reconciliation).
- Every ticket's full description and relations: `list_issues` for the project, then `get_issue`
  each. For more than about 15, hand an exact list to a subagent and have it return the
  descriptions to a file in the scratch folder.
- The prototype PR or PRs: the project description, or the design tickets' `**Prototype:**`
  line. Note the branch.
- The scratch folder: `/home/user/trybe/.scratch/<slug>/` if the project has one. Otherwise
  make one with the project's short name.

### 2. Sort the tickets

| Kind | What to do |
|---|---|
| Engineering (`Feature` plus a MoSCoW label) | The full pass below |
| Pilot and rollout | Add a "why" if it's missing. Leave the rest |
| Design (`Design` label) | Check it against the designer's format in `linear-setup.md`. Leave it unless it's missing a part |
| Decision | Leave it |

Start with the tickets in the current milestone. Tickets in later milestones, still in Backlog,
get the same pass when they come up, unless Lewis asks for them now.

### 3. Read the code, ticket by ticket

The notes are the reason to do this, and they must come from code, not memory.

1. Fetch the prototype branch and diff it against main for the ticket's files:
   `git -C /home/user/trybe fetch origin <branch>`, then
   `git -C /home/user/trybe diff origin/main...FETCH_HEAD -- <paths>`. `--stat` first finds
   the files. Read the comments, guards and docblocks.
2. Look for what `engineering-tickets.md` lists:
   - a second code path that needs the same change;
   - a component shared with another flow;
   - an order that matters;
   - a value that can't be read where you'd expect;
   - stale docblocks;
   - hand-written code the build should replace.
3. With no prototype for a ticket, read the existing code it changes, and note "Not in the
   prototype".
4. Note what the prototype didn't build or test, and anything it does that belongs to another
   ticket (a scope edge).

### 4. Draft for Lewis

Write `/home/user/trybe/.scratch/<slug>/flesh-out.md` with:

- **A verdict per ticket:**
  - fine as it is;
  - needs a "why";
  - thin: the What or the Done when can't guide a build;
  - over-specified: new class names given as requirements, or fields that belong to a later
    ticket.
- **The edits per ticket**, as they'll be applied:
  - the opening to prepend;
  - the Notes section to insert before `## Done when`;
  - Agent notes reworded as "Where to look in the prototype (names can change)";
  - Done-when lines that can't fail, swapped for ones that can;
  - anything to remove.
- **Milestones and statuses**, compared with `linear-setup.md`. Are the milestones outcomes in
  order? Are later milestones in Backlog with no cycle? Are real dependencies `blockedBy`
  relations rather than gate tickets? Say what you'd rename or move, and the target dates.
- **Anything that changes scope or an estimate**, flagged as a question for Lewis, not edited
  in.

Send the file with `SendUserFile` and wait for Lewis.

### 5. Apply, when asked

- Use `save_issue` with `patch` operations, never a whole description. A description with an
  upload link carries a `?signature=` URL that mustn't be written back.
- A full rewrite is only for a ticket with no uploads, as PMAX-103 was.
- Check each ticket with `get_issue`, because responses can echo the old version. A retry that
  fails with "old_string not found" means the first save landed.
- Milestones: rename in place to reorder (the API can't reorder them), then move tickets with
  `save_issue` `milestone`, and check with `list_issues`.

### 6. Report

- Which tickets changed, grouped by kind of change.
- The notes most worth knowing, one line each.
- What was left alone and why.
- What still has no prototype or tests behind it.

## Several projects from one epic (NAEX)

- Run one pass per project, but read a shared prototype once.
- Where tickets in sibling projects change the same screens or code, say so in both tickets'
  Notes and relate them.
- When two siblings disagree, raise a decision ticket as `linear-setup.md` says. Don't pick a
  side in the Notes.

## Don't

- Don't rewrite a ticket that already meets the bar. Say it's fine.
- Don't write a note you didn't check in the code.
- Don't change scope, estimates, priorities or labels without asking.
- Don't @-mention anyone in Linear.
