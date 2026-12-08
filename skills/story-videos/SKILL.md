---
name: story-videos
description: Record narrated walkthrough videos of user stories in the running Trybe stack (staff app, guest shop) and of code changes, with an offline British voice (Kokoro bm_george). Use when asked to make videos, a demo, a walkthrough, a narrated recording, or "see it working" clips for a prototype, pitch or product review, or to upload them to Linear.
---

# Story videos

One video = one folder with a `script.json` (what the narrator says) and a `scenario.cjs` (what the
browser does while it's said). `record.sh` speaks the script, records the scenario paced to it, and
muxes them into an MP4. Everything here lives in this skill's folder, `~/.claude/skills/story-videos`
(`$K` below).

## Layout

Keep a project's videos together, in the gitignored scratch folder of the trybe checkout, so the
Claude app can open them:

```
/home/user/trybe/.scratch/<slug>/
  rec/<n>-<story>/script.json  scenario.cjs  [pages.json]   one folder per video
  videos/<n>-<story>.mp4                                     record.sh writes here
```

## Steps

1. **Set up once per container**: `bash $K/setup.sh` (record.sh runs it if needed). It installs
   Kokoro, soundfile and Pygments into `~/.cache/story-videos/venv` and downloads the model
   (~350 MB). Needs ffmpeg and the preinstalled Playwright.
2. **Stack**: staff and guest videos need the Docker stack (`~/.trybe/session-stack.ready`) and the
   app answering on `https://app.trybe.test:8888`. If it doesn't (`curl -sk --noproxy '*'
   https://app.trybe.test:8888/` → 000), the Vite dev server died: run `./bin/dev up` in trybe.
3. **Seed the story**: a known site, offering and order the scenario can rely on. Prefer an artisan
   command in the prototype (e.g. `SeedPackageYieldDemo`) over hand-made data, and a `cleanup.sh`
   that undoes what a recording adds (baskets, items), so a re-record starts from the same state.
   `bash $K/token.sh` prints and saves an API token (`~/.cache/story-videos/token`) for curl set-up.
4. **Find selectors before writing the scenario**: drive the page once with
   `node ~/.claude/skills/run-app/drive.cjs <scout.cjs> --out <dir>` and screenshots, as in the
   `run-app` skill. A scenario that fails halfway wastes a whole take.
5. **Write `script.json`**: copy `$K/examples/script.json`. One `{id, text}` per beat, one or two
   sentences each. Say what the viewer sees, as it happens, in plain words; spell numbers and
   acronyms the way they're spoken ("one hundred and twenty pounds", "A Y M"). 60 to 100 seconds
   per video, one user story per video. Product audiences don't get a code video.
6. **Write `scenario.cjs`**: copy one of `$K/examples/`:
   - `staff-scenario.cjs` (`mode = 'staff'`): logs in through `drive.cjs` first (not recorded),
     `page.goto('/path')` is relative to the app.
   - `guest-scenario.cjs` (`mode = 'browser'`): the guest shop at `https://frontend.trybe.test`.
   - `code-scenario.cjs` (`mode = 'browser'`) with a `pages.json` (`$K/examples/pages.json`):
     record.sh builds dark highlighted code pages, an overview of new and changed files from a git
     range, and per-file diffs. `go(name)` opens a page, `focus(from, to)` highlights from the line
     containing `from` to the next one containing `to`, `undim()` in the page clears it.
   - `ctx.say(id, action, pad)` starts line `id`, runs `action` while it plays, then waits out the
     line plus `pad` ms (default 500; use ~1200-1500 on the last line). Say every line once, in
     order; the run prints any line never said. Wait ~1s before the first line: mux trims the
     lead-in to one second.
7. **Record**: `bash $K/record.sh /home/user/trybe/.scratch/<slug>/rec/<n>-<story>`. Re-running
   only re-speaks lines whose text changed. `STORY_VOICE=bm_lewis` (etc.) picks another Kokoro
   voice; the user chose `bm_george`, keep it unless asked.
8. **Check before sending**: pull frames at a few timestamps and look at them
   (`ffmpeg -ss 5 -i x.mp4 -frames:v 1 x.png`), especially the first second and the end. Then send
   with `SendUserFile`.
9. **Linear**: `mcp__Linear__prepare_file_upload` (filename, `video/mp4`, size from `stat -c %s`),
   then `bash $K/linear-upload.sh <file> <uploadUrl> '<headers JSON>'`. Link the returned
   `assetUrl` in the issue or document as `[Title](<assetUrl>) (1½ min)`. Never paste a URL with
   `?signature=` from a read-back: that's a short-lived display link.

## Gotchas

- `say` throws on an id that isn't in `script.json`; ids must be unique.
- A scenario that throws leaves `silent.*` unwritten and record.sh stops before muxing: fix and rerun.
- Clicks in a staff scenario that change data (toggles, adding items) change it for the next take
  too: reset in `cleanup.sh` or in the scenario's first step.
- Guest shop pages can take a few seconds to settle; `waitUntil: 'networkidle'` and a short `w()`
  before the first line.
- ffmpeg looping a still image needs an explicit `-t`, or it never ends (for title cards).
