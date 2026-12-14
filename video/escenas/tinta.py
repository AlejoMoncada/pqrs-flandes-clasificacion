"""Base común de las escenas en tinta: papel, trazo vivo, cámara, personajes, subtítulos y sonido sincronizados con la voz."""
import json, math, random, re, unicodedata, wave
from pathlib import Path
import numpy as np

A = Path(__file__).resolve().parent
TINTA, PAPEL, CORAL, ACERO, MOSTAZA, VERDE, PIEL, HOJA = '#14213d', '#f6ecd9', '#e4572e', '#9fb4bf', '#e3a72f', '#2f5d62', '#c98a63', '#fffaf0'
_g = (A.parent/'guion.md').read_text()
GUION = dict(re.findall(r'^\*\*(\d+[a-f])\.\*\* (.+)$', _g, re.M))
QUIEN = {n: ''.join(c for c in unicodedata.normalize('NFD', p.lower()) if c.isalpha()) for n, p in re.findall(r'^## Escena (\d+) · .*? — (\w+)', _g, re.M)}
plano = lambda s: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
CIFRAS = [('cero coma cuarenta y tres', '0,43'), ('cero coma cuarenta y cinco', '0,45'), ('cero coma cuarenta', '0,40'), ('cero coma treinta y nueve', '0,39'), ('cero coma treinta y cinco', '0,35'), ('cero coma siete', '0,7'), ('quince ejemplos', '15 ejemplos'), ('ocho centésimas', '8 centésimas'), ('cuatro mil seiscientos cuarenta y tres', '4.643'), ('mil trescientas cincuenta y tres', '1.353'), ('mil trescientos cincuenta y tres', '1.353'), ('setecientas ochenta y ocho', '788'),
          ('mil trescientas veintidós', '1.322'), ('ciento cuarenta y siete', '147'), ('trescientas treinta y dos', '332'), ('trescientas cuarenta y una', '341'), ('ciento sesenta y siete', '167'), ('cincuenta y nueve', '59'), ('treinta y seis', '36'), ('quinientas', '500'), ('mil veces', '1.000 veces'), ('quince', '15'), ('veintiuna', '21'), ('cincuenta y ocho por ciento', '58 %'), ('ciento diez millones', '110 millones'), ('uno por ciento', '1 %'), ('veinte por ciento', '20 %'), ('setenta y cinco por ciento', '75 %'), ('veinticuatro por ciento', '24 %')]
rnd = random.Random(42)
personaje = lambda n: (A/'personajes'/f'{n}.svg').read_text()

# ---------- dibujo ----------
def G(i, x, y, dentro, extra=''): return f'<g transform="translate({x} {y})"><g id="{i}" {extra}>{dentro}</g></g>'
def rasgado(x0, y0, x1, y1, paso=38, a=12):
    pts = []
    for (ax, ay), (bx, by) in zip([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], [(x1, y0), (x1, y1), (x0, y1), (x0, y0)]):
        n = max(2, int(math.hypot(bx - ax, by - ay) / paso))
        pts += [(ax + (bx - ax) * k / n + rnd.uniform(-a, a), ay + (by - ay) * k / n + rnd.uniform(-a, a)) for k in range(n)]
    return 'M' + ' L'.join(f'{x:.0f} {y:.0f}' for x, y in pts) + 'Z'
def sombra(x0, y0, x1, y1, paso=16, incl=50, color=TINTA, ancho=3, op=.5):
    d = ' '.join(f'M{x + rnd.uniform(-3, 3):.0f} {y0 + rnd.uniform(-5, 5):.0f}l{-incl:.0f} {y1 - y0 + rnd.uniform(-12, 4):.0f}' for x in np.arange(x0, x1, paso))
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{ancho}" stroke-linecap="round" opacity="{op}"/>'
def caja(x, y, w, h, color=HOJA, grosor=9, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}" stroke="{TINTA}" stroke-width="{grosor}" stroke-linejoin="round" {extra}/>'
def texto(x, y, t, tam, color=TINTA, ancla='middle', mano=False, extra=''):
    return f'<text x="{x}" y="{y}" font-size="{tam}" fill="{color}" text-anchor="{ancla}" font-family="{"Kalam" if mano else "Archivo Narrow"}" font-weight="{400 if mano else 700}" {extra}>{t}</text>'
def trazo(i, d, color=TINTA, ancho=9, extra=''): return f'<path id="{i}" class="traza" pathLength="1" d="{d}" fill="none" stroke="{color}" stroke-width="{ancho}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def sello(t, ancho, tam=100, color=CORAL): return f'<rect x="{-ancho / 2}" y="{-tam * .6}" width="{ancho}" height="{tam * 1.2}" rx="8" fill="none" stroke="{color}" stroke-width="{tam * .13}"/>' + texto(0, tam * .35, t, tam, color, extra=f'letter-spacing="{tam * .08}"')
LINEAS = ['Denuncio que un vecino está', 'construyendo sin licencia e', 'invadiendo el espacio público,', 'pido que hagan una visita.']
def palomita(i, x, y, e=1.0): return trazo(i, f'M{x - 34 * e} {y}l{24 * e} {28 * e}l{50 * e} {-64 * e}', VERDE, 16 * e)
def equis(i, x, y, e=1.0): return trazo(i, f'M{x - 30 * e} {y - 30 * e}l{60 * e} {60 * e}M{x + 30 * e} {y - 30 * e}l{-60 * e} {60 * e}', CORAL, 16 * e)
def carta(con_sello=False):
    """La carta de la escena 1, centrada en (0, 0), de 1000 x 640."""
    return (f'<path d="M-478 -296h1004v642h-1004z" fill="{TINTA}" opacity=".28"/>' + caja(-500, -320, 1000, 640) + f'<path d="M-420 -262h210" stroke="{TINTA}" stroke-width="5"/>'
            + '<path d="M-420 -152H440M-420 -56H440M-420 40H440M-420 136H440" stroke="#c9bfa9" stroke-width="2.5"/>' + ''.join(texto(-420, -175 + 96 * k, l, 62, ancla='start', mano=True) for k, l in enumerate(LINEAS))
            + (f'<g transform="translate(230 222) rotate(-7)">{sello("QUEJA", 376)}</g>' if con_sello else ''))
def cartica(w=120, h=77, color=HOJA, grosor=5):
    """Carta genérica: solo renglones, sin texto."""
    return caja(-w / 2, -h / 2, w, h, color, grosor) + f'<path d="M{-w * .38} {-h * .25}h{w * .7}M{-w * .38} 0h{w * .6}M{-w * .38} {h * .25}h{w * .7}" stroke="{TINTA}" stroke-width="{grosor * .7}" opacity=".5" stroke-linecap="round"/>'

# ---------- voz y sonido ----------
SR = 48000; _r = np.random.default_rng(42)
def ruido(d, lo, hi):
    n = int(d * SR); f = np.fft.rfft(_r.standard_normal(n)); w = np.fft.rfftfreq(n, 1 / SR); f[(w < lo) | (w > hi)] = 0
    x = np.fft.irfft(f, n); return x / (np.abs(x).max() + 1e-9)
def efecto(tipo):
    k = lambda d: np.arange(int(d * SR)) / SR
    if tipo == 'sello': t = k(.45); return .42 * np.sin(2 * np.pi * (62 * t + 14 * (1 - np.exp(-t * 26)))) * np.exp(-t * 12) + .2 * ruido(.45, 150, 2600)[:len(t)] * np.exp(-t * 42)
    if tipo == 'toque': t = k(.16); return .16 * np.sin(2 * np.pi * 170 * t) * np.exp(-t * 32) + .08 * ruido(.16, 500, 4000)[:len(t)] * np.exp(-t * 60)
    if tipo == 'tic': t = k(.03); return .07 * np.sin(2 * np.pi * 2300 * t) * np.exp(-t * 170)
    if tipo == 'papel': t = np.linspace(0, 1, int(.5 * SR)); return .07 * ruido(.5, 900, 5000)[:len(t)] * np.sin(np.pi * t) ** 2
    if tipo == 'soplo': t = np.linspace(0, 1, int(.9 * SR)); return .08 * ruido(.9, 250, 2200)[:len(t)] * np.sin(np.pi * t) ** 2
    if tipo == 'pluma': t = k(.6); return .04 * ruido(.6, 2200, 7500)[:len(t)] * (.25 + .75 * np.abs(np.sin(2 * np.pi * 4.5 * t)) ** 1.5) * np.minimum(1, np.minimum(t, .6 - t) / .05)
    raise KeyError(tipo)

# Párrafos que no usan la grabación de su autor: 12b no se grabó; en 3a, 12c y 9c la transcripción no confirma la cifra o el final del guion
REEMPLAZO = {'3a': 'guia', '12b': 'guia', '12c': 'guia', '9c': 'guia'}

class Escena:
    def __init__(s, n, voz=None, inicio=.5, aire=.45, cola=1.0, extra={}, clips=None):
        """extra: segundos adicionales de silencio después de un clip, por ejemplo {'2a': .8}."""
        s.n = n; s.clips = clips or [c for c in GUION if c[:-1] == str(n)]; quien = voz or QUIEN[str(n)]
        s.dir = A/'assets/voz'/quien          # cada clip que falte en la voz de la persona usa la voz guía
        s.dirs = {c: A/'assets/voz'/REEMPLAZO[c] if c in REEMPLAZO else s.dir if (s.dir/f'{c}.json').exists() else A/'assets/voz/guia' for c in s.clips}
        s.d = {c: json.loads((s.dirs[c]/f'{c}.json').read_text()) for c in s.clips}; s.v = {}; t = inicio
        for c in s.clips: s.v[c] = t; t += s.d[c]['duracion'] + aire + extra.get(c, 0)
        s.total = round(t - aire + cola, 2); s.sonidos = []; s.js = []; s.subs = []
    def t(s, clip, palabra=None, k=0, mas=0.0):
        """Segundo en que se dice la palabra (la número k que empiece así), o el inicio del clip."""
        if palabra is None: return round(s.v[clip] + mas, 3)
        w = s.d[clip]['palabras']; v = [x for p, x in w if plano(p) == plano(palabra)] or [x for p, x in w if plano(p).startswith(plano(palabra))]
        return round(s.v[clip] + v[k] + mas, 3)
    def fin(s, clip, mas=0.0): return round(s.v[clip] + s.d[clip]['duracion'] + mas, 3)
    def suena(s, tipo, *tiempos): s.sonidos += [(tipo, t) for t in tiempos]
    def anima(s, codigo): s.js.append(codigo)
    @staticmethod
    def _cifras(p):
        """En pantalla, los números van en cifras; la voz los dice en palabras."""
        sal, i = [], 0
        while i < len(p):
            for frase, num in CIFRAS:
                f = frase.split()
                if [plano(w) for w, _ in p[i:i + len(f)]] == [plano(x) for x in f]:
                    sal.append([num + re.sub(r'^.*?([.,:;]*)$', r'\1', p[i + len(f) - 1][0]), p[i][1]]); i += len(f); break
            else: sal.append(list(p[i])); i += 1
        return sal
    @staticmethod
    def _reparte(W, q, maximo):
        """Divide una frase en renglones parejos, sin dejar al final una preposición o un artículo."""
        largo = lambda b: len(' '.join(W[i] for i in b))
        if largo(q) <= maximo: return [q]
        def costo(c):
            a, b = q[:c], q[c:]; w = W[a[-1]]
            return abs(largo(a) - largo(b)) - 22 * w.endswith(',') + 60 * (plano(w) in 'de la el los las le y o ni que en con a un una del al su es se no mas cada tres cinco cada'.split())
        c = min(range(2, len(q) - 1), key=costo)
        return Escena._reparte(W, q[:c], maximo) + Escena._reparte(W, q[c:], maximo)
    def subtitulos(s, maximo=46):
        for c in s.clips:
            p = s._cifras(s.d[c]['palabras']); W = [w for w, _ in p]; partes, act = [], []
            for k, w in enumerate(W):
                act.append(k)
                if re.search(r'[.?!:;]$', w) or k + 1 == len(W): partes.append(act); act = []
            bloques = [b for q in partes for b in s._reparte(W, q, maximo)]
            for j, b in enumerate(bloques):
                a = s.v[c] + p[b[0]][1]; z = s.v[c] + p[bloques[j + 1][0]][1] if j + 1 < len(bloques) else s.fin(c, .2)
                yield a, z, ' '.join(p[i][0] for i in b)
    def escribe(s, mundo, camara, defs='', encima='', fondo=PAPEL, sub_arriba=(), capa=''):
        """sub_arriba: intervalos (desde, hasta) en que el subtítulo va arriba para no tapar el dibujo."""
        subs = ''.join(f'<div id="sub{i}" class="clip" data-start="{a:.3f}" data-duration="{max(.2, z - a):.3f}" data-track-index="2"><p class="sub{" arriba" if any(p <= a < q for p, q in sub_arriba) else ""}"><span>{x}</span></p></div>\n' for i, (a, z, x) in enumerate(s.subtitulos()))
        voces = ''.join(f'<audio id="voz-{c}" data-start="{s.v[c]:.3f}" data-duration="{s.d[c]["duracion"]:.3f}" data-track-index="4" src="{(s.dirs[c]/f"{c}.wav").relative_to(A)}"></audio>\n' for c in s.clips)
        html = PLANTILLA
        for k, v in dict(TOTAL=f'{s.total}', DEFS=defs, MUNDO=mundo, ENCIMA=encima, CAPA=capa, SUBS=subs, VOCES=voces, FONDO=fondo, CAMARA=json.dumps(camara), ANIMA='\n'.join(s.js), NUM=str(s.n)).items(): html = html.replace(f'@@{k}@@', v)
        (A/'index.html').write_text(html)
        x = np.zeros(int(s.total * SR) + SR)
        for tipo, t in s.sonidos:
            if tipo == 'sello': t -= .01
            e = efecto(tipo); i = int(t * SR); x[i:i + len(e)] += e[:len(x) - i]
        with wave.open(str(A/'assets/sonido.wav'), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x[:int(s.total * SR)], -.9, .9) * 32767).astype('<i2').tobytes())
        print(f'escena {s.n}: {s.total} s, voz de', ', '.join(f'{c} {d.name}' for c, d in s.dirs.items()))

PLANTILLA = '''<!doctype html>
<html lang="es" data-resolution="landscape"><head>
<meta charset="UTF-8" /><meta name="viewport" content="width=1920, height=1080" /><title>PQRS: escena @@NUM@@</title>
<script src="assets/gsap.min.js"></script>
<style>
@font-face { font-family: "Kalam"; src: url("assets/kalam.ttf"); font-display: block; }
@font-face { font-family: "Archivo Narrow"; src: url("assets/archivo.ttf"); font-weight: 700; font-display: block; }
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1920px; height: 1080px; overflow: hidden; background: @@FONDO@@; }
#root { position: relative; width: 1920px; height: 1080px; overflow: hidden; background: @@FONDO@@; font-family: "Archivo Narrow", sans-serif; font-weight: 700; color: #14213d; }
.clip { position: absolute; inset: 0; }
svg { position: absolute; inset: 0; width: 1920px; height: 1080px; }
.t { stroke: #14213d; stroke-width: 9; stroke-linejoin: round; stroke-linecap: round; }
.f { stroke: #14213d; stroke-width: 5; fill: none; stroke-linecap: round; stroke-linejoin: round; }
.h { stroke: #14213d; stroke-width: 3; fill: none; stroke-linecap: round; opacity: .55; }
.traza { stroke-dasharray: 1 2; stroke-dashoffset: 1.02; }
.sub { position: absolute; left: 0; right: 0; bottom: 54px; text-align: center; }
.sub.arriba { bottom: auto; top: 48px; }
.sub span { display: inline-block; background: #14213d; color: #f6ecd9; font-size: 46px; line-height: 1.2; padding: 12px 30px 14px; box-shadow: 0 0 0 3px #f6ecd9; }
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="@@TOTAL@@" data-width="1920" data-height="1080">
<div id="escena" class="clip" data-start="0" data-duration="@@TOTAL@@" data-track-index="0" data-layout-ignore>
<svg viewBox="0 0 1920 1080" aria-hidden="true"><defs>
<filter id="pluma" filterUnits="userSpaceOnUse" x="0" y="0" width="1920" height="1080"><feTurbulence id="ruido" type="fractalNoise" baseFrequency=".022" numOctaves="2" seed="1" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="6" xChannelSelector="R" yChannelSelector="G"/></filter>
<filter id="grano" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".75" numOctaves="2" seed="5"/><feColorMatrix values="0 0 0 0 .08  0 0 0 0 .13  0 0 0 0 .24  0 0 0 1.1 -.47"/></filter>
@@DEFS@@</defs>
<g filter="url(#pluma)"><rect width="1920" height="1080" fill="@@FONDO@@"/><g id="cam"><g transform="scale(.01)">@@MUNDO@@</g></g>@@ENCIMA@@</g>
<rect width="1920" height="1080" filter="url(#grano)" opacity=".5"/></svg></div>
@@CAPA@@@@SUBS@@<audio id="sonido" data-start="0" data-duration="@@TOTAL@@" data-track-index="5" src="assets/sonido.wav"></audio>
@@VOCES@@</div>
<script>
const FIN = @@TOTAL@@, tl = gsap.timeline({ paused: true });
// Cámara: encuadra (x, y) con aumento z. El zoom avanza en escala geométrica.
const vista = ([x, y, z]) => `translate(${960 - x * z} ${540 - y * z}) scale(${z * 100})`;
let cam = @@CAMARA@@; gsap.set("#cam", { attr: { transform: vista(cam) } });
const geo = (a, b, e) => p => Math.abs(a - b) < 1e-9 ? e(p) : (a * Math.pow(b / a, e(p)) - a) / (b - a);
function mueve(v, at, hasta, e = "power2.inOut") { tl.fromTo("#cam", { attr: { transform: vista(cam) } }, { attr: { transform: vista(v) }, duration: Math.max(.05, hasta - at), ease: geo(cam[2], v[2], gsap.parseEase(e)), immediateRender: false }, at); cam = v; }
function corta(v, at) { tl.set("#cam", { attr: { transform: vista(v) } }, at); cam = v; }
const traza = (q, at, dur = .5, e = "power1.inOut") => tl.to(q, { strokeDashoffset: 0, duration: dur, ease: e }, at);
const brota = (q, at, dur = .35) => tl.fromTo(q, { opacity: 0, scale: .6, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: dur, ease: "back.out(1.8)" }, at);
const cae = (q, at, y = -700, dur = .4) => tl.fromTo(q, { opacity: 0, y }, { opacity: 1, y: 0, duration: dur, ease: "power3.in" }, at - dur);
const aparece = (q, at, dur = .25) => tl.fromTo(q, { opacity: 0 }, { opacity: 1, duration: dur }, at);
const estampa = (q, at) => tl.fromTo(q, { opacity: 0, scale: 2.2, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: .16, ease: "power4.in" }, at - .16);
const tiembla = (at, a = 14) => [[0, 1], [-.5, -.6], [.35, .4], [-.2, -.2], [0, 0]].forEach(([x, y], k) => tl.set("#escena", { x: x * a, y: y * a }, at + k * .05));
for (let i = 1; i < FIN * 8; i++) tl.set("#ruido", { attr: { seed: 1 + i % 4 } }, i / 8);
@@ANIMA@@
document.querySelectorAll(".sub span").forEach(s => tl.fromTo(s, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: .14, ease: "power3.out" }, +s.closest(".clip").dataset.start));
tl.to({}, { duration: .05 }, FIN - .05);
window.__timelines = window.__timelines || {}; window.__timelines["main"] = tl; tl.seek(0);
</script></body></html>
'''
