# Phase 5: Options map and stage pitch

Two artifacts for product, both in Linear, both readable without asking Claude to summarise them.

## Options map (Linear document, one per project)

Start from `templates/options-map.md`; the example is the
[AYM: Packages options map](https://linear.app/trybe/document/aym-packages-options-map-1b998c328de2).

- **Outcome**: one line, from the deck.
- **Mermaid flowchart**: outcome → any stage 0 (clean-up that must go first) → stage 1 (v1) →
  one node per branch, each edge labelled with its trigger. Classes `done`, `next`, `open`.
- **Branches table**: Branch, Status (Done / Next / Open / Dropped), Trigger, Where we see it,
  Source. Sources are the deck's Should/Could items, decision tickets' rejected options, and
  research questions that could reopen scope. Thresholds not yet known say "(to set)".
- **Signals v1 must collect**: every trigger must be something v1 stores or reports. If a
  trigger needs data v1 doesn't keep, add it to v1 or change the trigger.
- Create with `mcp__Linear__save_document` (title "<Project>: options map", project set,
  icon `:deciduous_tree:`).

## Stage pitch (Linear issue)

Start from `templates/stage-pitch.md` (same as the
[Linear template](https://linear.app/trybe/document/template-stage-pitch-6f16d4798dad)); the
example is [PMAX-20](https://linear.app/trybe/issue/PMAX-20). One screen.

- **What we need from you**: approve or comment; total video length; "This is v1, the smallest
  version worth shipping"; the appetite.
- **The table**: for a first stage, compare the kickoff deck with the plan and prototype (Topic,
  Kickoff deck, PRD and prototype, Why); for later stages, Today vs After this stage. Bold the
  rows that change what's being built. "Why" links decision tickets.
- **After v1 / Not in this stage**: the Should and Could items and which branch they stay on.
- **See it working**: product-facing videos only (no code walkthrough), each with its length.
  Upload them first (story-videos skill, step 9) and link the unsigned asset URLs.
- Title: "Product review: <Project> <stage>" or "Stage pitch: <stage name>". Link the options map,
  the PRD or build spec and the prototype PR as resources.

Before saving, reread it as product would: no unexplained internal names, no code, nothing that
needs the PRD open to make sense. Save the full description in one call (patches that read back
stale content can duplicate sections).

## After approval

1. Set the branch to Next on the options map with a link to the pitch.
2. Rewrite the PRD as the stage's build spec (requirements, modules, testing) and break it into
   issues with the `issues` skill, each written as in `engineering-tickets.md`, set up in Linear
   as in `linear-setup.md` (teams, milestones, estimates, cycles).
3. When the stage ships, check its signals and pick the next branch with a new pitch.
