"""Voz provisional de los párrafos indicados, con el sintetizador del Mac (local). Uso: python voz_guia.py 3a 3b ..."""
import re, subprocess, sys
from pathlib import Path
A = Path(__file__).resolve().parent; S = A/'escenas/assets/voz/guia'; S.mkdir(parents=True, exist_ok=True)
g = dict(re.findall(r'^\*\*(\d+[a-f])\.\*\* (.+)$', (A/'guion.md').read_text(), re.M))
rec = 'silenceremove=start_periods=1:start_threshold=-45dB'
for c in sys.argv[1:]:
    subprocess.run(['say', '-v', 'Paulina', '-r', '168', '-o', S/f'{c}.aiff', g[c].replace('TF-IDF', 'te efe i de efe')], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', S/f'{c}.aiff', '-af', f'{rec},areverse,{rec},areverse,loudnorm=I=-17:TP=-2', '-ar', '48000', '-ac', '1', '-c:a', 'pcm_s16le', S/f'{c}.wav'], check=True); (S/f'{c}.aiff').unlink()
