#!/usr/bin/env bash
# Usage: mux.sh <video-dir> <silent video> <output.mp4>
# Lays each narration line at its timeline offset and trims the lead-in to 1s before the first line.
set -euo pipefail
dir=$1; vid=$2; out=$3
skip=$(python3 -c "import json;print(max(0,json.load(open('$dir/timeline.json'))[0]['at']-1))")
args=(); filt=""; n=0
while read -r id at; do
  args+=(-i "$dir/audio/$id.wav")
  ms=$(python3 -c "print(max(0,int(($at-$skip)*1000)))")
  n=$((n+1)); filt+="[$n:a]adelay=${ms}|${ms}[a$n];"
done < <(python3 -c "import json;[print(b['id'],b['at']) for b in json.load(open('$dir/timeline.json'))]")
mix=""; for i in $(seq 1 $n); do mix+="[a$i]"; done
filt+="${mix}amix=inputs=$n:normalize=0,apad[aout]"
mkdir -p "$(dirname "$out")"
ffmpeg -y -loglevel error -ss "$skip" -i "$vid" "${args[@]}" -filter_complex "$filt" -map 0:v -map "[aout]" \
  -c:v libx264 -preset veryfast -crf 23 -pix_fmt yuv420p -c:a aac -b:a 128k -shortest "$out"
echo "$out $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$out")s"
