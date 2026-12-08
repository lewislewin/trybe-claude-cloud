#!/usr/bin/env bash
# Usage: linear-upload.sh <file> <uploadUrl> '<headers JSON>'
# The second half of a Linear upload. First call mcp__Linear__prepare_file_upload with the file's
# name, content type (video/mp4) and size (stat -c %s), then pass its uploadUrl and headers here.
# Link the assetUrl it returned, without any ?signature=... (Linear adds that when it reads a doc back).
set -euo pipefail
file=$1; url=$2; headers=${3:-'{}'}
args=()
while IFS= read -r h; do args+=(-H "$h"); done < <(python3 -c 'import json,sys;[print(f"{k}: {v}") for k,v in json.loads(sys.argv[1]).items()]' "$headers")
code=$(curl -s -o /dev/null -w '%{http_code}' -X PUT "${args[@]}" --data-binary @"$file" "$url")
echo "upload $file: HTTP $code"
[ "${code:0:1}" = 2 ]
