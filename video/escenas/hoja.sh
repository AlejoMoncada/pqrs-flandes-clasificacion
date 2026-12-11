#!/usr/bin/env bash
# Hoja de fotogramas de un MP4: ./hoja.sh salida.png video seg [video seg …]
set -euo pipefail; o=$1; shift; d=$(mktemp -d); i=0
while (($#)); do ffmpeg -v error -y -ss "$2" -i "$1" -frames:v 1 -vf scale=800:-1 "$d/$(printf %02d $i).png"; i=$((i+1)); shift 2; done
ffmpeg -v error -y -pattern_type glob -i "$d/*.png" -vf "tile=3x$(((i+2)/3)):padding=6" -frames:v 1 "$o"
