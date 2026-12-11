"""Escena 12 · Dónde se equivocan. Va entre la 8 y la 9. Todo se recalcula de resultados/predicciones_*.csv.

Seis modelos sobre las cartas de los cinco tipos evaluables. BETO y LoRA entran con la semilla 42 (una predicción por carta).
"""
from tinta import *
import pandas as pd
R = A.parent.parent/'resultados'; EVAL = json.loads((R/'metricas_fewshot.json').read_text())['clases_evaluables']
base = pd.read_csv(R/'predicciones_base.csv').sort_values('id').reset_index(drop=True); M = {'TF-IDF': base.b1}
for k, f in (('BETO', 'beto'), ('LoRA', 'lora'), ('Qwen 2.5', 'fewshot'), ('Gemma 4', 'fewshot_gemma'), ('Ministral 3', 'fewshot_ministral8b')):
    d = pd.read_csv(R/f'predicciones_{f}.csv'); d = d[d.semilla == 42].sort_values('id').reset_index(drop=True); assert (d.id == base.id).all() and (d.tipo == base.tipo).all(); M[k] = d.pred
P = pd.DataFrame(M); ev = base.tipo.isin(EVAL); y = base.tipo; PET, SOL, DEN = 'Petición', 'Solicitud de información', 'Denuncia'
pet = {k: (int(((y == PET) & (P[k] == PET)).sum()), int(((y == PET) & (P[k] == SOL)).sum())) for k in ('TF-IDF', 'Gemma 4')}; NP = int((y == PET).sum())
den = {k: int(((y == DEN) & (P[k] == DEN)).sum()) for k in ('TF-IDF', 'Gemma 4')}; ND = int((y == DEN).sum())
mal = P[ev].ne(y[ev], axis=0).all(axis=1); nadie = int(mal.sum()); igual = P[ev][mal].nunique(axis=1) == 1; mismo = int(igual.sum())
ps = int(((y[ev][mal][igual] == PET) & (P[ev][mal][igual]['TF-IDF'] == SOL)).sum())
assert (int(ev.sum()), NP, ND, pet, den, nadie, mismo, ps) == (1322, 788, 21, {'TF-IDF': (500, 147), 'Gemma 4': (341, 332)}, {'TF-IDF': 4, 'Gemma 4': 15}, 167, 59, 36), 'el guion ya no coincide con las predicciones'

e = Escena(12, extra={'12a': .3, '12b': .3, '12c': .3}); T = e.t
titulo = lambda i, x, t, tam=88: G(i, x, -400, texto(0, 0, t, tam))
m = f'<path d="M-4000 -3000H13000V3000H-4000z" fill="{PAPEL}"/>'
# A. Las peticiones de dos modelos
m += titulo('tA', 0, 'Peticiones que el modelo llamó «solicitud»', 82); W = 1500
for j, k in enumerate(('TF-IDF', 'Gemma 4')):
    yy = -230 + 250 * j; ok, so = pet[k]; a, b = W * ok / NP, W * so / NP
    m += texto(-750, yy - 22, k, 56, ancla='start') + f'<g id="ba{j}"><rect x="-750" y="{yy}" width="{W}" height="120" fill="{ACERO}" class="t"/><rect x="-750" y="{yy}" width="{a:.0f}" height="120" fill="{VERDE}" class="t"/>' + texto(-750 + a / 2, yy + 80, f'{ok}', 62, HOJA) + '</g>'
    m += f'<g id="so{j}"><rect x="{-750 + a:.0f}" y="{yy}" width="{b:.0f}" height="120" fill="{CORAL}" class="t"/>' + texto(-750 + a + b / 2, yy + 80, f'{so}', 62, HOJA) + '</g>'
m += G('ley', 0, 268, ''.join(f'<rect x="{x}" y="-30" width="44" height="44" fill="{c}" class="t" style="stroke-width:5"/>' + texto(x + 60, 8, t, 44, ancla='start') for x, c, t in ((-700, VERDE, 'acertó'), (-380, CORAL, 'la llamó solicitud'), (130, ACERO, 'otro error'))) + texto(700, 8, f'de {NP} peticiones', 44, ancla='end'))
# B. Fallan distinto
B = 3000
m += titulo('tB', B, 'Empatan en la nota, fallan distinto')
for j, k in enumerate(('Gemma 4', 'TF-IDF')):
    yy = -235 + 130 * j
    m += texto(B - 900, yy + 20, k, 58, ancla='start') + ''.join(f'<circle id="d{j}_{i}" cx="{B - 620 + 56 * i}" cy="{yy}" r="21" fill="{HOJA}" class="t" style="stroke-width:6"/>' for i in range(ND)) + G(f'nd{j}', B + 740, yy, texto(0, 22, f'{den[k]} de {ND}', 62))
m += texto(B - 900, -310, 'Denuncias encontradas', 46, MOSTAZA if False else TINTA, ancla='start', extra='opacity=".7"')
m += G('pt', B, 150, texto(-900, -50, 'Peticiones acertadas', 46, ancla='start', extra='opacity=".7"') + caja(-900, -20, 860, 120) + texto(-470, 62, f'TF-IDF: {pet["TF-IDF"][0]}', 70) + caja(40, -20, 860, 120) + texto(470, 62, f'Gemma 4: {pet["Gemma 4"][0]}', 70))
# C. Las cartas que ninguno acierta
C = 6000; lado = lambda n: 40 * math.sqrt(n); x0, y1 = C - 880, 250
m += titulo('tC', C, 'Las cartas que ningún modelo acierta')
for i, (n, col) in enumerate(((nadie, ACERO), (mismo, MOSTAZA), (ps, CORAL))): m += f'<rect id="q{i}" x="{x0}" y="{y1 - lado(n):.0f}" width="{lado(n):.0f}" height="{lado(n):.0f}" fill="{col}" class="t"/>'
for i, (n, col, t) in enumerate(((nadie, ACERO, 'cartas que ninguno acierta'), (mismo, MOSTAZA, 'con la misma respuesta equivocada'), (ps, CORAL, 'peticiones llamadas solicitud'))):
    m += G(f'r{i}', C - 260, -210 + 150 * i, f'<rect x="0" y="-56" width="76" height="76" fill="{col}" class="t" style="stroke-width:6"/>' + texto(110, 14, f'{n}', 92, ancla='start') + texto(110 + 60 * len(str(n)), 10, t, 52, ancla='start'))
m += G('nota', C + 300, 272, texto(0, 0, f'de {int(ev.sum()):,} cartas · seis modelos · BETO y LoRA con la semilla 42'.replace(',', '.'), 38, extra='opacity=".75"'))
# D. Por dónde mejorar
D = 9000
m += titulo('tD', D, 'Por dónde mejorar', 96)
for j, (t, l1, l2) in enumerate((('1 · Combinar modelos', 'uno encuentra denuncias,', 'otro acierta peticiones'), ('2 · Aclarar la frontera', 'entre petición y', 'solicitud de información'))):
    m += G(f'cam{j}', D - 460 + 920 * j, -30, caja(-410, -200, 820, 400, HOJA) + f'<rect x="-410" y="-200" width="820" height="110" fill="{(VERDE, CORAL)[j]}" class="t"/>' + texto(0, -124, t, 62, HOJA) + texto(0, 10, l1, 58, mano=True) + texto(0, 90, l2, 58, mano=True))

a, b, c, d = (T(x) for x in ('12a', '12b', '12c', '12d')); tf2 = T('12b', 'TF-IDF'); enc = T('12b', 'encuentra'); par = T('12d', 'Para') - .15
e.anima(f'''
gsap.set("#so0, #so1, #ba0, #ba1", {{ opacity: 0 }});
mueve([0, -40, .93], 0, {b} - .1, "none"); brota("#tA", {T('12a', 'confundir')} - .2); aparece("#ba0", {T('12a', 'TF-IDF')} - .2); aparece("#ley", {T('12a', 'TF-IDF')}); aparece("#so0", {T('12a', 'hace')}); aparece("#ba1", {T('12a', 'Gemma')} - .2); aparece("#so1", {T('12a', 'Gemma')} + .7);
corta([{B}, -40, .93], {b} - .1); mueve([{B}, -40, .98], {b} - .1, {c} - .1, "none"); aparece("#tB", {b});
for (let i = 0; i < {den['Gemma 4']}; i++) tl.to("#d0_" + i, {{ fill: "{CORAL}", duration: .12 }}, {enc} + i * .04);
for (let i = 0; i < {den['TF-IDF']}; i++) tl.to("#d1_" + i, {{ fill: "{CORAL}", duration: .12 }}, {tf2} + i * .08);
brota("#nd0", {enc} + .6); brota("#nd1", {tf2} + .4); brota("#pt", {T('12b', 'cambio')});
corta([{C}, -40, .93], {c} - .1); mueve([{C}, -40, .98], {c} - .1, {par}, "none"); aparece("#tC", {c}); gsap.set("#q0, #q1, #q2", {{ opacity: 0 }});
aparece("#q0", {T('12c', 'ninguno')}); brota("#r0", {T('12c', 'ninguno')} + .2); aparece("#nota", {T('12c', 'ninguno')} + .5); aparece("#q1", {T('12c', 'ellas')}); brota("#r1", {T('12c', 'ellas')} + .2); aparece("#q2", {T('12c', 'esas')}); brota("#r2", {T('12c', 'esas')} + .2);
corta([{D}, -40, .93], {par}); mueve([{D}, -40, .98], {par}, FIN, "none"); aparece("#tD", {T('12d', 'mejorar')} - .3); brota("#cam0", {T('12d', 'combinar')}); brota("#cam1", {T('12d', 'aclarar')});
''')
e.suena('toque', T('12a', 'hace'), T('12a', 'Gemma') + .7, enc + .6, tf2 + .4, T('12b', 'cambio'), T('12c', 'ninguno') + .2, T('12c', 'ellas') + .2, T('12c', 'esas') + .2, T('12d', 'combinar'), T('12d', 'aclarar')); e.suena('papel', b - .2, c - .2, par - .1)
e.suena('tic', *[enc + i * .04 for i in range(den['Gemma 4'])], *[tf2 + i * .08 for i in range(den['TF-IDF'])])
e.escribe(m, [0, -40, .93])
