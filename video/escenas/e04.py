"""Escena 4 · Tres maneras de leer una carta."""
from tinta import *
from PIL import ImageFont
e = Escena(4, extra={'4a': .35, '4b': .35})
T = e.t; K = ImageFont.truetype(str(A/'assets/kalam.ttf'), 62); ancho = lambda w: K.getlength(w)
m = f'<path d="M-9000 -4000H14000V4000H-9000z" fill="{PAPEL}"/>'
# A. TF-IDF: la carta se corta en palabras
m += f'<path d="{rasgado(-1500, -420, 1500, 420)}" fill="{TINTA}"/>' + sombra(-1400, -400, 1700, 400, 44, 250, '#34466e', 3, 1)
m += G('cartaA', 0, 0, f'<path d="M-478 -296h1004v642h-1004z" fill="#0c1426" opacity=".6"/>' + caja(-500, -320, 1000, 640) + '<path d="M-420 -152H440M-420 -56H440M-420 40H440M-420 136H440" stroke="#c9bfa9" stroke-width="2.5"/>')
pal, fila = [], [[]]
for k, l in enumerate(LINEAS):
    x = -420
    for w in l.split(): pal.append([w, x + ancho(w) / 2, -195 + 96 * k]); x += ancho(w) + ancho(' ')
tot = 0
for i, (w, _, _) in enumerate(pal):                        # destino: tiras sueltas en renglones de hasta 1.500
    a = ancho(w) + 92
    if tot + a > 1400: fila.append([]); tot = 0
    fila[-1].append((i, a)); tot += a
dest = {}
for j, f in enumerate(fila):
    x = -sum(a for _, a in f) / 2
    for i, a in f: dest[i] = (x + a / 2, -210 + 135 * j + rnd.uniform(-14, 14), rnd.uniform(-5, 5)); x += a
inv = [i for i, p in enumerate(pal) if p[0] == 'invadiendo'][0]
for i, (w, x, y) in sorted(enumerate(pal), key=lambda q: q[0] == inv):   # la palabra clave va encima
    a = ancho(w); m += G(f'w{i}', x, y, f'<rect id="tira{i}" x="{-a / 2 - 24:.0f}" y="-48" width="{a + 48:.0f}" height="92" fill="{HOJA}" class="t" style="stroke-width:6" opacity="0"/>' + texto(0, 20, w, 62, mano=True))
TIPOS = [('Petición', MOSTAZA), ('Sol. de información', ACERO), ('Queja', CORAL), ('Reclamo', VERDE), ('Denuncia', '#8c3b4a')]
for k, (n, c) in enumerate(TIPOS): m += G(f'caja{k}', 340 * (k - 2), 485, f'<path d="M-150 -60h300l-26 150h-248z" fill="{c}" class="t"/>' + texto(0, 32, n, 50 if k != 1 else 34, TINTA if k < 2 else HOJA))
placa = lambda i, x, y, t, c=CORAL, w=420: G(i, x, y, f'<g transform="rotate(-3)">' + caja(-w / 2, -70, w, 140, c) + texto(0, 36, t, 104, HOJA, extra='letter-spacing="3"') + '</g>')
m += placa('pTF', 0, -488, 'TF-IDF')
m += G('tijera', -760, 0, f'<path d="M0 0L250 -70M0 0L250 70" class="t" style="stroke-width:22;stroke:{ACERO}"/><circle cx="-70" cy="-46" r="52" fill="none" class="t" style="stroke-width:20;stroke:{CORAL}"/><circle cx="-70" cy="46" r="52" fill="none" class="t" style="stroke-width:20;stroke:{CORAL}"/><circle r="12" fill="{TINTA}"/>')
# B. BETO: lee con contexto
X = 5000
m += f'<path d="{rasgado(X - 520, -1700, X + 520, 60)}" fill="{TINTA}"/><path d="M{X - 1500} 60H{X + 1500}" class="t"/>' + '<g clip-path="url(#hojaB)">' + sombra(X - 480, -1560, X + 780, 20, 44, 260, '#34466e', 3, 1) + '</g>'
m += f'<g transform="translate({X} 0)">{personaje("modelo")}<path d="M-505 -270h1010v322h-1010z" fill="{TINTA}"/></g>' + G('placaB', X, -1235, f'<g transform="rotate(-2)">' + caja(-170, -55, 340, 110, CORAL) + texto(0, 32, 'BETO', 92, HOJA, extra='letter-spacing="6"') + '</g>')
cols = [MOSTAZA, VERDE, CORAL, ACERO, '#8c3b4a', HOJA]; n = 0
for lado, x0 in ((-1, X - 800), (1, X + 800)):
    for j in range(13):
        w = rnd.randint(330, 450); m += G(f'lib{n}', x0 + rnd.randint(-22, 22), 12 - 80 * j, caja(-w / 2, -34, w, 74, cols[(j * 5 + lado) % 6], 7) + f'<path d="M{-w / 2 + 40} -34v74M{w / 2 - 40} -34v74" class="f"/><path d="M{-w * .22} 3h{w * .44}" class="f" opacity=".6"/>'); n += 1
# C. Cada palabra con las que la rodean
C = 9000; fr = ['un', 'vecino', 'está', 'construyendo', 'sin', 'licencia']; F = ImageFont.truetype(str(A/'assets/kalam.ttf'), 120); x = -sum(F.getlength(w) + 58 for w in fr) / 2 + 29; cx = []
m += f'<path d="{rasgado(C - 1500, -130, C + 1500, 170)}" fill="{HOJA}"/>'
for w in fr: a = F.getlength(w); cx.append(x + a / 2); m += G(f'c{len(cx) - 1}', C + x + a / 2, 60, texto(0, 0, w, 120, mano=True)); x += a + 58
def arcos(i, pre, color): return ''.join(trazo(f'{pre}{j}', f'M{C + cx[i] + (14 if v > cx[i] else -14):.0f} -60C{C + cx[i]:.0f} {-110 - abs(v - cx[i]) * .55:.0f} {C + v:.0f} {-110 - abs(v - cx[i]) * .55:.0f} {C + v:.0f} -60', color, 8 if abs(j - i) > 2 else 13) for j, v in enumerate(cx) if j != i)
m += arcos(3, 'aa', CORAL) + f'<g id="segundo">{arcos(5, "ab", VERDE)}</g>'
# D. 124 perillas: una de 124 es 0,81 %
D = 12500; per = ''
m += f'<path d="{rasgado(D - 1400, -330, D + 1400, 260)}" fill="{TINTA}"/>'
UNA = 77
for i in range(124):
    a, b = D + (i % 31 - 15) * 58, -150 + (i // 31) * 92
    m += f'<g transform="translate({a} {b})"><circle class="per{" una" if i == UNA else ""}" r="24" fill="{ACERO}" stroke="{PAPEL}" stroke-width="4"/><g class="ag" id="ag{i}"><path d="M0 -4V-19" stroke="{TINTA}" stroke-width="7" stroke-linecap="round"/></g></g>'
m += G('t1', D, -440, texto(0, 0, '109,9 millones de parámetros', 120) + texto(0, 70, 'BETO: se ajustan todos', 56, '#b23a17')) + G('t2', D, -440, texto(0, 0, '0,81 % de los parámetros', 120) + texto(0, 70, 'LoRA: BETO queda congelado y solo se entrena esta parte', 56, '#b23a17'))
ux, uy = D + (UNA % 31 - 15) * 58, -150 + (UNA // 31) * 92
m += G('copos', D, 0, ''.join(f'<g transform="translate({px} {py}) scale({sc})"><path d="M0 -40V40M-35 -20L35 20M-35 20L35 -20M-12 -32L0 -22L12 -32M-12 32L0 22L12 32" fill="none" stroke="#d9ecf2" stroke-width="9" stroke-linecap="round"/></g>' for px, py, sc in ((-965, -240, 1.3), (968, 170, 1.4), (-970, 150, .9), (965, -230, 1))))
m += trazo('aro', f'M{ux - 46} {uy}a46 46 0 1 1 92 0a46 46 0 1 1 -92 0', CORAL, 12)
corte = T('4a', 'corta'); fin4a = e.fin('4a')
mov = ''.join(f'tl.to("#w{i}", {{ x: {dx - pal[i][1]:.0f}, y: {dy - pal[i][2]:.0f}, rotation: {r:.1f}, duration: .7, ease: "back.out(1.3)" }}, {corte} + .55 + {i} * .03);' for i, (dx, dy, r) in dest.items())
e.anima(f'''
mueve([0, -20, 1.2], 0, {T('4a', 'El')}, "none"); mueve([0, -130, .98], {T('4a', 'El')}, {T('4a', 'TF')} + .3); brota("#pTF", {T('4a', 'TF')});
gsap.set("#caja0, #caja1, #caja2, #caja3, #caja4", {{ opacity: 0 }}); gsap.set("#tijera", {{ opacity: 0 }});
tl.set("#tijera", {{ opacity: 1 }}, {corte} - .25); tl.to("#tijera", {{ x: 1500, duration: 1.1, ease: "power1.inOut" }}, {corte} - .2).to("#tijera", {{ opacity: 0, duration: .1 }}, {corte} + .85);
for (let k = 0; k < 7; k++) tl.to("#tijera path", {{ scaleY: k % 2 ? 1 : .35, transformOrigin: "0% 50%", duration: .15 }}, {corte} - .2 + k * .15);
tl.to("#cartaA", {{ opacity: 0, duration: .3 }}, {corte} + .45); tl.to("[id^=tira]", {{ opacity: 1, duration: .2 }}, {corte} + .35); {mov}
mueve([0, 95, .78], {corte} + .4, {T('4a', 'fragmentos')} + .3); [0, 1, 2, 3, 4].forEach(k => brota("#caja" + k, {T('4a', 'típicos')} + k * .13));
tl.to("{', '.join(f'#w{i}' for i in range(len(pal)) if i != inv)}", {{ opacity: .28, duration: .4 }}, {T('4a', 'palabra')});
tl.to("#tira{inv}", {{ fill: "{CORAL}", duration: .25 }}, {T('4a', 'palabra')} + .1).to("#w{inv}", {{ x: {-pal[inv][1]:.0f}, y: {-40 - pal[inv][2]:.0f}, scale: 2.4, rotation: -3, transformOrigin: "50% 50%", duration: .6, ease: "back.out(1.4)" }}, {T('4a', 'más')} - .1);
tl.to("#caja2", {{ scale: 1.2, transformOrigin: "50% 50%", duration: .3, ease: "back.out(2)" }}, {T('4a', '«queja»')}); mueve([0, 100, .8], {T('4a', 'palabra')}, {T('4a', '«queja»')});
tl.to("#w{inv}", {{ y: {400 - pal[inv][2]:.0f}, scale: 1, duration: .45, ease: "power3.in" }}, {T('4a', '«invadiendo»')} + .45).to("#w{inv}", {{ opacity: 0, duration: .08 }}, {T('4a', '«invadiendo»')} + .88);

corta([{X}, -980, 1.5], {T('4b')} - .12); brota("#placaB", {T('4b', 'BETO')} - .1); mueve([{X}, -630, .76], {T('4b', 'modelo')} - .1, {T('4b', 'leído')}, "power2.inOut"); mueve([{X}, -630, .775], {T('4b', 'leído')}, {T('4b', 'Mira')} - .1, "none");
for (let k = 0; k < 13; k++) {{ cae("#lib" + k, {T('4b', 'había')} + .1 + k * .11, -900, .3); cae("#lib" + (k + 13), {T('4b', 'había')} + .15 + k * .11, -900, .3); }}
tl.to("#pupilas", {{ x: -38, y: 14, duration: .25 }}, {T('4b', 'había')}).to("#pupilas", {{ x: 38, y: 14, duration: .4 }}, {T('4b', 'muchísimo')});
corta([{C}, -250, .76], {T('4b', 'Mira')} - .1); mueve([{C}, -250, .79], {T('4b', 'Mira')} - .1, {T('4b', 'Lo')} - .1, "none");
tl.to("#c3", {{ scale: 1.05, transformOrigin: "50% 50%", duration: .25 }}, {T('4b', 'palabra')} - .1).to("#c3 text", {{ fill: "{CORAL}", duration: .2 }}, {T('4b', 'palabra')} - .1); ["#aa2", "#aa4", "#aa1", "#aa5", "#aa0"].forEach((q, k) => traza(q, {T('4b', 'junto')} + k * .12, .4));
tl.to("#c3", {{ scale: 1, duration: .2 }}, {T('4b', 'rodean')}).to("[id^=aa]", {{ opacity: .15, duration: .2 }}, {T('4b', 'rodean')}).to("#c5 text", {{ fill: "{VERDE}", duration: .2 }}, {T('4b', 'rodean')}); ["#ab4", "#ab3", "#ab2", "#ab1", "#ab0"].forEach((q, k) => traza(q, {T('4b', 'rodean')} + k * .06, .3));
corta([{D}, -150, .88], {T('4b', 'Lo')} - .1); mueve([{D}, -150, .91], {T('4b', 'Lo')} - .1, {T('4c')} - .1, "none"); gsap.set("#t1, #t2, #copos", {{ opacity: 0 }});
tl.to(".per", {{ fill: "{CORAL}", duration: .25, stagger: {{ each: .006 }} }}, {T('4b', 'completo')} - .2); tl.to(".ag", {{ rotation: i => (i * 47) % 260 - 130, svgOrigin: "0 0", duration: 1.6, ease: "power2.inOut", stagger: {{ each: .005 }} }}, {T('4b', 'completo')} - .1); brota("#t1", {T('4b', 'ciento')} - .1);
tl.to("#t1", {{ opacity: 0, duration: .2 }}, {T('4c', 'LoRA')} - .1); tl.to(".per", {{ fill: "{ACERO}", duration: .3, stagger: {{ each: .004 }} }}, {T('4c', 'Deja')}); brota("#copos", {T('4c', 'congelado')} - .1);
mueve([{ux}, {uy - 40}, 3.2], {T('4c', 'entrena')} - .1, {T('4c', 'solo')} + .3, "power3.inOut"); tl.to(".una", {{ fill: "{CORAL}", duration: .2 }}, {T('4c', 'unas')}); tl.to("#ag{UNA}", {{ rotation: "+=300", svgOrigin: "0 0", duration: 1.1, ease: "power2.inOut" }}, {T('4c', 'unas')}); traza("#aro", {T('4c', 'piezas')}, .4);
mueve([{D}, -150, .9], {T('4c', 'menos')} - .15, {T('4c', 'menos')} + .7, "power3.inOut"); brota("#t2", {T('4c', 'uno')} - .1);
''')
e.suena('papel', corte - .2, corte + .2, corte + .6, T('4c', 'Deja')); e.suena('tic', *[corte - .2 + .15 * k for k in range(7)], *[T('4b', 'completo') + .12 * k for k in range(12)], *[T('4c', 'unas') + .12 * k for k in range(8)])
e.suena('toque', *[T('4b', 'había') + .1 + .11 * k for k in range(13)], *[T('4a', 'típicos') + .13 * k for k in range(5)], T('4a', '«invadiendo»') + .9); e.suena('soplo', T('4a', 'más') - .3, T('4c', 'entrena') - .3, T('4c', 'menos') - .2); e.suena('pluma', T('4b', 'junto'), T('4b', 'rodean'))
e.escribe(m, [0, 0, 1.3], defs=f'<clipPath id="hojaB"><rect x="{X - 500}" y="-1690" width="1000" height="1740"/></clipPath>')
