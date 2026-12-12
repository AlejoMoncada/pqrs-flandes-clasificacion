"""Prepara las grabaciones de una persona: quita el código dicho al inicio («cuatro a») y los silencios, iguala el volumen y deja <clip>.wav.

Uso: python prepara_voz.py <persona> <clip>=<archivo> ...     →  escenas/assets/voz/<persona>/<clip>.wav  (el original se copia a originales/)
Después: python alinea.py escenas/assets/voz/<persona>
Necesita faster-whisper, soundfile y ffmpeg. Corre local: el audio no sale del computador.
"""
import re, shutil, subprocess, sys, tempfile, unicodedata
from difflib import SequenceMatcher
from pathlib import Path
import soundfile as sf
from faster_whisper import WhisperModel

AQUI = Path(__file__).resolve().parent; D = AQUI/'escenas/assets/voz'/sys.argv[1]; (D/'originales').mkdir(parents=True, exist_ok=True)
G = dict(re.findall(r'^\*\*(\d+[a-f])\.\*\* (.+)$', (AQUI/'guion.md').read_text(), re.M))
n = lambda s: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
m = WhisperModel('small', device='cpu', compute_type='int8'); AIRE = .12
for par in sys.argv[2:]:
    clip, origen = par.split('=', 1); origen = Path(origen); shutil.copy(origen, D/'originales'/f'{clip}{origen.suffix}')
    with tempfile.TemporaryDirectory() as tmp:
        crudo = Path(tmp)/'crudo.wav'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(origen), '-ac', '1', '-ar', '16000', str(crudo)], check=True)
        x, _ = sf.read(crudo, dtype='float32'); dur = len(x) / 16000; oidas = [w for s in m.transcribe(x, language='es', beam_size=5, word_timestamps=True)[0] for w in s.words]
    pal = [n(p) for p in G[clip].split()]; oid = [n(w.word) for w in oidas]
    bloques = [b for b in SequenceMatcher(None, pal, oid, autojunk=False).get_matching_blocks() if b.size]
    # Empieza en la primera palabra del guion que se oye; si esa no es la primera del guion, retrocede lo que falte para no cortar el comienzo
    ini = oidas[max(0, bloques[0].b - bloques[0].a)].start; fin = oidas[min(len(oidas) - 1, bloques[-1].b + bloques[-1].size - 1 + (len(pal) - bloques[-1].a - bloques[-1].size))].end
    ini, fin = max(0, ini - AIRE), min(dur, fin + AIRE * 2)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ini:.3f}', '-to', f'{fin:.3f}', '-i', str(origen), '-ac', '1', '-ar', '48000',
                    '-af', f'highpass=f=70,loudnorm=I=-17:TP=-1.5:LRA=11,afade=t=in:d=0.03,afade=t=out:st={fin - ini - .06:.3f}:d=0.06', str(D/f'{clip}.wav')], check=True)
    antes = ' '.join(w.word.strip() for w in oidas if w.start < ini) or '—'; reconocidas = sum(b.size for b in bloques)
    print(f'{clip}: {dur:.1f} s → {fin - ini:.1f} s · {reconocidas} de {len(pal)} palabras · recortado al inicio: «{antes}»')
