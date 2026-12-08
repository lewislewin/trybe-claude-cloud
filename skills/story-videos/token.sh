#!/usr/bin/env bash
# Usage: token.sh [email]   Prints an API token for a seeded user (default lewis@try.be) and saves it to
# $STORY_VIDEOS_CACHE/token, for curl set-up and clean-up calls around a recording.
set -euo pipefail
email=${1:-lewis@try.be}
C="${STORY_VIDEOS_CACHE:-$HOME/.cache/story-videos}"; mkdir -p "$C"
cd "${TRYBE_ROOT:-/home/user/trybe}"
T=$(./bin/dev serve token "$email" 2>/dev/null | grep -E '^eyJ' | tail -1 || true)
[ -n "$T" ] || T=$(./bin/dev artisan auth tinker --execute "echo \App\User::where('email', '$email')->first()?->createToken('cli')->accessToken, PHP_EOL;" 2>/dev/null | grep -E '^eyJ' | tail -1)
[ -n "$T" ] || { echo "token.sh: no token for $email" >&2; exit 1; }
echo "$T" > "$C/token"; echo "$T"
