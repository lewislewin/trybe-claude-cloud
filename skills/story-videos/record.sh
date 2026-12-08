#!/usr/bin/env bash
# Usage: record.sh <video-dir> [output.mp4]
# Speaks <video-dir>/script.json, records <video-dir>/scenario.cjs paced to it, and muxes the two.
# scenario.cjs's `mode` export picks how it's recorded:
#   'staff'   (default) logs in to the staff app through drive.cjs; `email` export, default lewis@try.be
#   'browser' no login: the guest shop, code pages, anything else (browser.cjs)
# Output defaults to <video-dir>/../../videos/<video-dir name>.mp4 when the dir is under rec/,
# else <video-dir>/<name>.mp4.
set -euo pipefail
K="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
C="${STORY_VIDEOS_CACHE:-$HOME/.cache/story-videos}"
dir="$(cd "$1" && pwd)"; name="$(basename "$dir")"
if [ -n "${2:-}" ]; then out="$2"
elif [ "$(basename "$(dirname "$dir")")" = rec ]; then out="$(dirname "$(dirname "$dir")")/videos/$name.mp4"
else out="$dir/$name.mp4"; fi
[ -x "$C/venv/bin/python" ] && [ -s "$C/kokoro/voices-v1.0.bin" ] || bash "$K/setup.sh"
"$C/venv/bin/python" "$K/tts.py" "$dir" ${STORY_VOICE:+--voice "$STORY_VOICE"}
[ -f "$dir/pages.json" ] && "$C/venv/bin/python" "$K/code-pages.py" "$dir"
mode=$(node -e "const s=require('$dir/scenario.cjs');console.log(s.mode||'staff')")
email=$(node -e "const s=require('$dir/scenario.cjs');console.log(s.email||'lewis@try.be')")
rm -f "$dir/timeline.json" "$dir/silent.mp4" "$dir/silent.webm"
if [ "$mode" = browser ]; then
  node "$K/browser.cjs" "$dir"
  silent="$dir/silent.webm"
else
  STORY_VIDEO_DIR="$dir" node "$HOME/.claude/skills/run-app/drive.cjs" "$K/staff-wrapper.cjs" --email "$email" --out "$dir" --video silent
  silent="$dir/silent.mp4"; [ -f "$silent" ] || silent="$dir/silent.webm"
fi
bash "$K/mux.sh" "$dir" "$silent" "$out"
