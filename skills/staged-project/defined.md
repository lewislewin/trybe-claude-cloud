# The defined track

For a project that can be planned end to end now: the outcome is fixed and nothing exploration
found would change the shape of the build. It skips the options map and the stage pitch: one PRD
covers the whole project. It keeps everything product needs to sign it off: decision tickets, a
working prototype and videos, all drafts until product review. Shaping (slices, issues, the real
build) starts only after sign-off.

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

| # | Phase | Output | Gate |
|---|---|---|---|
| 0-1 | Scaffold, explore | As in the staged track: `00-brief.md` with `Track: defined` | Lewis confirms the track and v1 |
| 2 | Decide | A Linear ticket (label Decision) for every open question, as in `decisions.md`. Questions the deck already answered still get a ticket, recommending the deck's answer and citing it, so product signs them off in one place | Product signs off at review |
| 3 | PRD | `build-spec.md` (`templates/build-spec.md`) as a draft: outcome, decided table (pointing at the tickets), requirements, shape of the build, signals. Published as a Linear document marked Draft | Product signs off at review |
| 4 | Prototype | As `prototype.md`: a `prototype/<slug>` branch, draft PR not for merging, behind a switch, seeded demo data | Lewis steers |
| 5 | Videos | One per user story plus a code walkthrough (`story-videos`), uploaded to the review ticket | Lewis watches |
| 6 | Product review | One review issue (like PMAX-20) linking the PRD, the decision tickets, the prototype and the videos, with the design questions to discuss | Product signs off; design agrees the screens |
| 7 | Shape | After sign-off: update the PRD with the answers, then cut it into vertical slices and one Linear issue per slice (the `issues` skill), each written as in `engineering-tickets.md` and set up as in `linear-setup.md` | — |
| 8 | Build | The real build on a fresh branch from `main`, slice by slice, tests first, behind the switch. The prototype is a reference, not the base | Lewis reviews each PR |

## How it differs from the staged track

- **One plan, no stages:** the PRD covers the whole project. No options map, no stage pitch, no
  appetite haggling. Things the deck puts later go in the PRD's "Not in this build" list with the
  trigger that would start them. (A project that is v1 defined, later staged keeps an options map
  for the later stages only.)
- **Everything is a draft until product review.** Decision tickets recommend; the PRD says Draft;
  the prototype PR says not for merging. Nothing is shaped into slices before sign-off.
- **Shaping is its own step after review:** the slices table in the PRD is a first guess for the
  review; the real slices are cut after sign-off and design.
- **The build is new code,** written to the signed-off PRD on a branch from `main`, following
  "New work in shop" in `~/.claude/CLAUDE.md`. The first slice is the module skeleton and the
  switch, with a test proving the off path is unchanged. Slices are vertical (setting → behaviour
  → report). Acceptance videos per slice are optional; record them where the behaviour changed
  from the prototype.
