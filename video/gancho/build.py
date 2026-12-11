"""Prueba de estilo en tinta: gancho de 31,5 s. Genera index.html y assets/sonido.wav.

La voz marca los tiempos: un clip por párrafo del guion en assets/voz/<carpeta>/1a.wav … 1f.wav.
Uso: python build.py [carpeta]   (por defecto «guia», voz provisional del Mac). El texto de la carta y el 24 % son los de la demo
del dashboard («Obra sin permiso», carta inventada). El muro tiene 41 x 33 = 1.353 cartas, una por caso.
"""
import json, math, random, sys, wave
from pathlib import Path
import numpy as np

VOZ = Path('assets/voz')/(sys.argv[1] if len(sys.argv) > 1 else 'guia')
GUION = {
    'a': ['Alguien le escribe a la alcaldía.', 'Denuncia que un vecino construye', 'sin licencia y pide una visita.'],
    'b': ['Un modelo lee la carta.'],
    'c': ['Y le pone un sello: queja.', 'Se equivocó.'],
    'd': ['Pero miren su confianza:', 'veinticuatro por ciento.'],
    'e': ['Está dudando. Por eso no decide solo:', 'la carta pasa a una persona.'],
    'f': ['Esa carta la inventamos para este video.', 'Las solicitudes reales con las que trabajamos', 'son mil trescientas cincuenta y tres.', '¿Quién decide de qué tipo es cada una?'],
}
def dura(k):
    with wave.open(str(VOZ/f'1{k}.wav')) as w: return w.getnframes() / w.getframerate()
D = {k: dura(k) for k in GUION}
MARCAS = json.loads((VOZ/'marcas.json').read_text()) if (VOZ/'marcas.json').exists() else {}   # segundos medidos dentro de cada clip
def frac(k, n):
    if n < len(GUION[k]) and f'1{k}' in MARCAS: return MARCAS[f'1{k}'][n] / D[k]
    return sum(map(len, GUION[k][:n])) / sum(map(len, GUION[k]))      # parte del clip dicha antes de la frase n
V, T = {'a': .6}, {'escribe': .5, 'abre': 2.3}                                     # inicio de cada clip y de cada movimiento
T['robot'] = max(V['a'] + D['a'] + .25, 8.3); V['b'] = T['robot'] + .45
T['baja'] = max(V['b'] + D['b'] + .15, T['robot'] + 2.4); V['c'] = T['baja'] + .2
T['golpe'] = max(T['baja'] + .95, V['c'] + MARCAS.get('queja', D['c'] * frac('c', 1) * .78)); T['dial'] = max(V['c'] + D['c'] + .35, T['golpe'] + 1.8); V['d'] = T['dial'] + .15
T['aguja'] = V['d'] + D['d'] * frac('d', 1) - .1; T['duda'] = max(V['d'] + D['d'] + .35, T['aguja'] + 1.5); V['e'] = T['duda'] + .25
T['pasa'] = max(V['e'] + D['e'] * frac('e', 1) - .5, T['duda'] + 1.6); T['muro'] = max(V['e'] + D['e'] + .5, T['pasa'] + 4.4); V['f'] = T['muro'] + .1
T['titulo'] = V['f'] + D['f'] * frac('f', 3) - .1; TOTAL = round(V['f'] + D['f'] + 1.6, 2)
T = {k: round(v, 3) for k, v in T.items()}
TINTA, PAPEL, CORAL, ACERO, MOSTAZA, PIEL = '#14213d', '#f6ecd9', '#e4572e', '#9fb4bf', '#e3a72f', '#c98a63'
R, P = 230, 1700                                           # centro del modelo y de la persona
rnd = random.Random(42)

def rasgado(x0, y0, x1, y1, paso=38, a=15):
    """Rectángulo de papel con los bordes rasgados."""
    pts = []
    for (ax, ay), (bx, by) in zip([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], [(x1, y0), (x1, y1), (x0, y1), (x0, y0)]):
        n = max(2, int(math.hypot(bx - ax, by - ay) / paso))
        pts += [(ax + (bx - ax) * k / n + rnd.uniform(-a, a), ay + (by - ay) * k / n + rnd.uniform(-a, a)) for k in range(n)]
    return 'M' + ' L'.join(f'{x:.0f} {y:.0f}' for x, y in pts) + 'Z'
def sombreado(x0, y0, x1, y1, paso=16, incl=50):
    """Líneas de plumilla en diagonal."""
    return ' '.join(f'M{x + rnd.uniform(-3, 3):.0f} {y0 + rnd.uniform(-5, 5):.0f}l{-incl:.0f} {y1 - y0 + rnd.uniform(-14, 5):.0f}' for x in np.arange(x0, x1, paso))
def arco(cx, cy, r, a, b):
    p = lambda g: (cx - r * math.cos(math.pi * g), cy - r * math.sin(math.pi * g))
    (x, y), (u, v) = p(a), p(b)
    return f'M{x:.1f} {y:.1f}A{r} {r} 0 0 1 {u:.1f} {v:.1f}'

LINEAS = [('Denuncio que un vecino está', 750), ('construyendo sin licencia e', 707), ('invadiendo el espacio público,', 764), ('pido que hagan una visita.', 686)]
X0, Y0, DY = -420, -175, 96
clips = ''.join(f'<clipPath id="cl{i}"><rect id="rv{i}" x="{X0 - 12}" y="{Y0 + i * DY - 72}" width="0" height="104"/></clipPath>' for i in range(4))
lineas = ''.join(f'<text clip-path="url(#cl{i})" x="{X0}" y="{Y0 + i * DY}" textLength="{w}">{t}</text>' for i, (t, w) in enumerate(LINEAS))

COLS, FILAS, CX, CY = 41, 33, 1194, 834
assert COLS * FILAS == 1353
muro = ''.join(f'<use href="#mini" x="{(c - COLS // 2) * CX}" y="{(f - FILAS // 2) * CY}"/>' for f in range(FILAS) for c in range(COLS) if (c, f) != (COLS // 2, FILAS // 2))
marcas = ''.join(f'<path d="{arco(R, -590, 132, g - .0001, g)}"/>' for g in ()) + ''.join(
    f'<path d="M{R - 150 * math.cos(math.pi * g):.1f} {-590 - 150 * math.sin(math.pi * g):.1f}L{R - 128 * math.cos(math.pi * g):.1f} {-590 - 128 * math.sin(math.pi * g):.1f}"/>' for g in np.arange(0, 1.01, .1))
gotas = ''.join(f'<circle cx="{math.cos(a) * d * 1.5:.0f}" cy="{math.sin(a) * d * .75:.0f}" r="{r:.1f}"/>' for a, d, r in ((rnd.uniform(0, 6.28), rnd.uniform(135, 215), rnd.uniform(2.5, 9)) for _ in range(26)))

FONDO = rasgado(R - 620, -1500, R + 560, -120)
html = f'''<!doctype html>
<html lang="es" data-resolution="landscape">
<head>
<meta charset="UTF-8" /><meta name="viewport" content="width=1920, height=1080" /><title>PQRS: gancho en tinta</title>
<script src="assets/gsap.min.js"></script>
<style>
@font-face {{ font-family: "Kalam"; src: url("assets/kalam.ttf"); font-display: block; }}
@font-face {{ font-family: "Archivo Narrow"; src: url("assets/archivo.ttf"); font-weight: 700; font-display: block; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: 1920px; height: 1080px; overflow: hidden; background: {PAPEL}; }}
#root {{ position: relative; width: 1920px; height: 1080px; overflow: hidden; background: {PAPEL}; font-family: "Archivo Narrow", sans-serif; font-weight: 700; color: {TINTA}; }}
.clip {{ position: absolute; inset: 0; }}
svg {{ position: absolute; inset: 0; width: 1920px; height: 1080px; }}
.t {{ stroke: {TINTA}; stroke-width: 9; stroke-linejoin: round; stroke-linecap: round; }}
.f {{ stroke: {TINTA}; stroke-width: 5; fill: none; stroke-linecap: round; stroke-linejoin: round; }}
.h {{ stroke: {TINTA}; stroke-width: 3; fill: none; stroke-linecap: round; opacity: .55; }}
.mano {{ font-family: "Kalam"; font-size: 62px; fill: {TINTA}; }}
.sello {{ font-family: "Archivo Narrow"; font-weight: 700; }}
.sub {{ position: absolute; left: 0; right: 0; bottom: 54px; text-align: center; }}
.sub span {{ display: inline-block; background: {TINTA}; color: {PAPEL}; font-size: 46px; line-height: 1.2; padding: 12px 30px 14px; }}
.sub.lado {{ text-align: left; left: 64px; bottom: 560px; width: 440px; }}
.nota {{ position: absolute; left: 56px; top: 44px; font-size: 28px; background: {PAPEL}; padding: 6px 14px; }}
.titulo {{ position: absolute; left: 0; right: 0; top: 690px; text-align: center; }}
.titulo div {{ display: inline-block; background: {PAPEL}; padding: 26px 64px 32px; clip-path: polygon(0 6%, 12% 0, 31% 5%, 52% 1%, 74% 6%, 100% 0, 99% 48%, 100% 95%, 78% 100%, 55% 95%, 33% 100%, 14% 95%, 0 100%, 1% 52%); }}
.titulo h1 {{ font-size: 92px; line-height: 1.05; letter-spacing: -.01em; }}
.titulo p {{ font-size: 40px; color: #b23a17; margin-top: 8px; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1920" data-height="1080">
<div id="escena" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="0">
<svg viewBox="0 0 1920 1080" aria-hidden="true">
<defs>
  <filter id="pluma" filterUnits="userSpaceOnUse" x="0" y="0" width="1920" height="1080"><feTurbulence id="ruido" type="fractalNoise" baseFrequency=".022" numOctaves="2" seed="1" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="7" xChannelSelector="R" yChannelSelector="G"/></filter>
  <filter id="grano" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".75" numOctaves="2" seed="5"/><feColorMatrix values="0 0 0 0 .08  0 0 0 0 .13  0 0 0 0 .24  0 0 0 1.1 -.47"/></filter>
  {clips}<clipPath id="cf"><path d="{FONDO}"/></clipPath><clipPath id="cs"><circle cx="{P + 30}" cy="-600" r="430"/></clipPath>
  <g id="mini"><rect x="-500" y="-320" width="1000" height="640" fill="{PAPEL}"/><path id="miniT" d="M-400 -180H330M-400 -60H280M-400 60H340M-400 180H120" stroke="{TINTA}" stroke-width="44" opacity=".5"/></g>
</defs>
<g filter="url(#pluma)"><rect width="1920" height="1080" fill="{PAPEL}"/>
<g id="cam"><g transform="scale(.01)">
  <g id="mundo">
    <path d="{FONDO}" fill="{TINTA}"/>
    <path clip-path="url(#cf)" d="{sombreado(R - 560, -1520, R + 900, -100, 30, 330)}" stroke="#34466e" stroke-width="3" fill="none"/>
    <circle cx="{P + 30}" cy="-600" r="430" fill="{MOSTAZA}"/>
    <path clip-path="url(#cs)" d="{sombreado(P - 300, -1030, P + 640, -170, 34, 180)}" class="h"/>
    <path d="M-1400 330H3000" class="t"/><path d="{sombreado(-1300, 350, 2900, 440, 46, 60)}" class="h"/>

    <g id="persona">
      <path d="M{P - 360} -250q10 -120 130 -150l150 -42h160l150 42q120 30 130 150v70h-720z" fill="#2f5d62" class="t"/>
      <path d="{sombreado(P + 190, -385, P + 350, -230, 15, 34)}" class="h"/>
      <path d="M{P - 78} -520v84q78 74 156 0v-84z" fill="{PIEL}" class="t"/><path d="M{P - 78} -440l78 92l78 -92" fill="{PAPEL}" class="t"/>
      <g id="cabeza">
        <circle cx="{P + 60}" cy="-960" r="86" fill="{TINTA}"/>
        <path d="M{P - 190} -650q-40 -250 190 -262q232 10 190 262q-20 60 -50 80h-280q-36 -24 -50 -80z" fill="{TINTA}"/>
        <path d="M{P - 152} -742q0 -92 152 -92t152 92v96q-8 136 -152 170q-144 -34 -152 -170z" fill="{PIEL}" class="t"/>
        <path d="M{P - 158} -724q30 -116 182 -120q110 4 134 110q-70 -14 -124 -66q-60 62 -192 76z" fill="{TINTA}"/>
        <path d="M{P - 152} -700q-34 -6 -32 30t36 34M{P + 152} -700q34 -6 32 30t-36 34" fill="{PIEL}" class="t"/>
        <circle cx="{P - 176}" cy="-618" r="13" fill="{CORAL}"/><circle cx="{P + 176}" cy="-618" r="13" fill="{CORAL}"/>
        <path d="{sombreado(P + 108, -690, P + 150, -560, 13, 22)}" class="h"/>
        <g id="ojosP"><ellipse cx="{P - 68}" cy="-672" rx="34" ry="24" fill="{PAPEL}"/><ellipse cx="{P + 68}" cy="-672" rx="34" ry="24" fill="{PAPEL}"/><g id="pupP"><circle cx="{P - 68}" cy="-672" r="15" fill="{TINTA}"/><circle cx="{P + 68}" cy="-672" r="15" fill="{TINTA}"/></g></g>
        <circle cx="{P - 68}" cy="-670" r="56" fill="none" class="t"/><circle cx="{P + 68}" cy="-670" r="56" fill="none" class="t"/><path d="M{P - 12} -676q12 -12 24 0" class="t" fill="none"/>
        <path id="cejasP" d="M{P - 118} -744q44 -24 88 -4M{P + 30} -748q44 -20 88 4" class="t" style="stroke-width:13" fill="none"/>
        <path d="M{P + 4} -650q22 48 -14 54" class="f"/><path d="M{P - 40} -548q42 14 78 -6" class="t" fill="none"/>
      </g>
    </g>
  </g>

  <g id="muro" opacity="0"><rect x="{P - 60000}" y="-40000" width="120000" height="80000" fill="{TINTA}"/><g transform="translate({P} 0)">{muro}</g></g>

  <g id="carta">
    <path id="sombra" d="M-478 -296h1004v642h-1004z" fill="{TINTA}" opacity=".28"/>
    <path id="hoja" d="M-500 -320h1000v640h-1000z" fill="#fffaf0" class="t"/>
    <g id="cuerpo"><path d="M-420 -262h210" class="f" stroke-width="5"/><path d="M-420 -152H440M-420 -56H440M-420 40H440M-420 136H440" stroke="#c9bfa9" stroke-width="2.5"/>
    <g class="mano">{lineas}</g></g>
    <g id="marca" transform="translate({R} 222) rotate(-7)" opacity="0"><g fill="{CORAL}"><rect x="-188" y="-58" width="376" height="116" rx="8" fill="none" stroke="{CORAL}" stroke-width="13"/><text data-layout-ignore class="sello" x="0" y="35" font-size="100" text-anchor="middle" letter-spacing="10">QUEJA</text></g></g>
    <g id="gotas" transform="translate({R} 222)" fill="{CORAL}" opacity="0">{gotas}</g>
  </g>
  <g id="manos"><path d="M{P - 560} 40q10 -56 70 -50l74 8q30 10 8 30q36 6 20 32q22 14 2 34q10 24 -22 28l-92 4q-60 0 -60 -86z" fill="{PIEL}" class="t"/><path d="M{P + 560} 40q-10 -56 -70 -50l-74 8q-30 10 -8 30q-36 6 -20 32q-22 14 -2 34q-10 24 22 28l92 4q60 0 60 -86z" fill="{PIEL}" class="t"/>
    <path d="M{P - 552} 20q-190 40 -60 320h120q-60 -120 14 -216zM{P + 552} 20q190 40 60 320h-120q60 -120 -14 -216z" fill="#2f5d62" class="t"/></g>
    <g id="modelo">
      <g id="brazo"><path d="M{R - 34} -1050V-420h68V-1050z" fill="{MOSTAZA}" class="t"/><path d="M{R - 70} -471h140l22 46h-184z" fill="{CORAL}" class="t"/><path d="M{R - 196} -425h392v104h-392z" fill="{CORAL}" class="t"/><path d="{sombreado(R - 160, -412, R + 190, -336, 18, 18)}" class="h"/></g>
      <path d="M{R} -1185V-1262" class="t"/><circle cx="{R}" cy="-1280" r="24" fill="{CORAL}" class="t"/>
      <path d="M{R - 70} -800h140v60h-140z" fill="{ACERO}" class="t"/>
      <path d="M{R - 265} -1180h530q26 0 26 28v318q0 28 -26 28h-530q-26 0 -26 -28v-318q0 -28 26 -28z" fill="{ACERO}" class="t"/>
      <path d="{sombreado(R + 215, -1160, R + 285, -820, 15, 26)}" class="h"/>
      <path d="M{R - 291} -1040h-42v90h42M{R + 291} -1040h42v90h-42" fill="{ACERO}" class="t"/>
      <g id="ojos">
        <circle cx="{R - 125}" cy="-1000" r="88" fill="{PAPEL}" class="t"/><circle cx="{R + 125}" cy="-1000" r="88" fill="{PAPEL}" class="t"/>
        <g id="pupilas"><circle cx="{R - 125}" cy="-1000" r="36" fill="{TINTA}"/><circle cx="{R + 125}" cy="-1000" r="36" fill="{TINTA}"/><circle cx="{R - 113}" cy="-1013" r="11" fill="{PAPEL}"/><circle cx="{R + 137}" cy="-1013" r="11" fill="{PAPEL}"/></g>
      </g>
      <path id="cejaI" d="M{R - 220} -1118L{R - 45} -1106" class="t" style="stroke-width:24"/><path id="cejaD" d="M{R + 45} -1106L{R + 220} -1118" class="t" style="stroke-width:24"/>
      <path id="bocaF" d="M{R - 70} -858H{R + 70}" class="t"/><path id="bocaD" d="M{R - 70} -850q35 -26 70 -4t70 -8" class="t" fill="none" opacity="0"/>
      <path id="sudor" d="M{R + 250} -1140q-34 52 0 68q34 -16 0 -68z" class="f" style="fill:#e8f6fa;stroke-width:6" opacity="0"/>
      <path d="M{R - 235} -740h470q22 0 22 22v210q0 22 -22 22h-470q-22 0 -22 -22v-210q0 -22 22 -22z" fill="{ACERO}" class="t"/>
      <path d="{sombreado(R + 190, -725, R + 252, -500, 15, 22)}" class="h"/>
      <path d="{arco(R, -590, 150, 0, 1)}Z" fill="{PAPEL}" class="t" transform="translate(0 66)"/>
      <g transform="translate(0 66)"><path d="{arco(R, -590, 112, .5, 1)}" fill="none" stroke="{ACERO}" stroke-width="22"/><path d="{arco(R, -590, 112, 0, .5)}" fill="none" stroke="{CORAL}" stroke-width="22" opacity=".8"/>
        <g class="f" style="stroke-width:3">{marcas}</g><path d="M{R} -748V-690" stroke="{TINTA}" stroke-width="7"/>
        <g id="aguja"><path d="M{R} -590H{R - 118}" class="t" style="stroke-width:7"/></g><circle cx="{R}" cy="-590" r="13" fill="{TINTA}"/></g>
    </g>

  <g id="lapicero"><path d="M0 0l20 -54l92 -150l40 24l-92 150z" fill="{MOSTAZA}" class="t"/><path d="M0 0l20 -54l40 24z" fill="{TINTA}"/></g>
</g></g></g>
<g id="numeros" font-family="Archivo Narrow" font-weight="700" fill="{PAPEL}"><text id="n24" x="196" y="590" font-size="158" text-anchor="middle">24 %</text></g>
<rect width="1920" height="1080" filter="url(#grano)" opacity=".5"/>
</svg></div>
<div id="nota" class="clip" data-start="0.4" data-duration="{T['robot'] - .5:.2f}" data-track-index="1"><p class="nota">Carta inventada para la demostración</p></div>
SUBS
<div id="tit" class="clip" data-start="{T['titulo']}" data-duration="{TOTAL - T['titulo']:.2f}" data-track-index="3"><div class="titulo"><div id="tira"><h1>¿Quién decide de qué tipo es cada una?</h1><p>1.353 solicitudes · Alcaldía de Flandes, Tolima</p></div></div></div>
<audio id="sonido" data-start="0" data-duration="{TOTAL}" data-track-index="5" src="assets/sonido.wav"></audio>
VOCES
</div>
<script>
const T = TIEMPOS, R = {R}, P = {P}, tl = gsap.timeline({{ paused: true }});
// Cámara: encuadra el punto (x, y) con aumento z. El zoom avanza en escala geométrica para que se sienta parejo.
const vista = ([x, y, z]) => `translate(${{960 - x * z}} ${{540 - y * z}}) scale(${{z * 100}})`;
let cam = [-250, -170, 2.5];
const geo = (a, b, e) => p => Math.abs(a - b) < 1e-9 ? e(p) : (a * Math.pow(b / a, e(p)) - a) / (b - a);
function mueve(v, at, dur, e = "power2.inOut") {{ tl.fromTo("#cam", {{ attr: {{ transform: vista(cam) }} }}, {{ attr: {{ transform: vista(v) }}, duration: dur, ease: geo(cam[2], v[2], gsap.parseEase(e)), immediateRender: false }}, at); cam = v; }}
function corta(v, at) {{ tl.set("#cam", {{ attr: {{ transform: vista(v) }} }}, at); cam = v; }}
gsap.set("#cam", {{ attr: {{ transform: vista(cam) }} }});
for (let i = 1; i < {int(TOTAL * 8)}; i++) tl.set("#ruido", {{ attr: {{ seed: 1 + i % 4 }} }}, i / 8);      // línea viva, 8 veces por segundo
gsap.set("#n24", {{ opacity: 0 }}); gsap.set("#aguja", {{ svgOrigin: `${{R}} -590`, rotation: 0 }});

// 1. La carta se escribe
const anchos = [750, 707, 764, 686], dur = [2.3, 1.45, 1.45, 1.3]; let t = T.escribe;
gsap.set("#lapicero", {{ x: {X0}, y: {Y0} }});
anchos.forEach((w, i) => {{ const y = {Y0} + i * {DY};
  tl.to("#rv" + i, {{ attr: {{ width: w + 26 }}, duration: dur[i], ease: "none" }}, t);
  tl.fromTo("#lapicero", {{ x: {X0} }}, {{ x: {X0} + w, duration: dur[i], ease: "none", immediateRender: false }}, t);
  const n = Math.round(dur[i] * 9); for (let k = 0; k < n; k++) tl.to("#lapicero", {{ y: y - (k % 2 ? 2 : 30 + 9 * (k % 3)), duration: dur[i] / n, ease: "sine.inOut" }}, t + k * dur[i] / n);
  t += dur[i] + .16; if (i < 3) tl.to("#lapicero", {{ x: {X0}, y: y + {DY}, duration: .16 }}, t - .16); }});
tl.to("#lapicero", {{ x: 900, y: 700, duration: .6, ease: "power2.in" }}, t).set("#lapicero", {{ opacity: 0 }}, t + .6);
mueve([-170, -150, 2.3], .1, T.abre - .1, "none"); mueve([0, -20, 1.32], T.abre, 3.4); mueve([0, -20, 1.26], T.abre + 3.4, T.robot - T.abre - 3.4, "none");

// 2. El modelo la lee
mueve([R, -960, 1.72], T.robot, .75, "power3.inOut"); mueve([R, -980, 1.95], T.robot + .75, T.baja - T.robot - .75, "none");
[[-30, 34], [34, 34], [-30, 44], [34, 44], [0, 30]].forEach(([x, y], k) => tl.to("#pupilas", {{ x, y, duration: k % 2 ? .5 : .22, ease: "power2.inOut" }}, T.robot + .7 + k * .42));
tl.to("#cejaI", {{ rotation: 9, svgOrigin: `${{R - 130}} -1112`, duration: .25 }}, T.baja - .55).to("#cejaD", {{ rotation: -9, svgOrigin: `${{R + 130}} -1112`, duration: .25 }}, T.baja - .55);

// 3. El sello
corta([60, 10, .98], T.baja);
tl.to("#brazo", {{ y: -50, duration: .6, ease: "power2.out" }}, T.baja + .15).to("#brazo", {{ y: 595, duration: .16, ease: "power4.in" }}, T.golpe - .16);
tl.set("#marca", {{ opacity: 1 }}, T.golpe + .42).set("#gotas", {{ opacity: 1 }}, T.golpe).fromTo("#gotas", {{ scale: .55, transformOrigin: "50% 50%" }}, {{ scale: 1, duration: .14, ease: "power3.out", immediateRender: false }}, T.golpe);
[[0, 26], [-12, -16], [9, 10], [-5, -5], [0, 0]].forEach(([x, y], k) => tl.set("#escena", {{ x, y }}, T.golpe + k * .055));
tl.to("#brazo", {{ y: 0, duration: .5, ease: "power2.inOut" }}, T.golpe + .42);
mueve([150, 120, 1.3], T.golpe + .6, T.dial - T.golpe - .6, "power1.inOut");

// 4. Cuánta seguridad tenía: 24 %, por debajo de la mitad
mueve([R, -570, 2.1], T.dial, .7, "power3.inOut"); mueve([R, -570, 2.22], T.dial + .7, T.duda - T.dial - .7, "none");
tl.to("#aguja", {{ rotation: 180 * .24, duration: 1.3, ease: "elastic.out(1, .45)" }}, T.aguja);
tl.fromTo("#n24", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: .25, ease: "power3.out" }}, T.aguja + .2).set("#n24", {{ opacity: 0 }}, T.duda);

// 5. Duda
corta([R, -985, 1.9], T.duda); mueve([R, -985, 2.05], T.duda, T.pasa - T.duda, "none");
tl.set("#bocaF", {{ opacity: 0 }}, T.duda).set("#bocaD", {{ opacity: 1 }}, T.duda).set("#pupilas", {{ x: 0, y: 34 }}, T.duda);
tl.to("#cejaI", {{ rotation: -14, y: -12, duration: .3 }}, T.duda + .1).to("#cejaD", {{ rotation: 14, y: -12, duration: .3 }}, T.duda + .1);
tl.to("#sudor", {{ opacity: 1, duration: .12 }}, T.duda + .45).to("#sudor", {{ y: 130, duration: 1.1, ease: "power1.in" }}, T.duda + .5).to("#pupilas", {{ x: 44, y: 8, duration: .22, ease: "power3.out" }}, T.duda + .85);

// 6. La carta pasa a una persona
gsap.set("#manos", {{ opacity: 0 }});
mueve([700, -240, .86], T.pasa, .5, "power2.out"); tl.to("#carta", {{ x: P, duration: 1.15, ease: "power2.inOut" }}, T.pasa + .35); mueve([P, -330, 1.02], T.pasa + .5, 1.1, "power2.inOut");
tl.fromTo("#manos", {{ opacity: 1, y: 520 }}, {{ opacity: 1, y: 0, duration: .4, ease: "back.out(1.4)", immediateRender: false }}, T.pasa + 1.4);
tl.to("#pupP", {{ x: -10, y: 8, duration: .2 }}, T.pasa + .6).to("#pupP", {{ x: 10, y: 10, duration: .7, ease: "sine.inOut" }}, T.pasa + 2).to("#pupP", {{ x: -8, y: 11, duration: .5, ease: "sine.inOut" }}, T.pasa + 2.75);
tl.to("#ojosP", {{ scaleY: .08, svgOrigin: `${{P}} -670`, duration: .07, yoyo: true, repeat: 1 }}, T.pasa + 1.85).to("#cejasP", {{ y: -16, duration: .2, ease: "power2.out" }}, T.pasa + 2.9).to("#cabeza", {{ rotation: -3, svgOrigin: `${{P}} -480`, duration: .5, ease: "power2.inOut" }}, T.pasa + 2.6);
mueve([P, -420, 1.12], T.pasa + 1.6, 2.1, "none"); mueve([P, 0, 2], T.pasa + 3.7, T.muro - T.pasa - 3.7, "power3.in");

// 7. De una carta a las 1.353
tl.to("#pluma feDisplacementMap", {{ attr: {{ scale: 2 }}, duration: 1.4 }}, T.muro + .8).to("#miniT", {{ opacity: .22, duration: 1.4 }}, T.muro + 1);
tl.set("#muro", {{ opacity: 1 }}, T.muro).set(["#mundo", "#modelo", "#lapicero", "#manos", "#sombra"], {{ opacity: 0 }}, T.muro);
mueve([P, 0, 1920 / ({COLS} * {CX})], T.muro, 3.1, "power3.inOut");
tl.to("#hoja", {{ fill: "{CORAL}", duration: .8 }}, T.muro + 1.3).to("#cuerpo", {{ opacity: .45, duration: .8 }}, T.muro + 1.3).to("#hoja", {{ strokeWidth: 0, duration: .5 }}, T.muro + 1);
tl.fromTo("#tira", {{ scaleX: 0, opacity: 1, transformOrigin: "0% 50%" }}, {{ scaleX: 1, duration: .5, ease: "power3.out" }}, T.titulo);
document.querySelectorAll(".sub span").forEach(s => {{ const at = +s.closest(".clip").dataset.start; tl.fromTo(s, {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: .22, ease: "power3.out" }}, at); }});
tl.to({{}}, {{ duration: .05 }}, {TOTAL} - .05);
window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = tl; tl.seek(0);
</script>
</body></html>
'''
SUBS = []
for k, frases in GUION.items():
    for n, f in enumerate(frases):
        if f.startswith('¿Quién'): continue                # esa frase ya es el título
        SUBS.append((V[k] + D[k] * frac(k, n), V[k] + D[k] * frac(k, n + 1) + (.15 if n + 1 == len(frases) else 0), f))
subs = ''.join(f'<div id="sub{i}" class="clip" data-start="{a}" data-duration="{b - a:.2f}" data-track-index="2"><p class="sub{' lado' if s == GUION['e'][1] else ''}"><span>{s}</span></p></div>\n' for i, (a, b, s) in enumerate(SUBS))
Path('index.html').write_text(html.replace('SUBS\n', subs).replace('VOCES\n', ''.join(f'<audio id="voz-{k}" data-start="{V[k]:.3f}" data-duration="{D[k]:.3f}" data-track-index="4" src="{VOZ}/1{k}.wav"></audio>\n' for k in GUION)).replace('TIEMPOS', '{' + ', '.join(f'{k}: {v}' for k, v in T.items()) + '}'))

# Sonido sintético: plumilla, sello, aguja y papel.
SR = 44100; s = np.zeros(int(TOTAL * SR)); g = np.random.default_rng(42)
def pon(at, x): i = int(at * SR); x = x[:len(s) - i]; s[i:i + len(x)] += x
def ruido(d, lo, hi):
    n = int(d * SR); f = np.fft.rfft(g.standard_normal(n)); w = np.fft.rfftfreq(n, 1 / SR); f[(w < lo) | (w > hi)] = 0
    x = np.fft.irfft(f, n); return x / (np.abs(x).max() + 1e-9)
t = T['escribe']
for d in (2.3, 1.45, 1.45, 1.3):
    k = np.arange(int(d * SR)) / SR; pon(t, ruido(d, 2200, 7500)[:len(k)] * .075 * (.25 + .75 * np.abs(np.sin(2 * np.pi * 4.5 * k)) ** 1.5) * np.minimum(1, np.minimum(k, d - k) / .04)); t += d + .16
k = np.arange(int(.5 * SR)) / SR; pon(T['golpe'] - .01, .75 * np.sin(2 * np.pi * (62 * k + 14 * (1 - np.exp(-k * 26)))) * np.exp(-k * 11) + .35 * ruido(.5, 150, 2600)[:len(k)] * np.exp(-k * 42))
for j in range(7): k = np.arange(int(.03 * SR)) / SR; pon(T['aguja'] + j * .11 * (1 + j * .06), .13 * np.sin(2 * np.pi * 2300 * k) * np.exp(-k * 170))
def soplo(at, d, v, lo=350, hi=2600): k = np.linspace(0, 1, int(d * SR)); pon(at, v * ruido(d, lo, hi)[:len(k)] * np.sin(np.pi * k) ** 2)
soplo(T['robot'], .7, .12); soplo(T['dial'], .6, .1); soplo(T['pasa'] + .35, 1.1, .16, 900, 5000); soplo(T['muro'], 3.0, .2, 120, 1500); soplo(T['titulo'], .45, .14, 900, 5000)
with wave.open('assets/sonido.wav', 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(s * .6, -.95, .95) * 32767).astype('<i2').tobytes())
print('index.html y sonido listos,', TOTAL, 's')
