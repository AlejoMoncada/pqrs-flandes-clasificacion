"""Escena 7 · Saber cuándo pedir ayuda. Todo sale de las predicciones guardadas; BETO es el promedio de sus semillas."""
from tinta import *
import pandas as pd
R = A.parent.parent/'resultados'
tf = pd.read_csv(R/'predicciones_base.csv')[['tipo', 'b1', 'b1_confianza']].set_axis(['tipo', 'pred', 'conf'], axis=1)
be = pd.read_csv(R/'predicciones_beto.csv').rename(columns={'confianza': 'conf'})        # BETO: promedio de sus semillas
def curva(d):
    d = d.sort_values('conf', ascending=False, kind='stable'); ok = (d.tipo == d.pred).to_numpy().cumsum(); return ok / np.arange(1, len(d) + 1), d.conf.to_numpy()
(ct, ft) = curva(tf); cb = np.mean([curva(g)[0] for _, g in be.groupby('semilla')], axis=0); N = len(ct); V = round(.2 * N); assert N == 1353
pc = lambda x, d=1: f'{100 * x:.{d}f}'.replace('.', ',') + ' %'
e = Escena(7, extra={'7a': .3, '7b': .7})
T = e.t
m = f'<path d="M-4000 -3000H14000V3000H-4000z" fill="{PAPEL}"/>'
# A. El modelo duda
m += f'<path d="{rasgado(-1400, -1700, 1400, 200)}" fill="{TINTA}"/>' + sombra(-1300, -1600, 1700, 180, 44, 300, '#34466e', 3, 1) + personaje('modelo')
m += ''.join(G(f'duda{k}', x, y, texto(0, 0, '?', s, MOSTAZA)) for k, (x, y, s) in enumerate(((-560, -900, 330), (560, -1010, 260), (640, -640, 380))))
# B. 75 barras: cada una es el promedio de unas 18 solicitudes
X, NB, P = 4000, 75, 23; gr = np.array_split(ft, NB); corte = NB // 5; orden = list(range(NB)); rnd.shuffle(orden)
bx = lambda k: X + (k - (NB - 1) / 2) * P; BY = 330
m += G('titB', 0, 0, texto(X, -430, '¿Qué tan seguro está TF-IDF de cada carta?', 84) + texto(X, -370, 'Cada barra resume unas 18 solicitudes: más alta, más segura', 46, '#b23a17'))
for k, g in enumerate(gr): h = 700 * g.mean(); m += G(f'b{k}', bx(k), BY, f'<rect id="r{k}" x="-9" y="{-h:.1f}" width="18" height="{h:.1f}" fill="{ACERO}" stroke="{TINTA}" stroke-width="4"/>')
m += f'<path d="M{bx(0) - 60} {BY}H{bx(NB - 1) + 60}" class="t"/>' + G('ext', X, 0, texto(bx(0) - X - 10, BY + 62, 'más segura', 54, ancla='start') + texto(bx(NB - 1) - X + 10, BY + 62, 'más dudosa', 54, ancla='end'))
xc = bx(corte) - P / 2; m += trazo('linea', f'M{xc} {BY + 30}V-300', CORAL, 11) + G('v20', xc + 34, -235, texto(0, 0, '20 % más seguro', 66, '#b23a17', 'start'))
# C. Tres de cada cuatro, dos de cada tres
Y = 7500
m += f'<path d="{rasgado(Y - 1400, -360, Y + 1400, 420)}" fill="{TINTA}"/>' + sombra(Y - 1300, -340, Y + 1600, 400, 44, 250, '#34466e', 3, 1) + texto(Y, -425, f'Aciertos en el 20 % más seguro: {V} cartas', 84)
for j, (n, col, tot, bien, v, y) in enumerate((('TF-IDF', CORAL, 4, 3, ct[V - 1], -165), ('BETO', MOSTAZA, 3, 2, cb[V - 1], 215))):
    m += G(f'pl{j}', Y - 690, y, f'<g transform="rotate(-3)">' + caja(-180, -62, 360, 124, col) + texto(0, 34, n, 96, HOJA if j == 0 else TINTA) + '</g>')
    for k in range(tot): m += G(f'k{j}{k}', Y - 360 + 225 * k, y, cartica(190, 136, HOJA, 8)) + (palomita if k < bien else equis)(f'z{j}{k}', Y - 360 + 225 * k, y, 1.25)
    m += G(f'pv{j}', Y + 720, y, texto(0, 44, pc(v), 130, HOJA))
# D. Curva exacta
C, W, H = 11000, 1300, 640; px = lambda q: C - W / 2 + 40 + W * q; py = lambda v: 330 - H * (v - .5) / .4
m += G('ejes', C, 0, f'<path d="M{px(0) - C} {py(.9)}V{py(.5)}H{px(1) - C + 30}" class="t" fill="none"/>' + ''.join(f'<path d="M{px(0) - C} {py(v)}H{px(1) - C}" class="h"/>' * (v > .5) + texto(px(0) - C - 24, py(v) + 16, f'{100 * v:.0f} %', 46, ancla='end') for v in (.5, .6, .7, .8, .9))
       + ''.join(texto(px(q) - C, py(.5) + 56, f'{100 * q:.0f} %', 46) for q in (0, .2, .4, .6, .8, 1)) + texto(px(0) - C - 120, py(.9) - 46, 'Acierto del modelo', 54, '#b23a17', 'start') + texto(px(1) - C, py(.5) + 112, 'Solicitudes que decide solo, de la más segura a la más dudosa', 46, '#b23a17', 'end'))
D0 = round(.05 * N); puntos = lambda c: [(px(i / N), py(c[i - 1])) for i in range(D0, N + 1, 9)] + [(px(1), py(c[-1]))]
pt, pb = puntos(ct), puntos(cb); d = lambda p: 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in p)
m += trazo('cB', d(pb), '#b98416', 10) + trazo('cT', d(pt), CORAL, 14) + G('nT', px(.55), py(ct[round(.55 * N)]) - 44, texto(0, 0, 'TF-IDF', 66, '#b23a17', 'start')) + G('nB', px(.55), py(cb[round(.55 * N)]) + 78, texto(0, 0, 'BETO', 66, '#8a6210', 'start'))
eti = lambda i, q, v, x, y, t: G(i, x, y, f'<path d="{rasgado(-240, -82, 240, 74)}" fill="{TINTA}"/>' + texto(0, -12, f'Decide el {100 * q:.0f} %', 58, HOJA) + texto(0, 48, f'acierta el {100 * v:.0f} %', 58, MOSTAZA))
m += eti('poco', .2, ct[V - 1], px(.2) + 330, py(ct[V - 1]) - 120, 0) + eti('mucho', 1, ct[-1], px(1) - 90, py(ct[-1]) - 235, 0) + G('bola', pt[0][0], pt[0][1], f'<circle r="27" fill="{CORAL}" class="t"/>')
i20 = min(range(len(pt)), key=lambda i: abs(pt[i][0] - px(.2))); tramo = lambda a, b: json.dumps([dict(x=round(x - pt[0][0], 1), y=round(y - pt[0][1], 1), duration=1, ease='none') for x, y in pt[a:b]])
# E. La decisión es de una persona
Q = 14800
m += f'<path d="M{Q - 1500} -1500H{Q + 1500}V900H{Q - 1500}z" fill="{PAPEL}"/><circle cx="{Q - 330}" cy="-600" r="430" fill="{MOSTAZA}"/>' + sombra(Q - 560, -960, Q + 60, -280, 34, 150) + f'<g transform="translate({Q - 360} 0)">{personaje("persona")}</g>' + caja(Q - 1500, -200, 3000, 620, '#b98450') + f'<path d="M{Q - 1500} -140h3000" class="f"/>'
m += G('tablero', Q + 440, -480, caja(-380, -190, 760, 400) + texto(0, -105, '¿Cuánto automatizar?', 72) + f'<path d="M-280 20H280" class="t" style="stroke-width:16"/>' + texto(-268, 112, 'poco', 54) + texto(268, 112, 'mucho', 54) + G('perilla', -60, 20, f'<circle r="42" fill="{CORAL}" class="t"/>'))
m += G('alc', Q - 360, -90, f'<g transform="rotate(-2)">' + caja(-260, -66, 520, 132) + texto(0, 28, 'La alcaldía decide', 70) + '</g>') + G('mod', Q + 440, -90, f'<g transform="rotate(2)">' + caja(-230, -66, 460, 132) + texto(0, 28, 'El modelo', 70) + trazo('tachaM', 'M-205 14L205 -16', CORAL, 17) + '</g>')
m = m.replace('H14000V3000', 'H17000V3000')
ord_ = T('7a', 'Ordenamos'); ve = T('7b'); nm = T('7b', 'TF-IDF'); no = T('7c'); esa = T('7c', 'Esa')
def fila(j, t0, pal):
    n = 4 - j; return f'brota("#pl{j}", {t0}); ' + ''.join(f'cae("#k{j}{k}", {T("7b", pal, j)} - .25 + {k} * .1, -500, .25); traza("#z{j}{k}", {T("7b", pal, j)} + .12 + {k} * .13, .2);' for k in range(n)) + f'brota("#pv{j}", {T("7b", pal, j)} + .75);'
e.anima(f'''
gsap.set("[id^=duda], #linea, #v20, #ext, [id^=pv], [id^=pl], #poco, #mucho, #bola, #nT, #nB", {{ opacity: 0 }});
mueve([0, -880, .98], 0, {T('7a', '¿el')}, "none"); mueve([0, -860, 1.12], {T('7a', '¿el')}, {ord_} - .15, "power1.inOut");
gsap.set("#aguja", {{ svgOrigin: "230 -590", rotation: 60 }}); [100, 45, 115, 60, 90, 50, 80].forEach((r, k) => tl.to("#aguja", {{ rotation: r, duration: .42, ease: "sine.inOut" }}, {T('7a', 'sabe')} - .6 + k * .42));
tl.to("#pupilas", {{ x: -36, y: -10, duration: .3 }}, {T('7a', 'importa')}).to("#pupilas", {{ x: 34, y: -16, duration: .35 }}, {T('7a', 'sabe')}); brota("#duda0", {T('7a', 'cuándo')} - .1); brota("#duda1", {T('7a', 'está')}); brota("#duda2", {T('7a', 'dudando')});
corta([{X}, -25, .95], {ord_} - .12); mueve([{X}, -25, 1.0], {ord_} - .12, {ve} - .1, "none");
const ord = {json.dumps(orden)}; ord.forEach((s, k) => {{ tl.set("#b" + k, {{ x: (s - k) * {P} }}, 0); tl.to("#b" + k, {{ x: 0, duration: .9, ease: "power2.inOut" }}, {T('7a', 'cartas')} + k * .012); }});
aparece("#ext", {T('7a', 'segura')} - .1); traza("#linea", {T('7b', 'veinte')}, .35); brota("#v20", {T('7b', 'más')} - .1);
for (let k = 0; k < {NB}; k++) tl.to("#r" + k, k < {corte} ? {{ fill: "{VERDE}", duration: .2 }} : {{ opacity: .3, duration: .3 }}, {T('7b', 'veinte')} + .2 + k * .004);
tl.to("#titB", {{ opacity: 0, duration: .2 }}, {T('7b', 'veinte')}); mueve([{X - 420}, 10, 1.3], {T('7b', 'veinte')}, {nm} - .15, "power2.inOut");
corta([{Y}, -20, .92], {nm} - .12); mueve([{Y}, -20, .97], {nm} - .12, {no} - .12, "none"); {fila(0, nm, 'acierta').replace('acierta', 'acierta')} {fila(1, T('7b', 'BETO'), 'acierta')}
corta([{C}, 62, .93], {no} - .12); mueve([{C}, 62, .95], {no} - .12, {esa} - .12, "none");
traza("#cT", {no} + .1, 1.1); traza("#cB", {no} + .25, 1.1); aparece("#nT", {no} + .9); aparece("#nB", {no} + 1); aparece("#bola", {T('7c', 'Se')} - .1, .15);
tl.to("#bola", {{ keyframes: {tramo(1, i20 + 1)}, duration: .7, ease: "power1.inOut" }}, {T('7c', 'puede')}); brota("#poco", {T('7c', 'acertar')} - .3);
tl.to("#bola", {{ keyframes: {tramo(i20 + 1, len(pt))}, duration: 1.3, ease: "power1.inOut" }}, {T('7c', 'o')}); brota("#mucho", {T('7c', 'equivocarse')});
corta([{Q}, -420, .88], {esa} - .12); mueve([{Q}, -420, .91], {esa} - .12, FIN, "none"); gsap.set("#alc, #mod", {{ opacity: 0 }});
tl.to("#pupP", {{ x: 13, y: 4, duration: .25 }}, {esa}); tl.to("#perilla", {{ x: 150, duration: .5, ease: "power2.inOut" }}, {T('7c', 'decisión')}).to("#perilla", {{ x: -130, duration: .6, ease: "power2.inOut" }}, {T('7c', 'corresponde')});
brota("#alc", {T('7c', 'alcaldía')} - .1); brota("#mod", {T('7c', 'no', 1)} - .05); traza("#tachaM", {T('7c', 'modelo')} + .1, .25);
''')
e.suena('tic', *[T('7a', 'sabe') - .6 + .42 * k for k in range(7)], *[T('7c', 'puede') + .1 * k for k in range(6)], *[T('7c', 'o') + .1 * k for k in range(12)]); e.suena('papel', ord_ - .1, T('7a', 'cartas') + .2, nm - .2, esa - .2)
e.suena('pluma', T('7b', 'veinte'), no + .1, no + .6, T('7c', 'modelo')); e.suena('toque', *[T('7b', 'acierta') - .2 + .1 * k for k in range(4)], *[T('7b', 'acierta', 1) - .2 + .1 * k for k in range(3)], T('7c', 'alcaldía'))
print('20 %:', V, pc(ct[V - 1]), pc(cb[V - 1]), '| todo:', pc(ct[-1]), pc(cb[-1]))
e.escribe(m, [0, -880, .95])
