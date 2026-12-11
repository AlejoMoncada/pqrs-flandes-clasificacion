#!/usr/bin/env bash
# Voz provisional con el sintetizador del Mac (local, sin internet). Solo sirve para probar el ritmo.
set -euo pipefail
cd "$(dirname "$0")/assets/voz/guia"
grep -E '^\*\*1[a-f]\.\*\*' ../../../../guion.md | while IFS= read -r l; do
  c=$(sed -E 's/^\*\*(1[a-f])\..*/\1/' <<<"$l"); t=$(sed -E 's/^\*\*1[a-f]\.\*\* //' <<<"$l")
  say -v 'Paulina' -r 172 -o "$c.aiff" "$t" </dev/null
  ffmpeg -v error -y -i "$c.aiff" -af "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,loudnorm=I=-17:TP=-2" -ar 48000 -ac 1 -c:a pcm_s16le "$c.wav" </dev/null; rm "$c.aiff"
done
