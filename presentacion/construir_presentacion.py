"""Genera PQRS_Flandes_presentacion.pptx con el estilo del video (papel, tinta y un color de foco).

Uso, desde PF/:  uv run --with python-pptx python presentacion/construir_presentacion.py
Las cifras salen de resultados/ y las figuras son las mismas del informe (graficos_resultados.py y graficos_errores.py), sobre fondo papel.
"""
import json, sys
from pathlib import Path
D = Path(__file__).resolve().parent; sys.path.insert(0, str(D.parent))
import altair as alt, pandas as pd
from PIL import Image
from pptx import Presentation
from pptx.util import Inches as I, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN as A, MSO_ANCHOR as V
from estilo_graficos import TINTA, SECUNDARIO, FOCO, FOCO_TEXTO, CONTEXTO_CLARO, BLANCO, PAPEL, coma, miles, contraste
import graficos_resultados as GR, graficos_errores as GE

R = D.parent/'resultados'; IMG = D/'img'; lee = lambda n: json.loads((R/n).read_text())
base = lee('metricas.json'); C = base['conteos']; B0, B1 = base['B0'], base['B1']; E = lee('analisis_errores.json')
beto, lora, mini = lee('metricas_beto.json'), lee('metricas_lora.json'), lee('metricas_fewshot_ministral8b.json')
assert contraste(FOCO_TEXTO, PAPEL) >= 4.5 and contraste(SECUNDARIO, PAPEL) >= 4.5 and contraste(PAPEL, TINTA) >= 4.5

# ---------- Figuras del informe, sobre papel y sin título (el título va en la lámina) ----------
def figura(g, nombre):
    g = g.copy(deep=True); titulo = g.title.text; g.title = alt.Undefined; g.config.background = PAPEL
    ruta = IMG/f'{nombre}.png'; g.save(str(ruta), scale_factor=3); return titulo, ruta
FIGS = {n: figura(g, n) for n, g in (('01a', GR.f1), ('04a', GR.f4), ('05a', GE.fa), ('05b', GE.fb))}

# ---------- Cifras que no están en un json: se calculan con la misma regla del notebook 07 ----------
ev = GE.y.isin(GE.EVAL); conf = pd.read_csv(R/'predicciones_base.csv').sort_values('id').reset_index(drop=True).b1_confianza[ev]
ok = (GE.P['TF-IDF'] == GE.y)[ev]; umbral = conf.quantile(.8); seguros = conf >= umbral
N_SEG, F_SEG = int(seguros.sum()), int((seguros & ~ok).sum())
pares = E['pares_misma_respuesta']; par_top = max(pares, key=pares.get)

# ---------- Lámina base ----------
h = RGBColor.from_string; c = lambda x: x.lstrip('#'); TIT, CUE = 'Arial Narrow', 'Arial'
P = Presentation(); P.slide_width, P.slide_height = I(13.333), I(7.5)
def texto(s, t, x, y, w, hh, z=18, color=TINTA, b=False, al=A.LEFT, an=V.TOP, fuente=CUE, tras=8):
    """Caja de texto. `t` es una cadena o una lista de párrafos; un párrafo puede ser una lista de (texto, negrita)."""
    q = s.shapes.add_textbox(I(x), I(y), I(w), I(hh)).text_frame; q.word_wrap = True; q.vertical_anchor = an
    q.margin_left = q.margin_right = q.margin_top = q.margin_bottom = 0
    for i, l in enumerate(t if isinstance(t, list) else [t]):
        p = q.paragraphs[0] if i == 0 else q.add_paragraph(); p.alignment = al; p.space_after = Pt(tras if isinstance(t, list) else 0)
        for u, bb in (l if isinstance(l, list) else [(l, b)]):
            r = p.add_run(); r.text = u; r.font.size = Pt(z); r.font.bold = bb; r.font.color.rgb = h(c(color)); r.font.name = fuente
def fondo(s, color):
    s.background.fill.solid(); s.background.fill.fore_color.rgb = h(c(color))
def lamina(titulo, quien, nota):
    s = P.slides.add_slide(P.slide_layouts[5]); fondo(s, PAPEL); t = s.shapes.title; t.left, t.top, t.width, t.height = I(.7), I(.45), I(11.9), I(1.25)
    tf = t.text_frame; tf.word_wrap = True; tf.vertical_anchor = V.TOP; tf.margin_left = tf.margin_top = 0; t.text = titulo; p = tf.paragraphs[0]; p.alignment = A.LEFT
    for r in p.runs: r.font.size = Pt(36); r.font.bold = True; r.font.name = TIT; r.font.color.rgb = h(c(TINTA))
    s.notes_slide.notes_text_frame.text = nota
    texto(s, f'Presenta: {quien}', .7, 6.98, 6, .3, 12, SECUNDARIO); texto(s, str(len(P.slides)), 12.03, 6.98, .6, .3, 12, SECUNDARIO, al=A.RIGHT)
    return s
def tarjeta(s, x, y, w, hh, color=BLANCO):
    q = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, I(x), I(y), I(w), I(hh)); q.adjustments[0] = .06; q.fill.solid(); q.fill.fore_color.rgb = h(c(color)); q.line.fill.background(); q.shadow.inherit = False
    return q
def dato(s, x, y, w, numero, rotulo, color=FOCO_TEXTO, z=44):
    texto(s, numero, x, y, w, .8, z, color, True, fuente=TIT); texto(s, rotulo, x, y + .82 * z / 44, w, .9, 16, TINTA)
def flecha(s, x1, y1, x2, y2):
    k = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, I(x1), I(y1), I(x2), I(y2)); k.line.color.rgb = h(c(SECUNDARIO)); k.line.width = Pt(2.25)
    ln = k.line._get_or_add_ln(); ln.append(ln.makeelement('{http://schemas.openxmlformats.org/drawingml/2006/main}tailEnd', {'type': 'triangle'}))
def imagen(s, ruta, x, y, w, hh):
    """Encaja la imagen en la caja sin deformarla, centrada."""
    a, b = Image.open(ruta).size; k = min(w / a, hh / b); return s.shapes.add_picture(str(ruta), I(x + (w - a * k) / 2), I(y + (hh - b * k) / 2), width=I(a * k))
def caja(s, x, y, w, hh, t, color=BLANCO, tinta=TINTA, z=17, b=True):
    q = tarjeta(s, x, y, w, hh, color); tf = q.text_frame; tf.word_wrap = True; tf.vertical_anchor = V.MIDDLE; tf.text = t
    for p in tf.paragraphs:
        p.alignment = A.CENTER
        for r in p.runs: r.font.size = Pt(z); r.font.bold = b; r.font.color.rgb = h(c(tinta)); r.font.name = CUE
ALE, SEB, NOE, EDG = 'Alejandro', 'Sebastián', 'Noel', 'Edgar'

# 1 · Portada
s = P.slides.add_slide(P.slide_layouts[5]); fondo(s, TINTA); t = s.shapes.title; t.left, t.top, t.width, t.height = I(.9), I(1.7), I(11), I(2.3)
t.text_frame.word_wrap = True; t.text_frame.vertical_anchor = V.TOP; t.text = '¿Puede un modelo ordenar las PQRS de una alcaldía?'; p = t.text_frame.paragraphs[0]; p.alignment = A.LEFT
for r in p.runs: r.font.size = Pt(54); r.font.bold = True; r.font.name = TIT; r.font.color.rgb = h(c(PAPEL))
texto(s, 'Clasificación del tipo de solicitud ciudadana en español · Alcaldía de Flandes, Tolima', .9, 4.15, 11, .6, 22, '#F3B8A6')
texto(s, ['Juan Sebastián Bravo Espejo  ·  Noel Eduardo Pérez Barrios', 'Edgar Julián Méndez Ortegón  ·  William Alejandro Moncada Cifuentes',
          'Modelos de lenguaje de gran escala  ·  Maestría en Inteligencia Artificial  ·  Universidad de La Sabana  ·  Diciembre de 2026'], .9, 5.4, 11.5, 1.4, 16, PAPEL)
s.notes_slide.notes_text_frame.text = 'Presenta Alejandro. Pregunta práctica: ¿puede un modelo de lenguaje asignar el tipo de una solicitud ciudadana?'

# 2 · Problema
s = lamina('Hoy una persona lee cada solicitud y decide de qué tipo es', ALE, 'Del tipo depende el camino y el plazo de la respuesta. La propuesta no reemplaza a la persona: el modelo propone y, si duda, decide una persona.')
caja(s, .7, 2.35, 2.7, 1.25, 'Texto del ciudadano'); flecha(s, 3.5, 2.97, 4.25, 2.97); caja(s, 4.35, 2.35, 3.0, 1.25, 'El modelo propone un tipo y su confianza')
flecha(s, 7.45, 2.75, 8.35, 2.25); flecha(s, 7.45, 3.2, 8.35, 3.75)
caja(s, 8.45, 1.75, 4.15, 1.0, 'Confianza alta: se asigna el tipo', TINTA, PAPEL); caja(s, 8.45, 3.25, 4.15, 1.0, 'Confianza baja: decide una persona', FOCO_TEXTO, BLANCO)
for k, (a, b) in enumerate([(miles(C['filas']), 'solicitudes publicadas por la alcaldía en datos abiertos'), ('8', 'tipos de solicitud; cinco tienen casos suficientes para evaluar'),
                            (miles(C['sin_duplicados']), 'cartas del formulario formal, sin repetidos: las que usamos')]): dato(s, .7 + k * 4.1, 4.85, 3.7, a, b)
texto(s, 'Fuente: Alcaldía de Flandes, datos.gov.co, conjunto gb9w-jt96.', .7, 6.6, 11, .3, 12, SECUNDARIO)

# 3 · Datos
tit, ruta = FIGS['01a']
s = lamina(tit, NOE, 'Solo el formulario formal: en los otros canales casi todo viene marcado igual. Con tanta petición, el acierto total engaña; por eso medimos macro-F1.')
imagen(s, ruta, .45, 1.7, 8.9, 5.0)
for k, (a, b) in enumerate([(C['filas'], 'publicadas'), (C['canal_formal'], 'del formulario formal'), (C['sin_duplicados'], 'sin textos repetidos'), (C['casos_clases_evaluables'], 'en los cinco tipos evaluables')]):
    texto(s, [[(miles(a), True), (f'  {b}', False)]], 9.6, 1.95 + k * .62, 3.2, .5, 17)
tarjeta(s, 9.45, 4.85, 3.3, 1.75); texto(s, [[('Responder siempre «Petición» acierta el ', False), (f'{round(100 * B0["exactitud"])} %', True), (', pero su macro-F1 es de apenas ', False), (coma(B0['macro_f1'], 3), True), ('.', False)]],
                                         9.7, 5.05, 2.8, 1.4, 16)

# 4 · Protocolo
s = lamina('El mismo examen para todos los modelos', SEB, 'Los cuidados que hacen comparable el resultado: mismos grupos, sin fuga, misma medida, e incertidumbre medida sobre las mismas cartas.')
CUID = [('5 grupos', 'Validación cruzada estratificada. Todos los modelos usan los mismos grupos.'), ('Sin fuga', 'Los textos repetidos se quitan antes de repartir. El vocabulario se arma solo con los grupos de estudio.'),
        ('Macro-F1', 'Cada tipo pesa lo mismo, tenga 788 cartas o 21.'), ('1.000 remuestreos', 'Intervalo del 95 %. La diferencia entre dos modelos se calcula sobre las mismas cartas.'),
        ('3 semillas', 'BETO y LoRA se entrenan tres veces y se reporta el promedio, no la mejor.'), ('15 ejemplos', 'Los modelos generativos no se entrenan: ven tres ejemplos por tipo, tomados de los grupos de estudio.')]
for k, (a, b) in enumerate(CUID):
    x, y = .7 + (k % 3) * 4.05, 1.95 + (k // 3) * 2.45; tarjeta(s, x, y, 3.8, 2.15); texto(s, a, x + .3, y + .25, 3.2, .6, 28, FOCO_TEXTO, True, fuente=TIT); texto(s, b, x + .3, y + .95, 3.2, 1.1, 15)

# 5 · Método
s = lamina('Una línea base clásica contra dos familias de modelos de lenguaje', SEB, 'TF-IDF es la línea base. La solución propuesta eran los modelos de lenguaje: BETO entrenado (completo y con LoRA) y modelos generativos abiertos con ejemplos.')
FILAS = [('Modelo', 'Cómo trabaja', 'Qué se entrena'), ('TF-IDF + regresión logística\n(línea base)', 'Pesa palabras y fragmentos de cada carta', 'Una regresión logística'),
         ('BETO, ajuste completo', 'Lee la frase completa en español', f'{round(beto["parametros_entrenables"] / 1e6)} millones de parámetros'),
         ('BETO con LoRA', 'Añade piezas pequeñas a BETO y solo ajusta esas', f'{coma(lora["porcentaje_entrenable"], 1)} % de los parámetros'),
         ('Generativos abiertos, a 4 bits\n(Qwen 2.5, Gemma 4, Ministral 3, K2 Horizon, Nanbeige)', 'Leen 15 ejemplos y responden con una letra; se toma la más probable', 'Nada: se usan tal como vienen')]
tb = s.shapes.add_table(len(FILAS), 3, I(.7), I(1.95), I(11.9), I(4.5)).table; tb._tbl.tblPr.set('bandRow', '0')
for k, a in enumerate((4.6, 4.3, 3.0)): tb.columns[k].width = I(a)
for i, fila in enumerate(FILAS):
    for k, v in enumerate(fila):
        q = tb.cell(i, k); q.text = v; q.vertical_anchor = V.MIDDLE; q.fill.solid(); q.fill.fore_color.rgb = h(c(TINTA if i == 0 else BLANCO)); q.margin_left = q.margin_right = I(.18)
        for p in q.text_frame.paragraphs:
            for r in p.runs: r.font.size = Pt(16); r.font.name = CUE; r.font.bold = i == 0 or k == 0; r.font.color.rgb = h(c(PAPEL if i == 0 else FOCO_TEXTO if (i == 1 and k == 0) else TINTA))

# 6 · Resultado central
tit, ruta = FIGS['04a']
s = lamina(tit, SEB, '«Empata» quiere decir que el intervalo de la diferencia incluye el cero. Ministral, K2 Horizon y Nanbeige son una corrida exploratoria posterior: se reportan, pero no cambian la conclusión.')
imagen(s, ruta, .7, 1.7, 11.9, 4.75)
texto(s, 'Macro-F1 de TF-IDF: ' + coma(B1['macro_f1'], 3) + f' [{coma(B1["ic95"][0], 3)}; {coma(B1["ic95"][1], 3)}]. BETO y LoRA: promedio de 3 semillas. * Corrida exploratoria.', .7, 6.52, 11.9, .35, 13, SECUNDARIO)

# 7 · Fallan distinto
tit, ruta = FIGS['05a']
s = lamina(tit, NOE, 'Empatan en el promedio, pero no aciertan las mismas cartas: al menos uno de los dos acierta en el ' + coma(100 * E['tfidf_vs_gemma']['alguno_acierta'], 1) + ' %. Es una cota, no un resultado alcanzable.')
imagen(s, ruta, .45, 1.7, 8.9, 5.0); V2 = E['tfidf_vs_gemma']
tarjeta(s, 9.5, 1.95, 3.25, 4.45)
for k, (a, b) in enumerate([(V2['ambos'], 'aciertan los dos'), (V2['solo_tfidf'], 'solo TF-IDF'), (V2['solo_gemma'], 'solo Gemma 4'), (V2['ninguno'], 'ninguno de los dos')]):
    texto(s, [[(miles(a), True), (f'  {b}', False)]], 9.75, 2.25 + k * .62, 2.8, .5, 17, FOCO_TEXTO if k in (1, 2) else TINTA)
texto(s, f'Cartas de los cinco tipos: {miles(E["cartas"])}. Se complementan: es la base del siguiente experimento.', 9.75, 4.85, 2.75, 1.4, 14)

# 8 · Confusión principal
tit, ruta = FIGS['05b']
s = lamina(tit, NOE, 'Es el error más frecuente de los seis modelos. La frontera entre petición y solicitud de información es la que más cuesta.')
imagen(s, ruta, .7, 1.7, 11.9, 4.75)
texto(s, f'Qué respondió cada modelo en las {GE.N[GE.PET]} cartas cuyo tipo real es Petición. BETO y LoRA con la semilla 42.', .7, 6.52, 11.9, .35, 13, SECUNDARIO)

# 9 y 10 · Demo
def demo(titulo, archivo, pie, nota):
    s = lamina(titulo, EDG, nota); tarjeta(s, .7, 1.7, 11.9, 4.05)
    pic = s.shapes.add_picture(str(IMG/archivo), I(1.0), I(1.85)); pic.crop_top = .335; pic.crop_bottom = .04; pic.crop_left = pic.crop_right = .035
    pic.width = I(11.3); pic.height = int(I(11.3) * (1320 * .625) / (2640 * .93)); texto(s, pie, .7, 5.95, 11.9, .9, 18, TINTA, True); return s
demo('Demo: un acierto que se asigna solo', 'acierto.png', 'El ejemplo lo redactó el equipo: no es una carta real. Con confianza alta, el tipo se asigna sin revisión.',
     'Abrir el dashboard y presionar «Copia de un documento». La demo complementa la evaluación, no la reemplaza.')
demo('Demo: una denuncia que pasa a revisión humana', 'fallo.png',
     f'El umbral reduce el riesgo, no lo elimina: en el 20 % más seguro de TF-IDF ({N_SEG} cartas) todavía falla {F_SEG}, el {coma(100 * F_SEG / N_SEG, 1)} %.',
     'Presionar «Obra sin permiso». El texto empieza con «Denuncio» y el modelo responde Queja, con poca confianza: pasa a una persona.')

# 11 · Límites
s = lamina('Hay cartas que ningún modelo acierta, y eso apunta a las etiquetas', EDG, 'Medido: las cifras. Interpretación: que seis modelos distintos coincidan en la misma respuesta equivocada es compatible con etiquetas discutibles. Falta medir el acuerdo entre personas.')
for k, (a, b) in enumerate([(E['ninguno_acierta'], f'cartas que no acierta ninguno de los seis modelos: {coma(100 * E["ninguno_acierta"] / E["cartas"], 1)} %'),
                            (E['misma_respuesta_equivocada'], 'de ellas, los seis dan la misma respuesta equivocada'), (pares[par_top], f'de esas son «{par_top}»')]): dato(s, .7 + k * 4.1, 1.95, 3.7, miles(a), b)
tarjeta(s, .7, 3.75, 5.8, 3.0); texto(s, 'Límites', 1.0, 3.92, 5.2, .45, 22, FOCO_TEXTO, True, fuente=TIT)
texto(s, ['Un solo municipio y un solo canal.', f'Solo {GE.N[GE.DEN]} denuncias: su intervalo es muy ancho.', 'Los modelos generativos se probaron una sola vez.',
          'Etiquetas sin validar. Que el techo venga de ahí es una hipótesis: falta medir si dos personas coinciden.'], 1.0, 4.5, 5.2, 2.1, 15, tras=4)
tarjeta(s, 6.8, 3.75, 5.8, 3.0, TINTA); texto(s, 'Dónde no lo usaríamos', 7.1, 3.92, 5.2, .45, 22, '#F3B8A6', True, fuente=TIT)
texto(s, ['Para asignar el tipo sin revisión humana.', 'Para decidir plazos legales.', 'En otro municipio u otro canal sin volver a evaluarlo.',
          'Antes de operar: medir el acuerdo entre personas y el error en cartas nuevas.'], 7.1, 4.5, 5.2, 2.1, 15, PAPEL, tras=4)

# 12 · Cierre
s = P.slides.add_slide(P.slide_layouts[5]); fondo(s, TINTA); t = s.shapes.title; t.left, t.top, t.width, t.height = I(.7), I(.45), I(11.9), I(1.25)
t.text_frame.word_wrap = True; t.text_frame.vertical_anchor = V.TOP; t.text_frame.margin_left = t.text_frame.margin_top = 0; t.text = 'Recomendamos empezar con TF-IDF y revisión humana'; p = t.text_frame.paragraphs[0]; p.alignment = A.LEFT
for r in p.runs: r.font.size = Pt(36); r.font.bold = True; r.font.name = TIT; r.font.color.rgb = h(c(PAPEL))
texto(s, 'Qué concluimos', .7, 1.95, 5.6, .5, 24, '#F3B8A6', True, fuente=TIT)
texto(s, ['Ningún modelo de lenguaje superó a la línea base: tres empatan y cuatro quedan por debajo.',
          f'Un modelo abierto y pequeño basta para empatar: Ministral 3 (8B) respondió en {coma(mini["segundos_por_solicitud"])} s por solicitud.',
          'La confianza sirve para repartir el trabajo entre el modelo y las personas, pero no elimina los errores.'], .7, 2.6, 5.6, 3.8, 18, PAPEL, tras=14)
texto(s, 'Qué sigue', 7.0, 1.95, 5.6, .5, 24, '#F3B8A6', True, fuente=TIT)
texto(s, ['Combinar TF-IDF con un modelo generativo en los mismos cinco grupos y compararlo con el mismo remuestreo pareado.',
          'Volver a etiquetar, con una guía escrita, la frontera entre Petición y Solicitud de información.', 'Medir el acuerdo entre personas en 100 cartas.'], 7.0, 2.6, 5.6, 3.8, 18, PAPEL, tras=14)
texto(s, f'Presenta: {ALE}', .7, 6.98, 6, .3, 12, CONTEXTO_CLARO)
s.notes_slide.notes_text_frame.text = 'El tiempo de Ministral se midió en una tarjeta L4 y el de Gemma 4 en una T4: no son comparables entre sí.'

P.core_properties.title = 'Clasificación del tipo de PQRS ciudadanas'; P.core_properties.author = 'Equipo PQRS Flandes'
P.save(D/'PQRS_Flandes_presentacion.pptx'); print(len(P.slides), 'láminas ·', D/'PQRS_Flandes_presentacion.pptx')
