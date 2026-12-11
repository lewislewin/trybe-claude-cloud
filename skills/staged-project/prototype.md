# Phase 3: Prototype

A working v1, good enough to record honest videos and to find what the plan missed. Not the
build: it's evidence for the pitch or product review, on both tracks.

## Set-up

- Branch in `/home/user/trybe` itself (the containers mount it). Use `prototype/<slug>` (ask first on a cloud
  session that may only push the branch it names).
- Follow "New work in shop" in `~/.claude/CLAUDE.md`: new data on the Mongo document it describes, a MySQL table
  only where it gains from relations, the feature as a
  module (`app/<Feature>/` with `Contracts/`, implementations, a service provider, a facade only
  where several existing call sites need one), and off until a flag or setting turns it on.
- Behind a pilot flag (shop's `ShopFeatures` or a per-site/per-offering setting), off by default:
  turning it on must be the only way behaviour changes, so the videos can show before and after,
  and a test shows the off path is unchanged where it's at risk.
- Changes to existing files are hook points only (a contract call, an event, a decorator bound in
  the provider). Count them: the code video's overview shows new files vs existing files changed,
  and the second list should be short.

## Build order

1. The contracts: what the rest of shop asks of the feature, and what it stores.
2. The data the stage must store for its signals (see the options map's "Signals v1 must
   collect"): fields on the Mongo documents they describe, typed with casts. A MySQL table only
   for data that stands on its own and gains from relations, with real foreign keys and string
   ids with indexes for Mongo records. Moving existing Mongo data is a proposal in the brief
   first, and rare.
3. The core rule as a plain class with feature tests that fail without it (trybe's
   no-tautological-tests rule applies).
4. The staff app surface: settings first (how an operator turns it on), then where staff see it.
5. The guest surface, if the story has one.
6. A demo seeder: an artisan command (`Development\Seed<Feature>Demo`) that sets up the site,
   offerings, rules and flags the videos need, idempotent, on the dev seed data
   (London Mayfair Spa, `lewis@try.be`). For NA stories, seed or switch a site to USD, a US time
   zone and tax-exclusive pricing.
7. A `cleanup.sh` in `.scratch/<slug>/` that removes what recording adds.

## Checks

- `./bin/dev test <pkg> <paths>` for the tests you add; say which ran and the result.
- `./bin/dev lint <pkg> --diff` (PHPStan level 6 on new lines).
- Drive every story once in the browser (run-app skill) before recording.

## Push

Commit with Conventional Commits, push, and open a **draft** PR titled
`feat(<pkg>): prototype <feature>` whose body starts "Prototype for the <stage> pitch. Not for
merging." and links the decision tickets. Write down in the brief what the prototype leaves out
(e.g. reports, clean-up stages) so the pitch can say so honestly.
