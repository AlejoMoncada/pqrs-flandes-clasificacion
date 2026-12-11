"""Figuras de datos y resultados, en el estilo común. Todo sale de resultados/*.json y *.csv; ninguna cifra se escribe a mano.

Uso: python graficos_resultados.py   →  figuras/01a_distribucion_de_tipos, 02a_f1_por_tipo_tfidf, 03a_matriz_de_confusion_tfidf, 04a_diferencia_frente_a_tfidf (.png y .svg)
Las figuras 01 a 04 originales (las que escriben los notebooks) no se tocan.
"""
import json
import pandas as pd
from estilo_graficos import *
from graficos_errores import matriz, N, P, y, A, PET, SOL, EVAL, R, FIG

lee = lambda n: json.loads((R/n).read_text()); base = lee('metricas.json'); B1 = base['B1']; C = base['conteos']
signo = lambda v, d=3: f'{v:+.{d}f}'.replace('.', ',').replace('-', '−')
tinta_sobre = lambda color: alt.Scale(domain=[True, False], range=color)

# ---------- 01a. Distribución de tipos ----------
part = pd.read_csv(R/'particiones.csv'); assert len(part) == C['sin_duplicados']
d1 = part.tipo.value_counts().rename_axis('tipo').reset_index(name='n'); d1['grupo'] = ['foco' if t == PET else 'evaluable' if t in EVAL else 'fuera' for t in d1.tipo]
d1['texto'] = [f'{miles(n)} · {coma(100 * n / len(part), 1)} %' for n in d1.n]; fuera = d1[d1.grupo == 'fuera']
eje1 = alt.Y('tipo:N', sort=list(d1.tipo), title=None, axis=alt.Axis(labelFontSize=17)); x1 = alt.X('n:Q', axis=None, scale=alt.Scale(domain=[0, d1.n.max()]))
g1 = alt.Scale(domain=['foco', 'evaluable', 'fuera'], range=[FOCO, CONTEXTO, CONTEXTO_CLARO])
f1 = termina((alt.Chart(d1).mark_bar(height=34).encode(x=x1, y=eje1, color=alt.Color('grupo:N', scale=g1, legend=None))
              + alt.Chart(d1).mark_text(align='left', dx=10, fontSize=17).encode(x=x1, y=eje1, text='texto:N')).properties(width=640, height=alt.Step(52)),
             'Más de la mitad de las solicitudes son peticiones',
             [f'Solicitudes del canal formal, sin duplicados: {miles(len(part))}. Cantidad y porcentaje por tipo.',
              f'En tono más claro, los {len(fuera)} tipos con menos de 20 casos ({miles(int(fuera.n.sum()))} cartas): quedan fuera del macro-F1.'])

# ---------- 02a. F1 por tipo con TF-IDF ----------
META = 0.70                                                             # meta del macro-F1 planteada en la hipótesis inicial (HOJA_DE_CIFRAS.md)
d2 = pd.DataFrame([dict(tipo=f'{c} · {miles(v["n"])} cartas', f1=v['f1'], lo=v['f1_ic95'][0], hi=v['f1_ic95'][1]) for c, v in B1['por_clase'].items()]).sort_values('f1', ascending=False)
peor = d2.f1.idxmin(); d2['foco'] = d2.index == peor; d2['texto'] = [f'{coma(f)}  [{coma(a)}; {coma(b)}]' for f, a, b in zip(d2.f1, d2.lo, d2.hi)]
eje2 = alt.Y('tipo:N', sort=list(d2.tipo), title=None, axis=alt.Axis(labelFontSize=17)); esc2 = alt.Scale(domain=[0, 1])
x2 = alt.X('f1:Q', scale=esc2, axis=alt.Axis(values=[0, .25, .5, .75, 1], labelExpr="replace(format(datum.value, '.2f'), '.', ',')", labelColor=SECUNDARIO, title='F1 de cada tipo, con intervalo del 95 %'))
lineas = pd.DataFrame([dict(x=B1['macro_f1'], texto=f'Promedio de los cinco: {coma(B1["macro_f1"])}', lado='right', dx=-8),
                       dict(x=META, texto=f'Meta del promedio: {coma(META)}', lado='left', dx=8)])
capas2 = [alt.Chart(lineas).mark_rule(color=SECUNDARIO, strokeDash=[5, 5], strokeWidth=1.5).encode(x=alt.X('x:Q', scale=esc2))]
capas2 += [alt.Chart(lineas[lineas.lado == l]).mark_text(align=l, dx=dx, fontSize=14, color=SECUNDARIO).encode(x=alt.X('x:Q', scale=esc2), y=alt.value(-12), text='texto:N') for l, dx in (('right', -8), ('left', 8))]
capas2 += [alt.Chart(d2).mark_rule(strokeWidth=5, strokeCap='round').encode(x=alt.X('lo:Q', scale=esc2), x2='hi:Q', y=eje2, color=alt.Color('foco:N', scale=tinta_sobre(['#F3B8A6', CONTEXTO]), legend=None)),
           alt.Chart(d2).mark_circle(size=300, opacity=1).encode(x=x2, y=eje2, color=alt.Color('foco:N', scale=tinta_sobre([FOCO, SECUNDARIO]), legend=None)),
           alt.Chart(d2).mark_text(align='left', fontSize=16).encode(x=alt.value(668), y=eje2, text='texto:N', color=alt.Color('foco:N', scale=tinta_sobre([FOCO_TEXTO, TINTA]), legend=None))]
mejor = d2.iloc[0]; malo = d2.loc[peor]
f2 = termina(alt.layer(*capas2).resolve_scale(color='independent').properties(width=650, height=alt.Step(58)),
             f'TF-IDF reconoce las peticiones ({coma(mejor.f1)}) mucho mejor que las denuncias ({coma(malo.f1)})',
             ['Entre menos cartas tiene un tipo, más bajo el F1 y más ancho el intervalo: el de Denuncia va de ' + f'{coma(malo.lo)} a {coma(malo.hi)}.',
              'La meta de 0,70 era para el promedio de los cinco tipos (macro-F1), no para cada tipo · Validación cruzada de 5 grupos'])

# ---------- 03a. Matriz de confusión de TF-IDF ----------
ida, vuelta = (int(((y == a) & (P[A] == b)).sum()) for a, b in ((PET, SOL), (SOL, PET)))
f3 = termina(matriz(A, True),
             'TF-IDF confunde sobre todo Petición con Solicitud de información',
             [f'Llama «solicitud de información» a {ida} de las {N[PET]} peticiones (recuadro), y «petición» a {vuelta} de las {N[SOL]} solicitudes.',
              'Cartas por tipo real (filas) y por respuesta del modelo (columnas) · Validación cruzada de 5 grupos'])

# ---------- 04a. Diferencia de macro-F1 frente a TF-IDF ----------
MODELOS = [('BETO, ajuste completo', 'metricas_beto.json', False), ('BETO con LoRA', 'metricas_lora.json', False), ('Qwen 2.5 7B', 'metricas_fewshot.json', False),
           ('Gemma 4 12B', 'metricas_fewshot_gemma.json', False), ('Ministral 3 8B *', 'metricas_fewshot_ministral8b.json', True),
           ('K2 Horizon 7B *', 'metricas_fewshot_k2h7b.json', True), ('Nanbeige 4.3 3B *', 'metricas_fewshot_nanbeige3b.json', True)]
d4 = []
for nombre, f, _ in MODELOS:
    p = lee(f)['promedio_semillas']; d = p['diferencia_vs_B1']; lo, hi = d['ic95']
    d4.append(dict(modelo=nombre, dif=d['macro_f1'], lo=lo, hi=hi, f1=p['macro_f1'], empata=lo <= 0 <= hi)); assert hi < 0 or lo <= 0, 'un modelo supera a TF-IDF: revisar el título'
d4 = pd.DataFrame(d4).sort_values('dif', ascending=False)
d4['texto'] = [f'{signo(v)}  [{signo(a)}; {signo(b)}]   {"empata" if e else "por debajo"}' for v, a, b, e in zip(d4.dif, d4.lo, d4.hi, d4.empata)]
eje4 = alt.Y('modelo:N', sort=list(d4.modelo), title=None, axis=alt.Axis(labelFontSize=17)); esc4 = alt.Scale(domain=[-.22, .10])
x4 = alt.X('dif:Q', scale=esc4, axis=alt.Axis(values=[-.2, -.1, 0, .1], labelColor=SECUNDARIO, title='Diferencia de macro-F1 frente a TF-IDF, con intervalo del 95 %',
                                              labelExpr="datum.value == 0 ? '0' : replace(replace(format(datum.value, '+.1f'), '.', ','), '-', '−')"))
cero = pd.DataFrame([dict(x=0, texto=f'TF-IDF: {coma(B1["macro_f1"], 3)}')])
capas4 = [alt.Chart(cero).mark_rule(color=TINTA, strokeWidth=2).encode(x=alt.X('x:Q', scale=esc4)),
          alt.Chart(cero).mark_text(fontSize=15, color=TINTA).encode(x=alt.X('x:Q', scale=esc4), y=alt.value(-12), text='texto:N'),
          alt.Chart(d4).mark_rule(strokeWidth=5, strokeCap='round').encode(x=alt.X('lo:Q', scale=esc4), x2='hi:Q', y=eje4, color=alt.Color('empata:N', scale=tinta_sobre([CONTEXTO, '#F3B8A6']), legend=None)),
          alt.Chart(d4).mark_circle(size=300, opacity=1).encode(x=x4, y=eje4, color=alt.Color('empata:N', scale=tinta_sobre([SECUNDARIO, FOCO]), legend=None)),
          alt.Chart(d4).mark_text(align='left', fontSize=16).encode(x=alt.value(668), y=eje4, text='texto:N', color=alt.Color('empata:N', scale=tinta_sobre([TINTA, FOCO_TEXTO]), legend=None))]
ne, nd = int(d4.empata.sum()), int((~d4.empata).sum()); letras = {3: 'tres', 4: 'cuatro'}
f4 = termina(alt.layer(*capas4).resolve_scale(color='independent').properties(width=650, height=alt.Step(56)),
             f'Ningún modelo supera a TF-IDF: {letras.get(ne, ne)} empatan y {letras.get(nd, nd)} quedan por debajo',
             ['«Empata»: el intervalo de la diferencia incluye el cero. Diferencia calculada sobre las mismas ' + f'{miles(C["casos_clases_evaluables"])} cartas.',
              'BETO y LoRA: promedio de 3 semillas. Los demás: una corrida con 15 ejemplos · * corrida exploratoria, posterior a los primeros resultados'])

if __name__ == '__main__':
    for g, n in ((f1, '01a_distribucion_de_tipos'), (f2, '02a_f1_por_tipo_tfidf'), (f3, '03a_matriz_de_confusion_tfidf'), (f4, '04a_diferencia_frente_a_tfidf')): print(guarda(g, FIG/n))
