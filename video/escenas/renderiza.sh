#!/usr/bin/env bash
# Renderiza escenas completas, una a la vez: ./renderiza.sh 2 3 4 5   → renders/escena-0N.mp4
set -euo pipefail; cd "$(dirname "$0")"
for n in "$@"; do
  ../../../.venv/bin/python "e$(printf %02d "$n").py"; npm run check 2>&1 | grep -E "✗|◇  Check|error:" || true
  npx --yes hyperframes@0.9.61 render -o "renders/t$n.mp4" >"renders/t$n.log" 2>&1
  ffmpeg -v error -y -i "renders/t$n.mp4" -c:v libx264 -preset slow -crf 24 -pix_fmt yuv420p -r 30 -c:a aac -ar 48000 -ac 2 -b:a 160k -movflags +faststart "renders/escena-$(printf %02d "$n").mp4"
  rm "renders/t$n.mp4" "renders/t$n.log"; ffprobe -v error -show_entries format=duration -of csv=p=0 "renders/escena-$(printf %02d "$n").mp4"
done
