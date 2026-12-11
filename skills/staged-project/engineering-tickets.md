# Writing engineering tickets

A builder, person or agent, should be able to pick a ticket up and start without re-deriving the
plan. Nothing in it should be likely to be wrong by the time they do. The models:

- **Peoplevine Integration** (TRY-14869 slot references, TRY-15932 member prices, TRY-15934
  source-of-truth setting): the problem in plain words, behaviour as rules, notes on traps,
  pointers to existing code.
- **AYM: Packages, Pilot-ready** (PMAX-103, PMAX-105, PMAX-107), as rewritten on 11 Dec 2026: the
  same, plus notes on what the prototype ran into.

Use this for every engineering ticket: in phase 7 here, in `defined.md` shaping, and in the
`flesh-out-project` skill for projects already in Linear. Design tickets have their own format, in
`linear-setup.md`.

## The shape

```
<1 to 3 sentences, before any heading: the problem in plain words, for someone who hasn't read
the PRD. What goes wrong or can't be done today, and what this ticket changes. A foundation
ticket that nobody sees says what it unblocks.>

## What
Behaviour as rules: what happens, for whom, in which case. State each decision's rule here and
link its decision ticket. Don't write "see PMAX-5" in place of the rule.

## In the prototype            (only when there's a video or screens to link)
The video, and which design ticket the final screens come from.

## Notes
What the prototype, or a read of today's code, ran into: traps, second code paths that need the
same change, things that go wrong silently.
Where the prototype stops: what it didn't build or test.
Scope edges: what looks like part of this ticket but belongs to another one.
One line linking the prototype PR, as a reference, not for merging.

## Done when
Checks that can fail: worked examples with amounts worked out by hand, the off path where it's
at risk, and duties such as docs, the SDK and the finder catalogues.

>>> Agent notes
Where to look in the prototype (names can change): its classes and files.
Prior art: existing classes and tests to copy from.
>>>
```

## What goes in, what stays out

| Put in | Leave out |
|---|---|
| Behaviour and the decisions behind it | New class and method names given as requirements |
| Names other tickets or reports depend on: a stored field a report reads, an API field the app reads, a flag | Fields that belong to a later ticket. Say "PMAX-116 adds its own fields later" |
| Existing code to copy from, and existing code that must change (a second picker, a second rebuild path) | Step-by-step implementation, line numbers |
| Traps, each one checked in the code | Anything only the prototype chose, stated as settled. Call it a reference, or TBC |
| What the prototype didn't cover | Restating the agent guidance (`CLAUDE.md`): link it |

The prototype's class names go under "Where to look", never in "What". That's the part most
likely to change.

## Where the notes come from

Notes are the most useful part, and the part most often missing. Never write one from memory.

1. Diff the prototype against main for the ticket's files (`git diff origin/main...<branch> --
   <paths>`), and read its comments, guards and docblocks.
2. Look for:
   - places the prototype had to change that the ticket doesn't mention (a second UI path, a
     second service that rebuilds the same thing, a component shared with another flow);
   - comments that explain an order or a workaround ("must happen after", "only exists once");
   - values that can't be read where you'd expect (a slot's own price is £0 inside a package);
   - docblocks or names that went stale when a decision changed;
   - what the prototype hard-codes or hand-writes that the build shouldn't (an API client
     instead of the generated SDK).
3. With no prototype, read the existing code the ticket changes, and say "Not in the prototype".

## Before it goes to Linear

- After the first paragraph, could someone who hasn't read the PRD say why this matters?
- Can every "Done when" line fail? "Existing tests pass" doesn't count: CI already does that.
- Does a foundation ticket say what it unblocks?
- Does it fit on a screen above the Agent notes? If not, split it.
- Is every note backed by something you read in the code?

## Editing tickets already in Linear

- Use `patch` operations (prepend, insert before `## Done when`, replace a line). Never resend a
  whole description that holds an upload link with `?signature=`.
- `save_issue` can echo the ticket as it was. Check with `get_issue`. If a retry fails with
  "old_string not found", the first save landed.
