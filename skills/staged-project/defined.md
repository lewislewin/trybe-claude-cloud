# The defined track

For a project that can be planned end to end now: the outcome is fixed and nothing exploration
found would change the shape of the build. It skips the options map, the stage pitch and the
throwaway prototype. The spec is the plan, and the build is the real thing.

## Choosing the track (end of phase 1)

Write the choice in the brief's `Track:` line, with one sentence on why. A project is **defined**
when all four hold:

1. **The outcome is fixed:** by law, a customer commitment, or defaults the deck already decided.
2. **No unknown would change the shape:** exploration found the seams, and the open questions are
   about details (a label, a default), not about what to build.
3. **It fits one appetite:** about three weeks of AI-assisted work or less.
4. **Nobody needs convincing:** the value isn't in question, so there's nothing to pitch.

Otherwise it's **staged**. A project can be split: v1 defined, later stages staged (the options
map then lists only the later stages). If a real unknown turns up during the build, stop, say so,
and move the project to staged: change the `Track:` line and write the decision ticket.

## The path

| # | Phase | Output | Gate (Lewis's job) |
|---|---|---|---|
| 0-1 | Scaffold, explore | As in the staged track: `00-brief.md` with `Track: defined` | Confirm the track and v1 |
| 2 | Spec | `build-spec.md` (`templates/build-spec.md`): requirements, decided defaults, slices, tests, the off path | Approve the spec |
| 2a | Decide, only if needed | Decision tickets for real ambiguities, as in `decisions.md` | Answer them |
| 3 | Issues | One Linear issue per slice (the `issues` skill), in the project | — |
| 4 | Build | One branch and PR per slice (or one PR with a commit per slice for a small project), behind the flag, tests first | Review each PR |
| 5 | Demo | One acceptance video per user story with the `story-videos` skill, uploaded to the slice's issue | Watch and accept |

## How it differs from the staged track

- **Decisions:** a question the deck already answered goes in the spec's "Decided" table with its
  source, not into a ticket. Only a question with two reasonable answers and no source becomes a
  ticket. Most defined projects have zero to two.
- **No prototype:** the build is merged code. It follows "New work in shop" in
  `~/.claude/CLAUDE.md` (MySQL, contracts, provider, off by default), the repo's PHPStan and test
  rules, and the user's commit rules. The first slice is the module skeleton and the switch, with a
  test proving the off path is unchanged.
- **Slices are vertical:** each one is usable on its own behind the switch (setting → behaviour →
  report), not "backend" then "frontend".
- **Videos are acceptance demos:** one story per video, recorded on the slice's branch, showing the
  spec's acceptance criteria. Not a pitch.
- **No options map or pitch.** Things the deck puts later go in the spec's "Not in this build"
  list, with the trigger that would start them.
