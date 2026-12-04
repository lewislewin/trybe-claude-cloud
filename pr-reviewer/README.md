# Trybe PR reviewer (Claude Managed Agents)

An agent on Claude Managed Agents that reviews and QAs Lewis's `trybeapp/trybe` pull requests,
and approves one only when the review finds nothing blocking and a full QA passes.

```
CI goes green on a non-draft PR by lewislewin   (or Lewis comments /review)
        │
GitHub Actions: pr-reviewer.yml ── review.py ── starts a session ──► Managed Agents (agent loop)
        │                                                                   │ tool calls
        │                                                      cloud box worker (box/): bash, files,
        │                                                      named env rv<n>, Docker stack, Chromium
        │                                                                   │ MCP calls (vault credentials)
        │                                              GitHub · Linear · Grafana · Sentry · investigations
        │
        └─ reads the verdict, re-checks head SHA + CI, then APPROVE / REQUEST_CHANGES / COMMENT
           with the approver account's token (the agent never has it)
```

## Why it's built this way

- **QA runs on your cloud box.** Your Quick Wins QA routine runs the full Docker stack (MySQL,
  MongoDB, Elasticsearch, four APIs, the app) and drives it in Chromium. That stack doesn't fit in
  a Managed Agents cloud sandbox, so the environment is `self_hosted`: the agent loop runs at
  Anthropic, and its tool calls run on the box through `ant beta:worker poll`. Each review gets
  its own named env, `rv<PR number>`, built from the PR merged into `main`. Anyone at Trybe can
  open it while the review runs.
- **Approval isn't up to the model.** The agent posts its review and QA report as comments and
  ends with a JSON verdict. `review.py` approves only if the verdict says approve, QA passed,
  there are no blocking findings, risk isn't high, the head SHA hasn't moved, and CI's `Status`
  check is green on that SHA. Anything else gets REQUEST_CHANGES or COMMENT. The approve-capable
  token lives only in the Actions secret.
- **High-risk PRs always go to a person:** money, PMS and other integrations, sign-in and
  permissions, and migrations that rewrite data. To change that, edit "The verdict" in `agent.md`
  and the `risk` check in `review.py`.
- **The skills come from the checkout.** The agent reads `.agents/skills/{review,qa,scope-qa,run-app}`
  from `~/trybe` on the box. They are the upstream versions, written for a laptop or box, not the
  cloud-session overrides in this repo. When trybe updates them, the reviewer picks that up.

## Files

| File | What it is |
|---|---|
| `agent.md` | The agent: model, tools, MCP servers, system prompt. Synced with `ant apply`. |
| `environment.yaml` | The self-hosted environment. |
| `vault.yaml` | The vault (container only). Credentials are added by hand, below. |
| `box/pr-reviewer-worker.service` | systemd user unit that runs the worker on the box. |
| `github/pr-reviewer.yml` | The trigger. Goes in trybe as `.github/workflows/pr-reviewer.yml`. |
| `github/review.py` | Runs the session and decides the review. Goes in trybe as `.github/pr-reviewer/review.py`. |

## Setup

### 1. An approver account on GitHub

GitHub doesn't let you approve your own PR, so the approval has to come from another account: a
machine user in `trybeapp` (for example `trybe-review-bot`) or a GitHub App. Whether its approval
counts toward branch protection is an org setting. **Agree this with whoever owns `trybeapp`'s
review policy before switching it on.** Make two fine-grained tokens for that account, on
`trybeapp/trybe` only:

| Token | Permissions | Goes in |
|---|---|---|
| Agent token | Contents: read, Pull requests: read, Issues: read and write, Checks: read, Commit statuses: read, Actions: read | the vault, for the GitHub MCP server |
| Approver token | Pull requests: read and write, Checks: read | the Actions secret `PR_REVIEWER_APPROVER_TOKEN` |

The agent token can comment but can't submit reviews, push or merge.

### 2. Create the agent, environment and vault

Install the `ant` CLI (1.34 or later) and sign in to the Console with `ant auth login`. Fill in the
Grafana MCP URL in `agent.md` (copy it from the Console's MCP directory or your Grafana Cloud
connector), then, from this directory:

```bash
ant apply --dry-run -v agent.md environment.yaml vault.yaml
```

```bash
ant apply agent.md environment.yaml vault.yaml
```

Commit the `claude-lock.json` it writes. It holds the IDs, and without it the next `ant apply`
makes duplicates.

### 3. Add the credentials to the vault

In the Console (Vaults → Trybe PR reviewer), or with `ant beta:vaults:credentials create`. Each
MCP credential matches its server by URL:

| Server | URL | Credential |
|---|---|---|
| GitHub | `https://api.githubcopilot.com/mcp/` | `static_bearer`: the agent token from step 1 |
| Linear | `https://mcp.linear.app/mcp` | `mcp_oauth`: connect through the Console. The agent only has read tools enabled |
| Grafana Cloud | the URL from step 2 | A token for a **Viewer** service account, so it can't change dashboards, alerts or incidents |
| Sentry | `https://mcp.sentry.dev/mcp` | `mcp_oauth` through the Console, as a user with read access |
| Investigations | `https://api.try.be/shop/mcp/investigations` | `static_bearer`: a personal access token, as for `bin/trybe-data`. Every call is logged against its owner |

Hosted MCP servers usually want an OAuth token, not the product's REST API key. Use the Console's
connect flow where it's offered.

### 4. Run the worker on the box

Generate an environment key on the environment's page in the Console. Then, on the box:

```bash
./bin/dev cloud-box ssh
```

Check that the stack and the browser work there (`./bin/dev cloud-box env up` has run at least
once, and `node ~/trybe/.agents/skills/run-app/drive.cjs --help` runs), install `ant`, and follow
the install comment at the top of `box/pr-reviewer-worker.service`.

The worker runs as you, so the agent's `bash` can do what your box login can: your `gh` and `git`
credentials, sudo, every env on the box. The system prompt forbids writes through `gh` and pushes
to PR branches, and the tokens that approve or post as the bot aren't on the box. If you want a
harder boundary, run the worker as a separate Unix user with no `gh` login. That user then needs
its own clone and named environments set up.

### 5. Add the workflow to trybe

Copy `github/pr-reviewer.yml` to `.github/workflows/pr-reviewer.yml` and `github/review.py` to
`.github/pr-reviewer/review.py` in trybe, and open a PR. It runs from `main`, so it does nothing
until it's merged. In the repository's Actions settings, add:

- secrets: `PR_REVIEWER_ANTHROPIC_API_KEY` (a Console API key), `PR_REVIEWER_APPROVER_TOKEN`;
- variables: `PR_REVIEWER_AGENT_ID`, `PR_REVIEWER_ENVIRONMENT_ID`, `PR_REVIEWER_VAULT_ID`
  (from `claude-lock.json`).

### 6. First run

Pick a small open PR of yours and comment `/review` on it. The Actions log prints the Console
link to the session, where you can watch every tool call. Check the `## Review` and `## QA`
comments and the review it submits before you trust it with the next one.

## Using it

- It reviews a PR each time CI goes green on a non-draft PR you opened. Keep a PR in draft while
  you iterate to avoid paying for reviews of half-finished work.
- `/review` (a comment on the PR) runs it on demand. Text after it on the same line is passed to
  the agent as a note, for example `/review focus on the time zone handling`.
- A push during a review queues a new one. The running one sees that the head moved and doesn't
  approve.

## Cost and limits

- Each session has a $30 spending cap (`PR_REVIEWER_BUDGET_CENTS`). At the cap it pauses, the
  review doesn't finish, and `review.py` posts COMMENT with "Not approved". Expect a full QA to
  cost several dollars in tokens plus session time, more for big PRs.
- Actions stops waiting after 2 hours. The session keeps running and the box env stays up until
  the agent cleans up. Check the Console.
- If the box is stopped or the worker is down, the session waits for it, and Actions times out.
  `./bin/dev cloud-box up` starts the box. The worker starts with it.
- The tool calls that need a person (none expected) are denied automatically, because nobody
  watches the session.
