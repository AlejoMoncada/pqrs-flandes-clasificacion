"""Escena 11 · Los cuidados del examen. Va entre la 5 y la 6. Los conteos salen de resultados/; los intervalos, de metricas_*.json."""
from tinta import *
import pandas as pd
R = A.parent.parent/'resultados'; lee = lambda n: json.loads((R/n).read_text())
base = pd.read_csv(R/'predicciones_base.csv'); EVAL = lee('metricas_fewshot.json')['clases_evaluables']
N = [int((base.tipo == c).sum()) for c in EVAL]; assert len(base) == 1353 and N == [788, 282, 117, 114, 21], N
DIF = {k: lee(f)['promedio_semillas']['diferencia_vs_B1'] for k, f in (('BETO', 'metricas_beto.json'), ('LoRA', 'metricas_lora.json'))}
FS = lee('metricas_fewshot.json')['configuracion']; assert FS['ejemplos_por_clase'] == 3
e = Escena(11, extra={'11a': .3, '11c': .2, '11d': .3}); T = e.t
titulo = lambda i, x, t, tam=92: G(i, x, -400, texto(0, 0, t, tam))
m = f'<path d="M-4000 -3000H16000V3000H-4000z" fill="{PAPEL}"/>'
# A. Sin cartas repetidas
m += titulo('tA', 0, 'Tres cuidados del examen')
m += G('c1', -330, -70, cartica(380, 244, HOJA, 8)) + G('c2', 330, -70, cartica(380, 244, HOJA, 8) + texto(0, -150, 'repetida', 54, CORAL)) + equis('x2', 330, -70, 3.2)
m += G('cuenta', 0, 230, caja(-560, -60, 1120, 120) + texto(0, 24, '1.412 cartas · 1.353 sin repetidas', 70))
# B. Solo se aprende con las cartas de estudio
B = 3000
m += titulo('tB', B, 'Se aprende solo con las cartas de estudio', 84)
m += G('est', B - 470, -270, caja(-200, -46, 400, 92, VERDE, 7) + texto(0, 20, 'ESTUDIO', 58, HOJA)) + G('exa', B + 520, -270, caja(-200, -46, 400, 92, CORAL, 7) + texto(0, 20, 'EXAMEN', 58, HOJA))
for k in range(8): m += G(f'ce{k}', B - 770 + 200 * (k % 4), -130 + 130 * (k // 4), cartica(160, 104, HOJA, 5))
for k in range(2): m += G(f'cx{k}', B + 420 + 200 * k, -65, cartica(160, 104, HOJA, 5))
m += trazo('muro', f'M{B + 180} -330V160', TINTA, 26) + G('voc', B - 470, 215, caja(-400, -52, 800, 104, MOSTAZA, 7) + texto(0, 20, 'vocabulario de TF-IDF', 62))
# C. Macro-F1: cada tipo pesa lo mismo
C = 6000
m += titulo('tC', C, 'Macro-F1: cada tipo pesa lo mismo', 88)
for k, (c, n) in enumerate(zip(('Petición', 'Solicitud', 'Reclamo', 'Queja', 'Denuncia'), N)):
    x = C + 370 * (k - 2); r = 135 * math.sqrt(n / N[0])
    m += G(f'bo{k}', x, -110, f'<circle id="ci{k}" r="{r:.0f}" fill="{ACERO}" class="t"/>') + texto(x, 95, f'{n:,}'.replace(',', '.'), 66) + texto(x, 150, c, 46)
    m += G(f'pe{k}', x, 230, caja(-80, -44, 160, 88, MOSTAZA, 7) + texto(0, 20, '1/5', 60))
# D. Diferencia o empate
D = 9000; dx = lambda v: D + 150 + v * 8000
m += titulo('tD', D, 'Dos modelos, las mismas cartas', 88)
m += f'<path id="eje" d="M{D - 660} 170H{D + 860}" class="f"/><path id="cero" d="M{dx(0)} -290V170" stroke="{TINTA}" stroke-width="6" stroke-dasharray="16 14"/>' + G('lc', dx(0), -310, texto(0, 0, 'sin diferencia', 48))
for j, (k, d) in enumerate(DIF.items()):
    y = -170 + 190 * j; lo, hi = d['ic95']; cruza = lo < 0 < hi
    m += texto(D - 900, y + 20, k, 62, ancla='start') + texto(D - 900, y + 66, 'menos TF-IDF', 38, ancla='start') + trazo(f'in{j}', f'M{dx(lo):.0f} {y}H{dx(hi):.0f}', CORAL, 30)
    m += G(f'pt{j}', dx(d['macro_f1']), y, f'<circle r="36" fill="{HOJA}" stroke="{CORAL}" stroke-width="13"/>') + G(f've{j}', D + 560, y, caja(-185, -46, 370, 92, VERDE if cruza else MOSTAZA, 7) + texto(0, 20, 'empate' if cruza else 'diferencia', 58, HOJA if cruza else TINTA))
m += G('rep', D, 262, texto(0, 0, '1.000 repeticiones con las mismas 1.353 cartas', 54))
# E. Los modelos generativos no estudian
E = 12000
m += titulo('tE', E, 'Los modelos generativos no estudian', 88)
for k in range(5):
    for j in range(3): m += G(f'ej{k}_{j}', E + 340 * (k - 2) + 22 * (j - 1), -210 + 34 * j, cartica(210, 134, HOJA, 6))
m += G('quince', E, 25, texto(0, 0, f'{5 * FS["ejemplos_por_clase"]} cartas de ejemplo: 3 de cada tipo', 58))
m += G('resp', E - 400, 190, texto(0, 20, 'Respuesta:', 70))
for k, l in enumerate('ABCDEF'): m += G(f'le{k}', E - 150 + 130 * k, 190, f'<rect id="lr{k}" x="-52" y="-52" width="104" height="104" fill="{HOJA}" class="t" style="stroke-width:7"/>' + texto(0, 24, l, 68))

a, b, c, d, f = (T(x) for x in ('11a', '11b', '11c', '11d', '11e'))
e.anima(f'''
gsap.set("#eje, #cero", {{ opacity: 0 }});
mueve([0, -40, 1.0], 0, {b} - .1, "none"); brota("#tA", .3); brota("#c1", {T('11a', 'repetidas')} - .5); brota("#c2", {T('11a', 'repetidas')} - .3); traza("#x2", {T('11a', 'antes')}, .35);
tl.to("#c2", {{ opacity: .35, duration: .3 }}, {T('11a', 'antes')} + .3); brota("#cuenta", {T('11a', 'repartirlas')});
corta([{B}, -40, .93], {b} - .1); mueve([{B}, -40, .98], {b} - .1, {c} - .1, "none"); aparece("#tB", {b}); brota("#est", {T('11b', 'cada')}); brota("#exa", {T('11b', 'cada')} + .15);
for (let k = 0; k < 8; k++) brota("#ce" + k, {T('11b', 'aprende')} + k * .06, .25); for (let k = 0; k < 2; k++) brota("#cx" + k, {T('11b', 'aprende')} + .5 + k * .08, .25);
traza("#muro", {T('11b', 'solo')}, .5); brota("#voc", {T('11b', 'vocabulario')});
corta([{C}, -40, .93], {c} - .1); mueve([{C}, -40, .98], {c} - .1, {d} - .1, "none"); aparece("#tC", {T('11c', 'Usamos')});
for (let k = 0; k < 5; k++) {{ brota("#bo" + k, {T('11c', 'cinco')} - .3 + k * .1); brota("#pe" + k, {T('11c', 'igual')} - .2 + k * .08, .25); }}
tl.to("#ci4", {{ fill: "{CORAL}", duration: .25 }}, {T('11c', 'denuncias')} - .3); tl.to("#ci0", {{ fill: "{CORAL}", duration: .25 }}, {T('11c', 'peticiones')} - .5);
corta([{D}, -40, .93], {d} - .1); mueve([{D}, -40, .98], {d} - .1, {f} - .1, "none"); aparece("#tD", {d}); aparece("#eje, #cero", {T('11d', 'una')}); aparece("#lc", {T('11d', 'una')});
[0, 1].forEach(j => {{ traza("#in" + j, {T('11d', 'Repetimos')} + .2 + j * .5, .8); brota("#pt" + j, {T('11d', 'Repetimos')} + .1 + j * .5, .3); brota("#ve" + j, {T('11d', 'empate')} - .2 + j * .5); }}); brota("#rep", {T('11d', 'cambiando')});
corta([{E}, -40, .93], {f} - .1); mueve([{E}, -40, .98], {f} - .1, FIN, "none"); aparece("#tE", {T('11e', 'Esos')});
for (let k = 0; k < 5; k++) for (let j = 0; j < 3; j++) cae("#ej" + k + "_" + j, {T('11e', 'leen')} + .2 + (k * 3 + j) * .05, -700, .25);
brota("#quince", {T('11e', 'tres')}); brota("#resp", {T('11e', 'responden')}); for (let k = 0; k < 6; k++) brota("#le" + k, {T('11e', 'responden')} + .1 + k * .06, .2);
tl.to("#lr2", {{ fill: "{MOSTAZA}", duration: .2 }}, {T('11e', 'letra')});
''')
e.suena('toque', T('11a', 'repetidas') - .5, T('11a', 'repetidas') - .3, T('11a', 'repartirlas'), T('11b', 'cada'), T('11b', 'vocabulario'), *[T('11c', 'cinco') - .3 + k * .1 for k in range(5)], *[T('11d', 'empate') - .2 + j * .5 for j in range(2)], T('11e', 'letra'))
e.suena('pluma', T('11a', 'antes'), T('11b', 'solo'), T('11d', 'Repetimos') + .2); e.suena('papel', b - .2, c - .2, d - .2, f - .2, T('11e', 'leen') + .2)
e.escribe(m, [0, -40, .95])
