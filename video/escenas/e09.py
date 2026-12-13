"""Escena 9 · La misma carta, dos sellos (9a y 9b) y los límites del trabajo (9c)."""
from tinta import *
R = A.parent.parent/'resultados'
def nota(n):
    d = json.loads((R/n).read_text()); s = d['por_semilla']; return sum(v['macro_f1'] for v in s.values()) / len(s)
import pandas as pd
def f1(d, p):
    c = [k for k in d.tipo.value_counts().index if k in ('Petición', 'Solicitud de información', 'Reclamo', 'Queja', 'Denuncia')]
    return sum(2 * ((d.tipo == k) & (d[p] == k)).sum() / ((d.tipo == k).sum() + (d[p] == k).sum()) for k in c) / 5
NOTAS = [('LoRA', nota('metricas_lora.json'), VERDE, HOJA), ('TF-IDF', f1(pd.read_csv(R/'predicciones_base.csv'), 'b1'), CORAL, HOJA), ('BETO', nota('metricas_beto.json'), MOSTAZA, TINTA)]
# Los 18 textos repetidos: sellos distintos que recibió cada uno de los seis (contado en los 1.412 registros del formulario)
x = pd.read_excel(next((A.parent.parent/'datos').glob('*.xlsx'))); x = x[x['Origen'] == 'PQRDS']; g = x.groupby('Descripción de la solicitud')['Tipo de solicitud']
rep = [list(dict.fromkeys(v)) for _, v in g if len(v) > 1]; DIST = sorted((v for v in rep if len(v) > 1), key=len); assert (len(rep), len(DIST)) == (18, 6)
COLT = {'Petición': MOSTAZA, 'Solicitud de información': ACERO, 'Queja': CORAL, 'Reclamo': VERDE, 'Denuncia': '#8c3b4a', 'Sugerencia': '#7a5c8e'}
e = Escena(9, extra={'9a': .3, '9b': .4})
T = e.t
m = f'<path d="M-4000 -3000H20000V3000H-4000z" fill="{PAPEL}"/>'
# A. Los tres quedan cerca
nx = lambda v: -800 + 1600 * v
m += f'<path d="{rasgado(-1400, 60, 1400, 420)}" fill="{TINTA}"/>' + texto(0, -420, 'La nota de cada modelo (macro-F1)', 84) + f'<path d="M-800 170H800" stroke="{PAPEL}" stroke-width="14" stroke-linecap="round"/>' + ''.join(f'<path d="M{nx(k / 10)} 148v44" stroke="{PAPEL}" stroke-width="7"/>' for k in range(11)) + texto(-800, 265, '0', 72, PAPEL) + texto(800, 265, '1', 72, PAPEL)
m += G('meta', nx(.7), 170, f'<path d="M0 0V-108" stroke="{PAPEL}" stroke-width="11"/><path d="M0 -108V-330" stroke="{TINTA}" stroke-width="11"/><path d="M0 -330h210l-40 48l40 48h-210z" fill="{HOJA}" class="t"/>' + texto(88, -264, 'meta', 56) + texto(0, 95, '0,7', 60, PAPEL))
for k in (0, 2, 1):                                        # TF-IDF al final: su punto casi coincide con el de BETO
    n, v, c, ct = NOTAS[k]; dx, y = (-330, 0, 232)[k], (-165, -305, -160)[k]; xx = nx(v); q = dx * 108 / (118 - y); r = 13 if k == 1 else 22
    m += G(f'md{k}', xx, 0, f'<path d="M{q:.0f} 60L{dx} {y + 50}" stroke="{TINTA}" stroke-width="9"/><path d="M0 168L{q:.0f} 62" stroke="{PAPEL}" stroke-width="9"/><circle cy="170" r="{r}" fill="{c}" stroke="{PAPEL}" stroke-width="6"/><g transform="translate({dx} {y}) rotate({(-3, 2, 3)[k]})">' + caja(-150, -56, 300, 112, c) + texto(0, 30, n, 80, ct) + '</g>')
# B. Los 18 repetidos
X = 4000; seis = [1, 4, 8, 9, 12, 17]; m += G('tit18', X, -445, texto(0, 0, '18 textos repetidos, palabra por palabra', 84)) + G('tit6', X, -445, texto(0, 0, '6 recibieron tipos distintos', 84, '#b23a17'))
for i in range(18):
    a, b = X + (i % 6 - 2.5) * 300, -260 + (i // 6) * 235; col = [COLT[t] for t in DIST[seis.index(i)][:2]] if i in seis else None
    m += G(f'p{i}', a, b, f'<g transform="translate(-34 -16) rotate(-4)">{cartica(170, 118, HOJA, 6)}</g><g transform="translate(34 18) rotate(3)">{cartica(170, 118, HOJA, 6)}</g>')
    if col: m += G(f's{i}', a, b, ''.join(f'<circle cx="{qx}" cy="{qy}" r="34" fill="{c}" class="t" style="stroke-width:7"/>' for (qx, qy), c in zip(((-88, -52), (94, 52)), col)))
# C. La misma carta, dos sellos
Y = 8000
m += f'<path d="{rasgado(Y - 1500, -520, Y + 1500, 350)}" fill="{TINTA}"/>' + sombra(Y - 1400, -500, Y + 1700, 330, 44, 300, '#34466e', 3, 1)
ren = lambda: '<path d="M-420 -262h210M-420 -165H420M-420 -80H360M-420 5H420M-420 90H300M-420 175H380" stroke="#14213d" stroke-width="13" opacity=".5" stroke-linecap="round"/>'
for k, (t, c, an) in enumerate((('QUEJA', CORAL, 530), ('RECLAMO', VERDE, 730))): m += G(f'gem{k}', Y - 430 + 860 * k, -90, f'<g transform="scale(.78)">' + caja(-500, -320, 1000, 640) + ren() + G(f'se{k}', 100, 165, f'<g transform="rotate({-8 + 14 * k})"><rect x="{-an / 2}" y="-84" width="{an}" height="168" fill="{HOJA}" opacity=".85"/>{sello(t, an, 138, c)}</g>') + '</g>')
m += G('igual', Y, -90, f'<circle r="74" fill="{MOSTAZA}" class="t"/><path d="M-34 -15h68M-34 17h68" class="t" style="stroke-width:17"/>')
# D. El examen se contradice
Z = 12000
m += f'<path d="{rasgado(Z - 1050, -520, Z + 210, 330)}" fill="{HOJA}" class="t" style="stroke-width:6"/>' + texto(Z - 420, -385, 'Examen', 110) + f'<path d="M{Z - 900} -340H{Z + 60}" class="f"/>' + texto(Z - 560, -250, 'Responde', 56, '#b23a17') + texto(Z - 200, -250, 'Clave', 56, '#b23a17')
for j, (cl, c) in enumerate((('queja', CORAL), ('reclamo', VERDE))):
    y = -130 + 220 * j; m += f'<g transform="translate({Z - 850} {y})">{cartica(170, 118, HOJA, 7)}</g>' + texto(Z - 560, y + 24, 'queja', 84, mano=True) + G(f'cl{j}', Z - 200, y, caja(-135, -52, 270, 104, c, 7) + texto(0, 24, cl, 70, HOJA)) + (palomita if j == 0 else equis)(f'r{j}', Z + 60, y, 1.5)
m += f'<g transform="translate({Z + 640} 620)">{personaje("modelo")}</g>'
m += G('cinco', Z - 430, 234, f'<circle r="84" fill="{HOJA}" class="t"/>' + texto(0, 28, '5,0', 84, '#b23a17') + trazo('t5', 'M-94 54L94 -54', TINTA, 14))
# E. Límites y usos que no recomendamos
W = 16000; LIM = [('Etiquetas sin validar', 'Todavía'), ('Falta medir el acuerdo entre personas', 'medir'), ('1 municipio, 1 canal, 21 denuncias', 'municipio')]
NO = [('Sin revisión humana', 'humana'), ('Para decidir plazos legales', 'plazos'), ('En otra alcaldía sin reevaluar', 'alcaldía')]
m += f'<path d="{rasgado(W - 1150, -500, W + 1150, 330)}" fill="{TINTA}"/>' + sombra(W - 1050, -480, W + 1350, 310, 44, 300, '#34466e', 3, 1)
m += G('hl', W - 520, -90, '<g transform="rotate(-1.5)">' + caja(-470, -330, 940, 660) + texto(0, -225, 'Límites', 80) + f'<path d="M-400 -185H400" class="f"/></g>')
m += G('hn', W + 520, -90, '<g transform="rotate(1.5)">' + caja(-470, -330, 940, 660) + texto(0, -225, 'No lo usaríamos', 80, '#b23a17') + f'<path d="M-400 -185H400" class="f"/></g>')
for k, (t, _) in enumerate(LIM): m += G(f'li{k}', 0, 0, f'<circle cx="{W - 930}" cy="{-120 + 150 * k}" r="14" fill="{TINTA}"/>' + texto(W - 890, -103 + 150 * k, t, 50, ancla='start'))
for k, (t, _) in enumerate(NO): m += G(f'no{k}', 0, 0, texto(W + 170, -103 + 150 * k, t, 50, ancla='start')) + equis(f'x{k}', W + 110, -120 + 150 * k, .75)
enc = T('9a', 'Encontramos'); b = T('9b'); si = T('9b', 'Si')
e.anima(f'''
gsap.set("#meta, [id^=md], #tit6, [id^=se], #igual, [id^=cl], #cinco", {{ opacity: 0 }}); gsap.set("[id^=s1], [id^=s4], [id^=s8], [id^=s9]", {{ opacity: 0 }});
mueve([0, -20, .96], 0, {enc} - .1, "none"); [0, 1, 2].forEach(k => brota("#md" + k, {T('9a', 'todos')} + k * .2)); brota("#meta", {T('9a', 'nota')} - .2);
corta([{X}, -20, 1.05], {enc} - .1); mueve([{X}, -20, .96], {enc} - .1, {b} - .1, "power1.out"); gsap.set("#tit18", {{ opacity: 0 }}); brota("#tit18", {T('9a', 'dieciocho')} - .1);
for (let i = 0; i < 18; i++) cae("#p" + i, {T('9a', 'pista')} + .1 + i * .1, -800, .25);
tl.to("#tit18", {{ opacity: 0, duration: .15 }}, {T('9a', 'Seis')} - .1); brota("#tit6", {T('9a', 'Seis')});
for (let i = 0; i < 18; i++) if (!{seis}.includes(i)) tl.to("#p" + i, {{ opacity: .25, duration: .25 }}, {T('9a', 'Seis')}); {seis}.forEach((i, k) => estampa("#s" + i, {T('9a', 'recibieron')} + .1 + k * .16));
corta([{Y}, -85, .98], {b} - .1); mueve([{Y}, -70, 1.04], {b} - .1, {si} - .1, "none"); tl.fromTo("#gem0", {{ x: 430 }}, {{ x: 0, duration: .55, ease: "power3.inOut" }}, {b}).fromTo("#gem1", {{ x: -430 }}, {{ x: 0, duration: .55, ease: "power3.inOut" }}, {b}); brota("#igual", {b} + .5, .25);
estampa("#se0", {T('9b', 'dos')} + .1); tiembla({T('9b', 'dos')} + .1, 10); estampa("#se1", {T('9b', 'sellos')} + .2); tiembla({T('9b', 'sellos')} + .2, 10);
corta([{Z - 25}, -60, .92], {si} - .1); mueve([{Z - 25}, -60, .95], {si} - .1, {T('9c')} - .1, "none");
brota("#cl0", {T('9b', 'respuestas')} - .2); brota("#cl1", {T('9b', 'respuestas')} + .15); traza("#r0", {T('9b', 'contradicen')} - .1, .25); traza("#r1", {T('9b', 'contradicen')} + .3, .25);
tl.to("#pupilas", {{ x: -38, y: 24, duration: .3 }}, {T('9b', 'respuestas')}); tl.to("#cejaI", {{ rotation: -14, svgOrigin: "98 -1112", duration: .3 }}, {T('9b', 'estudiante')}).to("#cejaD", {{ rotation: 14, svgOrigin: "362 -1112", duration: .3 }}, {T('9b', 'estudiante')}); gsap.set("#aguja", {{ svgOrigin: "230 -590", rotation: 70 }});
brota("#cinco", {T('9b', 'saca')}); traza("#t5", {T('9b', 'máxima')}, .3);
gsap.set("[id^=li], [id^=no], #hn", {{ opacity: 0 }}); corta([{W}, -90, .88], {T('9c')} - .1); mueve([{W}, -90, .92], {T('9c')} - .1, FIN, "none");
{''.join(f'aparece("#li{k}", {T("9c", w) - .1:.3f}, .35);' for k, (_, w) in enumerate(LIM))} brota("#hn", {T('9c', 'Por')} - .1, .4);
{''.join(f'aparece("#no{k}", {T("9c", w) - .5:.3f}, .3); traza("#x{k}", {T("9c", w) - .1:.3f}, .3);' for k, (_, w) in enumerate(NO))}
''')
e.suena('toque', *[T('9a', 'todos') + .2 * k for k in range(3)], *[T('9a', 'pista') + .1 + .1 * k for k in range(18)], *[T('9a', 'recibieron') + .1 + .16 * k for k in range(6)]); e.suena('sello', T('9b', 'dos') + .1, T('9b', 'sellos') + .2); e.suena('papel', b - .1, si - .2); e.suena('pluma', T('9b', 'contradicen'), T('9b', 'máxima'), *[T('9c', w) - .1 for _, w in NO]); e.suena('papel', T('9c') - .2); e.suena('toque', *[T('9c', w) - .1 for _, w in LIM])
print([(n, round(v, 3)) for n, v, _, _ in NOTAS], [v[:2] for v in DIST])
e.escribe(m, [0, -20, .92])
