"""Voz de relleno para las escenas que aún no tienen la grabación real, con voces prefabricadas de Gemini (no son réplicas de nadie).

Uso: GEMINI_API_KEY_FILE=<archivo> python voz_relleno.py [clips]   (sin clips: todos los que no son de William; --de-nuevo reemplaza)
Solo envía a Google el texto del guion. No usar con textos ciudadanos.
"""
import base64, json, os, re, subprocess, sys, urllib.error, urllib.request, wave
from pathlib import Path

AQUI = Path(__file__).resolve().parent; SAL = AQUI/'escenas/assets/voz/guia'; SAL.mkdir(parents=True, exist_ok=True)
MODELO = 'gemini-3.8-flash-lite-tts'                                   # el más económico de los que ofrece la clave
VOCES = {'Noel': 'Puck', 'Sebastián': 'Charon', 'Edgar': 'Orus'}      # una voz distinta por persona, para distinguir los turnos
ESTILO = 'voz natural y cercana, como quien le cuenta una historia a un familiar, ritmo tranquilo, español colombiano, pronunciación clara'
G = (AQUI/'guion.md').read_text(); guion = dict(re.findall(r'^\*\*(\d+[a-f])\.\*\* (.+)$', G, re.M))
persona = {n: p for n, p in re.findall(r'^## Escena (\d+) · .*? — (\w+)', G, re.M)}

def audio(o):
    """Devuelve el bloque de audio más largo de la respuesta."""
    if isinstance(o, dict): return max([v if k == 'data' and isinstance(v, str) else audio(v) for k, v in o.items()] or [''], key=len)
    if isinstance(o, list): return max([audio(v) for v in o] or [''], key=len)
    return ''

pedidos = [a for a in sys.argv[1:] if a != '--de-nuevo'] or [c for c in guion if persona[c[:-1]] in VOCES and '[' not in guion[c]]
clave = Path(os.environ['GEMINI_API_KEY_FILE']).read_text().strip()
for c in pedidos:
    quien = persona[c[:-1]]; assert quien in VOCES, f'{c} no lleva voz de relleno'; assert '[' not in guion[c], f'{c} todavía tiene datos pendientes'
    final = SAL/f'{c}.wav'; marca = SAL/f'{c}.gemini'
    if marca.exists() and '--de-nuevo' not in sys.argv: print(c, 'ya existe'); continue
    cuerpo = {'model': MODELO, 'input': [{'type': 'user_input', 'content': [{'type': 'text', 'text': guion[c], 'annotations': [{'type': 'speech_metadata', 'style': ESTILO}]}]}],
              'response_format': {'type': 'audio'}, 'generation_config': {'speech_config': [{'voice': VOCES[quien]}]}}
    r = urllib.request.Request('https://generativelanguage.googleapis.com/v1beta/interactions', json.dumps(cuerpo).encode(), {'x-goog-api-key': clave, 'Content-Type': 'application/json'})
    try: resp = json.load(urllib.request.urlopen(r, timeout=180))
    except urllib.error.HTTPError as e: sys.exit(f'{c}: HTTP {e.code} {e.read().decode(errors="replace")[:400]}')
    datos = audio(resp)
    if not datos: sys.exit(f'{c}: la respuesta no trae audio')
    crudo = SAL/f'{c}.crudo'; crudo.write_bytes(base64.b64decode(datos))
    recorte = 'silenceremove=start_periods=1:start_threshold=-48dB:start_silence=0.06'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', crudo, '-af', f'{recorte},areverse,{recorte},areverse,highpass=f=70,loudnorm=I=-17:TP=-2', '-ar', '48000', '-ac', '1', '-c:a', 'pcm_s16le', final], check=True); crudo.unlink()
    marca.write_text(f'{MODELO} {VOCES[quien]}\n')
    with wave.open(str(final)) as w: print(c, quien, VOCES[quien], f'{w.getnframes() / w.getframerate():.2f} s', flush=True)
