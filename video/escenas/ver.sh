#!/usr/bin/env bash
# Revisa una escena: ./ver.sh 2 1.5 3 4.2 …   (genera, valida y arma una hoja de fotogramas en renders/hoja-N.png)
set -euo pipefail; cd "$(dirname "$0")"; n=$1; shift
../../../.venv/bin/python "e$(printf %02d "$n").py" 2>/dev/null; npm run check 2>&1 | grep -E "✗|◇  Check|error:" || true
npx --yes hyperframes@0.9.61 snapshot --at "$(IFS=,; echo "$*")" >/dev/null 2>&1
d=$(ls -td .hyperframes/artifacts/snapshots/*/ | head -1); ffmpeg -v error -y -pattern_type glob -i "$d/frame-*.png" -vf "scale=800:-1,tile=3x6:padding=6" -frames:v 1 "renders/hoja-$n.png"
