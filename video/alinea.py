"""Mide en qué segundo se dice cada palabra del guion. Escribe <clip>.json junto a cada audio.

Necesita faster-whisper y soundfile (corre local). Uso: python alinea.py escenas/assets/voz/<persona> [clips]
"""
import json, re, sys, unicodedata
from difflib import SequenceMatcher
from pathlib import Path
import numpy as np, soundfile as sf
from faster_whisper import WhisperModel
D = Path(sys.argv[1]); G = dict(re.findall(r'^\*\*(\d+[a-f])\.\*\* (.+)$', (Path(__file__).resolve().parent/'guion.md').read_text(), re.M))
n = lambda s: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
m = WhisperModel('small', device='cpu', compute_type='int8')
for f in sorted(D.glob('*.wav')):
    if sys.argv[2:] and f.stem not in sys.argv[2:]: continue
    a, sr = sf.read(f, dtype='float32'); dur = len(a) / sr
    x = np.interp(np.linspace(0, len(a) - 1, int(dur * 16000)), np.arange(len(a)), a).astype('float32')
    oidas = [w for s in m.transcribe(x, language='es', beam_size=5, word_timestamps=True)[0] for w in s.words]
    pal = G[f.stem].split(); t = [None] * len(pal)
    for b in SequenceMatcher(None, [n(p) for p in pal], [n(w.word) for w in oidas], autojunk=False).get_matching_blocks():
        for k in range(b.size): t[b.a + k] = oidas[b.b + k].start
    ok = sum(v is not None for v in t); peso = np.cumsum([0] + [len(p) + 1 for p in pal])[:-1]
    con = [(0, 0.0)] * (t[0] is None) + [(peso[i], v) for i, v in enumerate(t) if v is not None] + [(peso[-1] + len(pal[-1]) + 1, dur)]
    t = [float(np.interp(peso[i], *zip(*con))) if v is None else float(v) for i, v in enumerate(t)]    # cifras: se interpolan
    f.with_suffix('.json').write_text(json.dumps(dict(duracion=dur, palabras=[[p, round(v, 3)] for p, v in zip(pal, t)]), ensure_ascii=False))
    print(f.stem, f'{dur:.2f} s, {ok} de {len(pal)} palabras reconocidas', '' if ok > .85 * len(pal) else '| oído: ' + ' '.join(w.word.strip() for w in oidas))
