# Trybe PR reviewer (Claude Managed Agents)

An agent on Claude Managed Agents that reviews and QAs Lewis's `trybeapp/trybe` pull requests,
and approves them as `trybe-bot[bot]` only when the review finds nothing blocking and a full QA
passes. Everything is set up in the Claude Console. These files are the same configuration as
text, so it can also be applied with `ant apply`.

```
schedule (every 30 min, weekdays 8-19)  or  a session started by hand ("Review PR 1234")
        │
Managed Agents session (agent loop at Anthropic)
        │ bash/file tools                         │ MCP tools (vault credentials)
cloud box worker: named env rv<n>,         GitHub as trybe-bot · Linear (read) · Grafana
Docker stack, Chromium                     Sentry · Trybe investigations
        │
QA comment on the PR, then one review: APPROVE / REQUEST_CHANGES / COMMENT
```

## Decisions built in

- **QA runs on your cloud box.** A full QA needs the Docker stack and a browser, which don't fit
  in a Managed Agents cloud sandbox. The environment is self-hosted: the agent loop runs at
  Anthropic, and its bash and file tools run on the box through a worker
  (`box/pr-reviewer-worker.service`).
- **Claude approves, as trybe-bot.** The GitHub MCP server is connected with a trybe-bot token
  that can review and comment but has no Contents write, so it can't push or merge.
- **Approval rules** (in the system prompt): approve only when QA passed, nothing is blocking,
  CI's `Status` passed, risk isn't high, and the head SHA hasn't moved. High risk means money,
  integrations, sign-in or permissions, or a data-rewriting migration; those always get a COMMENT
  for a person to approve.
- **Skills come from the box's checkout** (`~/trybe/.agents/skills/{review,qa,scope-qa,run-app}`),
  so trybe's updates reach the reviewer.

## Setup in the Console

### 1. Environment (Environments → New)

- Name: `trybe-cloud-box`
- Type: **Self-hosted**
- Generate an **environment key** on its page. It goes on the box in step 5.

### 2. Vault (Vaults → New): `Trybe PR reviewer`

Add one credential per MCP server. Each matches its server by URL.

| Server URL | Credential |
|---|---|
| `https://api.githubcopilot.com/mcp/` | trybe-bot, see "GitHub as trybe-bot" below |
| `https://mcp.linear.app/mcp` | Connect (OAuth) as you. The agent only has read tools on |
| Grafana Cloud (from the MCP directory) | Connect with a **Viewer** account, so it can't change dashboards, alerts or incidents |
| `https://mcp.sentry.dev/mcp` | Connect (OAuth) |
| `https://api.try.be/shop/mcp/investigations` | Bearer token: a personal access token, as for `bin/trybe-data` |

### 3. Agent (Agents → New agent)

| Field | Value |
|---|---|
| Name | `Trybe PR reviewer` |
| Model | `claude-opus-5-5`, effort **High** (not Low: a QA is long, careful work) |
| Description | Reviews and QAs Lewis's trybeapp/trybe pull requests on his cloud box, and approves them as trybe-bot only when QA passes. |
| System prompt | Everything in `agent.md` after the second `---` |
| Built-in tools | Agent toolset: bash, read, write, edit, glob, grep on, permission **auto**. web_search and web_fetch off |
| MCP servers | The five above, names `github`, `linear`, `grafana`, `sentry`, `trybe-investigations`. **Always allow** on each, because nobody is watching to answer a prompt. For Linear, enable only `get_issue`, `list_comments`, `list_issues`, `get_attachment`, `extract_images`, `get_project`, `get_document` |

### 4. Deployment (Deployments → New)

- Agent `Trybe PR reviewer`, environment `trybe-cloud-box`, vault `Trybe PR reviewer`
- Schedule `*/30 8-19 * * 1-5`, time zone `Europe/London`
- Budget $60 per run (at most 3 PRs a run)
- First message: `Sweep.`

To review one PR now, start a session with the same agent, environment and vault, and the
message `Review PR 1234`.

### 5. Worker on the box

```bash
./bin/dev cloud-box ssh
```

On the box: install `ant`, check that a named env and `drive.cjs` work
(`node ~/trybe/.agents/skills/run-app/drive.cjs --help`), then follow the install comment at the
top of `box/pr-reviewer-worker.service`, with the environment ID and key from step 1.

The worker runs as you, so the agent's `bash` can do what your box login can, including your `gh`
and `git` logins. The prompt forbids writing with them. For a harder boundary, run the worker as a
separate Unix user with no `gh` login. That user then needs its own clone and env setup.

## GitHub as trybe-bot

trybe-bot is a GitHub App, and two things need sorting before it can approve:

1. **Permissions.** It has Contents and Actions read/write today, for releases. It also needs
   **Pull requests: read and write**, **Issues: read and write** (PR comments), **Checks: read**
   and **Commit statuses: read**. An org owner accepts the new permissions on the installation.
   Check that the branch protection on `main` counts an App's approval, if you want it to.
2. **A token that lasts.** An App installation token expires after an hour and has no refresh
   token, and a review with QA can take longer. The vault refreshes `mcp_oauth` credentials
   through an OAuth `token_endpoint`. So trybe-bot needs a small endpoint that answers the
   `refresh_token` grant with a fresh installation token, narrowed to `trybeapp/trybe` and the
   permissions above, without Contents write. The vault credential is then:

   ```json
   {
     "display_name": "GitHub as trybe-bot",
     "auth": {
       "type": "mcp_oauth",
       "mcp_server_url": "https://api.githubcopilot.com/mcp/",
       "access_token": "<a first token from the endpoint>",
       "expires_at": "<its expiry>",
       "refresh": {
         "refresh_token": "<the shared secret the endpoint checks>",
         "client_id": "pr-reviewer",
         "token_endpoint": "https://<trybe-bot host>/oauth/github-token",
         "token_endpoint_auth": {"type": "none"}
       }
     }
   }
   ```

   Until that endpoint exists, a fine-grained token for a machine user works as a `static_bearer`
   credential, with the same permissions.

## Cost and limits

- Each run is capped at $60. A run with nothing to review costs cents; a full QA costs several
  dollars in tokens and session time, more for big PRs. Keep PRs in draft while you iterate.
- If the box is stopped or the worker is down, sessions wait for it. `./bin/dev cloud-box up`
  starts the box, and the worker starts with it.
- A lock directory per PR and SHA on the box (`~/.trybe/pr-reviewer/<n>-<sha>`) stops two runs
  reviewing the same commit, and stops a commit being reviewed twice. Delete it to force a
  re-review.
