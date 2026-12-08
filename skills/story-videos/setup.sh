#!/usr/bin/env bash
# Installs the narration voice (Kokoro, offline) into $STORY_VIDEOS_CACHE, default ~/.cache/story-videos.
# Safe to run again: it skips what's already there. The models are ~350 MB, downloaded once per container.
set -euo pipefail
C="${STORY_VIDEOS_CACHE:-$HOME/.cache/story-videos}"
mkdir -p "$C/kokoro"
if [ ! -x "$C/venv/bin/python" ]; then
  python3 -m venv "$C/venv"
fi
"$C/venv/bin/python" -c 'import kokoro_onnx, soundfile, pygments' 2>/dev/null \
  || "$C/venv/bin/pip" install -q kokoro-onnx soundfile pygments
base=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  [ -s "$C/kokoro/$f" ] || curl -sfL -o "$C/kokoro/$f" "$base/$f"
done
command -v ffmpeg >/dev/null || { echo "story-videos: ffmpeg is missing (apt-get install -y ffmpeg)" >&2; exit 1; }
echo "story-videos: ready in $C"
