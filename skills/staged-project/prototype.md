# Phase 3: Prototype

A working v1, good enough to record honest videos and to find what the plan missed. Not the
build: it's evidence for the pitch.

## Set-up

- Branch in `/home/user/trybe` itself (the containers mount it). On a cloud session use the
  branch the session names; otherwise `lewis/<slug>-prototype`.
- Behind a pilot flag (shop's `ShopFeatures` or a per-site/per-offering setting), off by default:
  turning the flag on must be the only way behaviour changes, so the videos can show before and
  after.
- Keep new code in its own namespace (`app/<Feature>/` in shop, like `app/PackageYield/`) with a
  service provider, so the diff to existing files stays small and readable in the code video.

## Build order

1. The data the stage must store for its signals (see the options map's "Signals v1 must
   collect"): migrations, models. MySQL for new shop tables unless a decision says otherwise.
2. The core rule as a plain class with feature tests that fail without it (trybe's
   no-tautological-tests rule applies).
3. The staff app surface: settings first (how an operator turns it on), then where staff see it.
4. The guest surface, if the story has one.
5. A demo seeder: an artisan command (`Development\Seed<Feature>Demo`) that sets up the site,
   offerings, rules and flags the videos need, idempotent, on the dev seed data
   (London Mayfair Spa, `lewis@try.be`). For NA stories, seed or switch a site to USD, a US time
   zone and tax-exclusive pricing.
6. A `cleanup.sh` in `.scratch/<slug>/` that removes what recording adds.

## Checks

- `./bin/dev test <pkg> <paths>` for the tests you add; say which ran and the result.
- `./bin/dev lint <pkg> --diff` (PHPStan level 6 on new lines).
- Drive every story once in the browser (run-app skill) before recording.

## Push

Commit with Conventional Commits, push, and open a **draft** PR titled
`feat(<pkg>): prototype <feature>` whose body starts "Prototype for the <stage> pitch. Not for
merging." and links the decision tickets. Write down in the brief what the prototype leaves out
(e.g. reports, clean-up stages) so the pitch can say so honestly.
