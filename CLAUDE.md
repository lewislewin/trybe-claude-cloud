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
- Planning a project from a deck or PRD: the `staged-project` skill; narrated demo videos: the
  `story-videos` skill. Worked-out plans to start from are in `/home/user/trybe-claude-cloud/plans/`.
- Masked, read-only production data (baskets, basket items, customers, payments):
  `/home/user/trybe-claude-cloud/bin/trybe-data`, see the `trybe-data` skill.
- The trybe skills `ci-watch`, `scope-qa`, `qa`, `run-app`, `review`, `investigate`, `handoff`,
  `cloud-box` and `scramble-migrate` are overridden by versions in this config repo for this
  environment. Fixes to them go in `/home/user/trybe-claude-cloud/skills/`, not trybe.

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
