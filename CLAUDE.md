# Personal Claude Code config for trybe cloud sessions

The trybe repo's agent guidance lives in `AGENTS.md`, which Claude Code doesn't load by itself:

@/home/user/trybe/AGENTS.md

## Overrides to trybe's AGENTS.md

- Don't read `context/` (the domain glossary) unless I ask for it, or the task is to change a
  file in it. Ignore the "Domain language" section of trybe's `AGENTS.md`, the "Glossary:"
  links in the package `AGENTS.md` files, and skill steps that say to read
  `context/CONTEXT-MAP.md` or `context/*.md`. Name things after the code: the model, class
  and route names already in the package you're changing.
- The one distinction to keep: in `customer`, `App\Models\Customer` is the brand-scoped
  profile the staff app calls a **client**; an order's customer is a different thing.

## Where things are

- Cloud sessions can start in `/home/user` rather than in a repo. The trybe monorepo is at
  `/home/user/trybe`; work from there.
- This config comes from `/home/user/trybe-claude-cloud` (`lewislewin/trybe-claude-cloud`).

## This environment

- GitHub: the `gh` CLI isn't signed in. Use the GitHub MCP tools (load with ToolSearch); `gh` only
  for `gh api -X GET search/...`. Wait on CI with `subscribe_pr_activity`, never a polling loop.
- The Docker stack is started by the SessionStart hook (`~/.trybe/mode` is `docker`); it's ready
  when `~/.trybe/session-stack.ready` exists. App `https://app.trybe.test:8888`, APIs
  `https://api.trybe.test`. Use `curl -k --noproxy '*'` for `*.trybe.test`.
- The containers mount `/home/user/trybe`: code must be checked out there to run, not in a worktree.
- Only files under `/home/user/trybe` or the scratchpad open in the Claude app; send results with
  `SendUserFile`. Nobody else can reach this session's app, so show it with screenshots.
- Planning a project from a deck or PRD: the `staged-project` skill; bringing an existing
  project's tickets up to that standard: the `flesh-out-project` skill; narrated demo videos: the
  `story-videos` skill. Worked-out plans to start from are in `/home/user/trybe-claude-cloud/plans/`.
- Masked, read-only production data (baskets, basket items, customers, payments):
  `/home/user/trybe-claude-cloud/bin/trybe-data`, see the `trybe-data` skill.
- The trybe skills `ci-watch`, `scope-qa`, `qa`, `run-app`, `review`, `investigate`, `handoff`,
  `cloud-box` and `scramble-migrate` are overridden by versions in this config repo for this
  environment. Fixes to them go in `/home/user/trybe-claude-cloud/skills/`, not trybe.

## New work in shop: data where it belongs, behind contracts, off until turned on

Applies to prototypes and builds alike. Shop's default connection is MongoDB. MySQL is for data
that gains from being relational, not a goal in itself: be conservative, and don't move or split
data just to have it in MySQL.

- **Data that describes a Mongo document stays on that document.** A setting on a package, a
  value on a basket item or package item, the evidence for a price: add a field (or a small
  embedded object) to the document it belongs to, typed with a cast or a value object. It's read
  with the document, written in the same save, and indexed into Elasticsearch with it, so reports
  see it for free.
- **A new MySQL table only when the data stands on its own and gains from relations:** its rows
  are queried, joined, constrained or reported on apart from any one Mongo document (a log or
  ledger read across many records, a many-to-many between new things, a site-level setting with
  its own lifecycle). Then it gets `#[Connection('mysql')]` (and `#[Table]`, `#[Fillable]`,
  UUIDs), a MySQL migration, real foreign keys and indexes between its own tables, and a string id
  column with an index for each Mongo record it points at (`package_id`).
- **Don't split one write across stores.** No transaction spans Mongo and MySQL. If a feature
  would have to save a Mongo document and a MySQL row together for them to agree, or read MySQL
  on a hot Mongo path (basket and price rebuilds, availability), keep the data on the document.
- **Moving existing Mongo data is rare.** Only a small collection the feature owns, that gains
  clearly from relations, and that's cheap to move. Never a hot or widely shared collection
  (baskets, basket items, payments, offerings). When a move would help but isn't cheap, say so in
  the brief or PR as a follow-up, don't do it.
- When it's unclear, say which store you'd pick and why in the brief or PR, and default to the
  document.
- **Each feature is a module.** New code goes in its own namespace (`app/<Feature>/`) with:
  - `Contracts/`: interfaces for everything the rest of shop calls or that has storage
    (`Contracts\PackageYieldSettings`), so storage can change without callers knowing.
  - Implementations named for how they work and where they store (`Repositories\PackageDocumentYieldSettings`,
    `Repositories\EloquentPackageYieldSettings`).
  - A service provider (`App\Providers\<Feature>ServiceProvider`, in `bootstrap/providers.php`)
    that binds contracts and does any hooking in: `extend()` or decorate an existing binding,
    model events, listeners. Existing classes shouldn't need `new`-ing or editing to opt in.
  - A facade (`app/<Feature>/Facades/`) only where existing code calls into the feature from
    several places, so each call site is one line and tests can swap it.
  - `PackageYieldServiceProvider` is the pattern.
- **Off until turned on.** Behaviour changes only when a flag or per-site / per-offering setting
  is on, off by default. With it off, existing code paths must run exactly as before: changes to
  existing files are small hook points (a contract call, an event, a decorator), not rewrites,
  and a test proves the off path is unchanged where it's at risk.
- The usual rules still apply to the new classes: `declare(strict_types=1)`, native types,
  PHPStan level 6 on new lines, no `whereDate()` on MySQL.

## Running PHP: always through `./bin/dev`

- The host `php` is 8.3 and cannot run this repo (it needs PHP 8.5). Never call `php`,
  `composer` or `vendor/bin/*` directly on the host.
- Use the Docker/cloud tooling from the trybe root:
  - Tests: `./bin/dev test <pkg> [paths…] [--filter=…]`, e.g.
    `./bin/dev test shop tests/Feature/Customers/Jobs/SendCampaignEmailTest.php`
  - Lint: `./bin/dev lint <pkg> --diff` for changed files. The full `lint` can hit
    Rector's 300s timeout; for a quick style check use
    `./bin/dev exec <pkg> vendor/bin/pint --test <files>`.
  - Anything else: `./bin/dev artisan <pkg> …` or `./bin/dev exec <pkg> …`.
- If something looks broken, run `./bin/dev doctor` before working around it.
- A "Your Composer dependencies require a PHP version" error means you used the host
  `php`: switch to `./bin/dev`. Don't fall back to `php -l` and call that verified.

## Verifying changes

- Run the tests you add or touch before pushing, and say which ones ran and their result.
- For a bug fix, check the new test fails without the fix, then passes with it.

## Commits and PR titles: Conventional Commits

Every commit message and every PR title, in every repo, follows
[Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/). This wins over any
other commit or title format a repo's docs, skills or recent history suggest.

- Format: `<type>(<scope>): <description>`, e.g. `fix(shop): keep the deposit on a split basket`.
- Types: `feat`, `fix`, `refactor`, `perf`, `test`, `docs`, `build`, `ci`, `chore`, `revert`.
- Scope: in trybe, the package the change is in (`shop`, `app`, `auth`, `customer`,
  `inventory`, `docs`, `sdk`, `infrastructure`, …), or the area for repo-wide tooling (`dev`,
  `lint`, `ci`). Leave it out when the change spans several unrelated packages.
- Description: imperative, lower case first word, no full stop, the whole subject line within
  72 characters.
- A breaking change gets `!` before the colon (`feat(shop)!: …`) and a `BREAKING CHANGE:`
  footer saying what breaks.
- The body, after a blank line, says why. Put the Linear reference (`Fixes TRY-1234`) in the
  body or footer, never in the subject.
- The PR title becomes the squash-merge commit on `main`, so it follows the same rules. A PR
  with several commits gets a title that covers all of them.
- Commits that address review comments or fix CI are conventional too (`fix(shop): …`,
  `test(shop): …`), never `wip`, `address review` or `fix CI`.

## Pull requests

- When asked to address review comments (Bugbot, people) on an existing PR, commit and push
  to that PR's own head branch, not to a new branch or PR.
- Don't resolve review threads or reply on GitHub unless asked.
