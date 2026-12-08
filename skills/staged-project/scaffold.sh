#!/usr/bin/env bash
# Usage: scaffold.sh <slug> "<Project name>"   Creates /home/user/trybe/.scratch/<slug>/ for a staged project.
set -euo pipefail
slug=$1; name=${2:-$1}
T="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)/templates"
D="${TRYBE_ROOT:-/home/user/trybe}/.scratch/$slug"
mkdir -p "$D"/{decisions,rec,videos,sources}
for f in brief options-map stage-pitch build-spec; do
  n=$([ $f = brief ] && echo 00-brief.md || echo $f.md)
  [ -e "$D/$n" ] || sed "s/<Project name>/$name/g" "$T/$f.md" > "$D/$n"
done
cat > "$D/README.md" <<EOT
# $name

Status: exploring

| File | What |
|---|---|
| 00-brief.md | Explore output: deck digest, evidence, code today, v1 candidate |
| decisions/ | Decision ticket drafts, one per file (templates/decision-ticket.md) |
| options-map.md | Draft options map, published as a Linear document |
| stage-pitch.md | Draft stage pitch / product review issue (staged track) |
| build-spec.md | Build spec with slices (defined track; or the approved stage's spec) |
| rec/ | One folder per video (story-videos skill) |
| videos/ | Finished videos |
| sources/ | The deck, PRD or notes this started from |

Linear: (project, tickets and docs once published)
Prototype branch: (once started)
EOT
echo "$D"
