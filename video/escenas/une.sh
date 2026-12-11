#!/usr/bin/env bash
# Une las escenas terminadas, en orden: ./une.sh ../salida.mp4 2 3 4 …   (la escena 1 es el gancho y siempre va primero)
set -euo pipefail; cd "$(dirname "$0")"; o=$1; shift
in=(-i ../gancho/renders/gancho-tinta-v3-voz-william.mp4); f="[0:v][0:a]"; k=1
for n in "$@"; do in+=(-i "renders/escena-$(printf %02d "$n").mp4"); f+="[$k:v][$k:a]"; k=$((k+1)); done
ffmpeg -v error -y "${in[@]}" -filter_complex "${f}concat=n=$k:v=1:a=1[v][a]" -map "[v]" -map "[a]" -c:v libx264 -preset slow -crf 25 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart "$o"
ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$o"
