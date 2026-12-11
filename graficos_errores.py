"""Figuras del análisis de errores, en el estilo común. Todo sale de resultados/predicciones_*.csv; ninguna cifra se escribe a mano.

Uso: python graficos_errores.py   →  figuras/05a_fallan_distinto, 05b_peticiones_llamadas_solicitud, 05c_matrices_de_confusion (.png y .svg)
"""
import json
import pandas as pd
from estilo_graficos import *

R, FIG = AQUI/'resultados', AQUI/'figuras'
EVAL = json.loads((R/'metricas_fewshot.json').read_text())['clases_evaluables']; PET, SOL, DEN = 'Petición', 'Solicitud de información', 'Denuncia'
base = pd.read_csv(R/'predicciones_base.csv').sort_values('id').reset_index(drop=True); P = pd.DataFrame({'TF-IDF': base.b1})
for nombre, f in {'BETO': 'beto', 'LoRA': 'lora', 'Qwen 2.5': 'fewshot', 'Gemma 4': 'fewshot_gemma', 'Ministral 3': 'fewshot_ministral8b'}.items():
    d = pd.read_csv(R/f'predicciones_{f}.csv'); d = d[d.semilla == 42].sort_values('id').reset_index(drop=True); assert (d.id == base.id).all(); P[nombre] = d.pred
y = base.tipo; N = {c: int((y == c).sum()) for c in EVAL}; halla = lambda m, c: int(((y == c) & (P[m] == c)).sum())
A, B = 'TF-IDF', 'Gemma 4'
NOTA = 'Validación cruzada de 5 grupos · BETO y LoRA con la semilla 42'

# ---------- A. Fallan distinto: pesas por tipo ----------
fila = lambda c: f'{c} · {miles(N[c])} cartas'; orden = [fila(c) for c in EVAL]
pes = pd.DataFrame([dict(tipo=fila(c), modelo=m, pct=100 * halla(m, c) / N[c], n=halla(m, c)) for c in EVAL for m in (A, B)])
ancho = pes.pivot(index='tipo', columns='modelo', values='pct').reset_index()
pes['mayor'] = pes.groupby('tipo').pct.transform('max') == pes.pct
pes['texto'] = [f'{round(p)} % ({miles(n)})' for p, n in zip(pes.pct, pes.n)]
ejex = alt.X('pct:Q', scale=alt.Scale(domain=[0, 100]), axis=alt.Axis(values=[0, 50, 100], labelExpr="datum.value + ' %'", labelColor=SECUNDARIO, title=None))
ejey = alt.Y('tipo:N', sort=orden, title=None, axis=alt.Axis(labelFontSize=16))
color = alt.Color('modelo:N', scale=alt.Scale(domain=[A, B], range=[SECUNDARIO, FOCO]), legend=None)
barra = alt.Chart(ancho).mark_rule(strokeWidth=5, color=CONTEXTO_CLARO).encode(x=alt.X(f'{A}:Q', scale=alt.Scale(domain=[0, 100])), x2=f'{B}:Q', y=ejey)
puntos = alt.Chart(pes).mark_circle(size=330, opacity=1).encode(x=ejex, y=ejey, color=color)
etq = lambda lado: alt.Chart(pes[pes.mayor == (lado == 'der')]).mark_text(align='left' if lado == 'der' else 'right', dx=16 if lado == 'der' else -16, fontSize=16).encode(
    x=ejex, y=ejey, text='texto:N', color=alt.Color('modelo:N', scale=alt.Scale(domain=[A, B], range=[TINTA, FOCO_TEXTO]), legend=None))
nombres = alt.Chart(pes[pes.tipo == orden[0]]).mark_text(dy=-24, fontSize=16).encode(x=ejex, y=ejey, text='modelo:N', color=alt.Color('modelo:N', scale=alt.Scale(domain=[A, B], range=[TINTA, FOCO_TEXTO]), legend=None))
fa = termina((barra + puntos + etq('der') + etq('izq') + nombres).resolve_scale(color='independent').properties(width=760, height=alt.Step(64)),
             'Empatan en macro-F1, pero no aciertan las mismas cartas',
             [f'{B} encuentra {halla(B, DEN)} de las {N[DEN]} denuncias y {A}, {halla(A, DEN)}. En cambio, {A} acierta {halla(A, PET)} de las {N[PET]} peticiones y {B}, {halla(B, PET)}.',
              f'Porcentaje de cartas de cada tipo que el modelo acierta (entre paréntesis, cuántas) · {NOTA}'])

# ---------- B. La confusión principal: una barra al 100 % por modelo ----------
PARTES = ['Acertó', 'La llamó «solicitud de información»', 'Otro error']; COL = dict(zip(PARTES, (CONTEXTO, FOCO_TEXTO, CONTEXTO_CLARO))); TXT = dict(zip(PARTES, (TINTA, BLANCO, TINTA)))
assert all(contraste(TXT[p], COL[p]) >= 4.5 for p in PARTES)
seg = []
for m in P:
    ok, so = halla(m, PET), int(((y == PET) & (P[m] == SOL)).sum()); x0 = 0
    for p, v in zip(PARTES, (ok, so, N[PET] - ok - so)): seg.append(dict(modelo=m, parte=p, n=v, x0=x0, x1=x0 + v, medio=x0 + v / 2, solicitud=so)); x0 += v
seg = pd.DataFrame(seg); om = list(seg[seg.parte == PARTES[1]].sort_values('n', ascending=False).modelo)
ejem = alt.Y('modelo:N', sort=om, title=None, axis=alt.Axis(labelFontSize=17)); ejen = alt.X('x0:Q', scale=alt.Scale(domain=[0, N[PET]]), axis=None)
barras = alt.Chart(seg).mark_bar(stroke=BLANCO, strokeWidth=3, height=40).encode(x=ejen, x2='x1:Q', y=ejem, color=alt.Color('parte:N', scale=alt.Scale(domain=PARTES, range=[COL[p] for p in PARTES]), legend=None))
cifras = alt.Chart(seg).mark_text(fontSize=17).encode(x=alt.X('medio:Q', scale=alt.Scale(domain=[0, N[PET]])), y=ejem, text='n:Q', color=alt.Color('parte:N', scale=alt.Scale(domain=PARTES, range=[TXT[p] for p in PARTES]), legend=None))
cabeza = alt.Chart(seg[seg.modelo == om[0]]).mark_text(dy=-36, fontSize=15).encode(x=alt.X('medio:Q', scale=alt.Scale(domain=[0, N[PET]])), y=ejem, text='parte:N',
                                                                                    color=alt.Color('parte:N', scale=alt.Scale(domain=PARTES, range=[SECUNDARIO, FOCO_TEXTO, SECUNDARIO]), legend=None))
peor, mejor = seg[seg.parte == PARTES[1]].sort_values('n').iloc[[-1, 0]].itertuples()
fb = termina((barras + cifras + cabeza).resolve_scale(color='independent').properties(width=820, height=alt.Step(58)),
             'Todos los modelos confunden peticiones con solicitudes de información',
             [f'Es el error más frecuente de los seis. {peor.modelo} lo hace en {peor.n} de las {N[PET]} peticiones; {mejor.modelo}, el que menos, en {mejor.n}.',
              f'Qué respondió cada modelo en las {N[PET]} cartas cuyo tipo real es Petición · {NOTA}'])

# ---------- C. Matrices de confusión, con el total real de cada tipo ----------
COLS = EVAL + ['Otra respuesta']; parte = {c: c.replace('Solicitud de información', 'Solicitud de|información').replace('Otra respuesta', 'Otra|respuesta') for c in COLS}
celdas = []
for m in (A, B):
    resp = P[m].where(P[m].isin(EVAL), 'Otra respuesta')
    for c in EVAL:
        for r in COLS:
            n = int(((y == c) & (resp == r)).sum()); celdas.append(dict(modelo=m, real=fila(c), respuesta=parte[r], n=n, pct=n / N[c], foco=(c, r) == (PET, SOL)))
    assert all(sum(x['n'] for x in celdas if x['modelo'] == m and x['real'] == fila(c)) == N[c] for c in EVAL)      # cada fila suma el total real del tipo
celdas = pd.DataFrame(celdas)
# Cinco escalones en vez de un degradado continuo: se distingue a simple vista qué celda pesa más, y la cifra se lee en todos
CORTES = [.05, .20, .40, .60]; TONOS = ['#F4F6F8', '#D5DFE5', CONTEXTO, '#2F5D7C', TINTA]; LETRA = [TINTA, TINTA, TINTA, BLANCO, BLANCO]
ROTULOS = ['menos del 5 %', '5 a 20 %', '20 a 40 %', '40 a 60 %', '60 % o más']
assert all(contraste(l, t) >= 4.5 for l, t in zip(LETRA, TONOS))
celdas['escalon'] = pd.cut(celdas.pct, [-1] + CORTES + [2], labels=ROTULOS, right=False).astype(str)
ejer = alt.Y('real:N', sort=orden, title=None, axis=alt.Axis(labelFontSize=16)); ejec = alt.X('respuesta:N', sort=[parte[c] for c in COLS], title='Respuesta del modelo',
                                                                                                    axis=alt.Axis(orient='top', labelAngle=0, labelExpr="split(datum.label, '|')", labelFontSize=15, labelBaseline='line-bottom', labelLineHeight=18, labelPadding=30, titlePadding=12))
def matriz(m, con_filas):
    d = celdas[celdas.modelo == m]; yy = ejer if con_filas else alt.Y('real:N', sort=orden, title=None, axis=None)
    calor = alt.Chart(d).mark_rect(stroke=BLANCO, strokeWidth=3).encode(x=ejec, y=yy, color=alt.Color('escalon:N', scale=alt.Scale(domain=ROTULOS, range=TONOS),
        legend=None if not con_filas else alt.Legend(title='Parte de su fila:', titleLimit=400, orient='bottom', direction='horizontal', symbolType='square', symbolSize=420, symbolStrokeWidth=0, labelFontSize=15, titleFontSize=15,
                          labelColor=TINTA, titleColor=SECUNDARIO, titleFontWeight='normal', columnPadding=22, offset=26, titleOrient='left', titlePadding=18)))
    marco = alt.Chart(d[d.foco]).mark_rect(fillOpacity=0, stroke=FOCO, strokeWidth=5).encode(x=ejec, y=yy)
    num = alt.Chart(d).mark_text(fontSize=18).encode(x=ejec, y=yy, text='n:Q', color=alt.Color('escalon:N', scale=alt.Scale(domain=ROTULOS, range=LETRA), legend=None))
    return (calor + marco + num).resolve_scale(color='independent').properties(width=alt.Step(96), height=alt.Step(56), title=alt.TitleParams(m, anchor='middle', fontSize=18, color=TINTA, font=FUENTE, fontWeight='bold', dy=-6))
pa, pb = (int(((y == PET) & (P[m] == SOL)).sum()) for m in (A, B))
fc = termina(alt.hconcat(matriz(A, True), matriz(B, False), spacing=36),
             'La confusión se concentra entre Petición y Solicitud de información',
             [f'De las {N[PET]} peticiones, {A} llama «solicitud de información» a {pa} y {B}, a {pb} (recuadro).',
              'Cartas por tipo real (filas) y por respuesta del modelo (columnas). Cuanto más oscura la celda, mayor parte de su fila · ' + NOTA])

if __name__ == '__main__':
    for g, n in ((fa, '05a_fallan_distinto'), (fb, '05b_peticiones_llamadas_solicitud'), (fc, '05c_matrices_de_confusion')): print(guarda(g, FIG/n))
