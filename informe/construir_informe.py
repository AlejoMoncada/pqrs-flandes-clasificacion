"""Genera informe/INFORME_BASE.docx: versión base del informe técnico de 4 páginas, para que el equipo la edite.

Uso, desde PF/:  uv run --with python-docx python informe/construir_informe.py
Todas las cifras salen de resultados/*.json; si cambia un resultado, se vuelve a generar. Lo marcado «Por completar» lo escribe el equipo.
"""
import json
from pathlib import Path
import pandas as pd
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH as AL
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

D = Path(__file__).resolve().parent; PF = D.parent; R = PF/'resultados'; lee = lambda n: json.loads((R/n).read_text())
base = lee('metricas.json'); C = base['conteos']; Q = base['calidad']; B0, B1 = base['B0'], base['B1']; E = lee('analisis_errores.json')
n3 = lambda v: f'{v:.3f}'.replace('.', ','); ic = lambda p: f'[{n3(p[0])}; {n3(p[1])}]'; s3 = lambda v: f'{v:+.3f}'.replace('.', ',').replace('-', '−'); mil = lambda v: f'{v:,}'.replace(',', '.')
pc = lambda v, d=1: f'{100 * v:.{d}f}'.replace('.', ',') + ' %'
MODELOS = [('BETO, ajuste completo', 'metricas_beto.json', '3 semillas'), ('BETO con LoRA', 'metricas_lora.json', '3 semillas'), ('Qwen 2.5 7B', 'metricas_fewshot.json', '1 corrida'),
           ('Gemma 4 12B', 'metricas_fewshot_gemma.json', '1 corrida'), ('Ministral 3 8B *', 'metricas_fewshot_ministral8b.json', '1 corrida'),
           ('K2 Horizon 7B *', 'metricas_fewshot_k2h7b.json', '1 corrida'), ('Nanbeige 4.3 3B *', 'metricas_fewshot_nanbeige3b.json', '1 corrida')]
M = {n: lee(f) for n, f, _ in MODELOS}; prom = lambda n: M[n]['promedio_semillas']; dif = lambda n: prom(n)['diferencia_vs_B1']
empata = lambda n: dif(n)['ic95'][0] <= 0 <= dif(n)['ic95'][1]; emp = [n for n in M if empata(n)]; assert all(dif(n)['ic95'][1] < 0 for n in M if not empata(n))
res = E['resumen']; tg = E['tfidf_vs_gemma']; pares = E['pares_misma_respuesta']; top = max(pares, key=pares.get); PET = base['clases_evaluables'][0]; nP = B1['por_clase'][PET]['n']; DEN = 'Denuncia'
beto, lora, mini = M['BETO, ajuste completo'], M['BETO con LoRA'], M['Ministral 3 8B *']
tasa = lambda v: f'{v:.5f}'.rstrip('0').replace('.', ',')
EST = base['estabilidad_B1']; EB = base['errores_B1']; cb, cl = beto['configuracion'], lora['configuracion']; rev = lambda c: c['revision'][:7]
qw, ge = M['Qwen 2.5 7B'], M['Gemma 4 12B']
# Fallas de TF-IDF dentro de su 20 % más seguro: misma regla del notebook 07
_b = pd.read_csv(R/'predicciones_base.csv'); _b = _b[_b.tipo.isin(base['clases_evaluables'])]; _seg = _b[_b.b1_confianza >= _b.b1_confianza.quantile(.8)]; F_SEG = float((_seg.b1 != _seg.tipo).mean())
dos = lambda v: f'{v:.2f}'.replace('.', ','); ms = lambda v: f'{v:.1f}'.replace('.', ','); lat_beto = sorted(beto['latencia_p95_ms'].values()); seg_gen = sorted(m_['segundos_por_solicitud'] for m_ in (qw, ge, mini))
letras = {2: 'dos', 3: 'tres', 4: 'cuatro', 5: 'cinco'}; ne, nd = len(emp), len(M) - len(emp)

# Pauta gráfica Unisabana, la misma de las entregas anteriores: Arial, azul Sabana #001C64, contraste #193F9E,
# logotipo arriba, tablas con encabezado azul y filas alternas, pie con asignatura y número de página.
doc = Document(); sec = doc.sections[0]; sec.page_width, sec.page_height = Inches(8.5), Inches(11)
sec.left_margin = sec.right_margin = Inches(.85); sec.top_margin = Inches(.7); sec.bottom_margin = Inches(.75); sec.footer_distance = Inches(.35)
est = doc.styles['Normal']; est.font.name = 'Arial'; est.font.size = Pt(9.5); est.element.rPr.rFonts.set(qn('w:eastAsia'), 'Arial')
est.font.color.rgb = RGBColor(0x1A, 0x1A, 0x1A); est.paragraph_format.space_after = Pt(4); est.paragraph_format.line_spacing = 1.05
TINTA, AZUL2, GRIS, NOTA = RGBColor(0x00, 0x1C, 0x64), RGBColor(0x19, 0x3F, 0x9E), RGBColor(0x59, 0x59, 0x59), RGBColor(0xB2, 0x3A, 0x17)

def regla(p, color='001C64', grosor=12):
    bd = OxmlElement('w:pBdr'); b = OxmlElement('w:bottom')
    for k, v in (('val', 'single'), ('sz', str(grosor)), ('space', '4'), ('color', color)): b.set(qn(f'w:{k}'), v)
    bd.append(b); p._p.get_or_add_pPr().append(bd)

pie = sec.footer.paragraphs[0]; pie.alignment = AL.CENTER
for t in ('Universidad de La Sabana · Maestría en Inteligencia Artificial · Modelos de lenguaje de gran escala   ·   ', None):
    r = pie.add_run(t or ''); r.font.size = Pt(8); r.font.color.rgb = GRIS
    if t is None:
        for tipo, txt in (('begin', None), (None, 'PAGE'), ('end', None)):
            if tipo: e = OxmlElement('w:fldChar'); e.set(qn('w:fldCharType'), tipo)
            else: e = OxmlElement('w:instrText'); e.set(qn('xml:space'), 'preserve'); e.text = txt
            r._r.append(e)

def parrafo(partes, al=AL.JUSTIFY, z=None, color=None, tras=None, cursiva=False):
    """`partes`: cadena, o lista de (texto, negrita)."""
    p = doc.add_paragraph(); p.alignment = al
    if tras is not None: p.paragraph_format.space_after = Pt(tras)
    for t, b in ([(partes, False)] if isinstance(partes, str) else partes):
        r = p.add_run(t); r.bold = b; r.italic = cursiva
        if z: r.font.size = Pt(z)
        if color: r.font.color.rgb = color
    return p
def seccion(t):
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(7); p.paragraph_format.space_after = Pt(3); p.paragraph_format.keep_with_next = True
    r = p.add_run(t); r.bold = True; r.font.size = Pt(11.5); r.font.color.rgb = TINTA
    regla(p, '193F9E', 4)
def completar(t): parrafo(f'Por completar: {t}', color=NOTA, cursiva=True, z=10)
def figura(nombre, pie, ancho=6.1):
    p = doc.add_paragraph(); p.alignment = AL.CENTER; p.paragraph_format.space_after = Pt(2); p.paragraph_format.keep_with_next = True; p.add_run().add_picture(str(PF/'figuras'/f'{nombre}.png'), width=Inches(ancho))
    parrafo(pie, al=AL.CENTER, z=9.5, tras=6)
def sombrea(celda, color):
    sh = OxmlElement('w:shd'); sh.set(qn('w:val'), 'clear'); sh.set(qn('w:color'), 'auto'); sh.set(qn('w:fill'), color); celda._tc.get_or_add_tcPr().append(sh)

# ---------- Título ----------
logo = doc.add_paragraph(); logo.alignment = AL.CENTER; logo.paragraph_format.space_after = Pt(2); logo.add_run().add_picture(str(D/'logo_unisabana.png'), width=Inches(2.3))
parrafo('Maestría en Inteligencia Artificial · Modelos de lenguaje de gran escala · Informe técnico del proyecto final', al=AL.CENTER, z=8.5, color=GRIS, tras=6)
parrafo([('¿Supera un modelo de lenguaje a una línea base clásica al clasificar PQRS ciudadanas en español?', True)], al=AL.CENTER, z=15, color=TINTA, tras=4)
parrafo('Juan Sebastián Bravo Espejo, Noel Eduardo Pérez Barrios, Edgar Julián Méndez Ortegón y William Alejandro Moncada Cifuentes', al=AL.CENTER, z=9.5, tras=0)
regla(parrafo('Chía, Cundinamarca · Diciembre de 2026', al=AL.CENTER, z=8.5, color=GRIS, tras=8), '001C64', 12)

parrafo([('Resumen. ', True), (
    f'Comparamos una línea base clásica (TF-IDF con regresión logística) con dos familias de modelos de lenguaje para clasificar el tipo de {mil(C["sin_duplicados"])} solicitudes ciudadanas '
    f'de la Alcaldía de Flandes, Tolima: BETO entrenado (ajuste completo y LoRA) y modelos generativos abiertos con 15 ejemplos. Con validación cruzada de cinco grupos y comparación pareada, '
    f'la línea base obtiene un macro-F1 de {n3(B1["macro_f1"])} {ic(B1["ic95"])}. Ningún modelo la supera: {letras.get(ne, ne)} empatan y {letras.get(nd, nd)} quedan por debajo. '
    f'El error más frecuente de todos los modelos es llamar «solicitud de información» a una petición, y {E["ninguno_acierta"]} cartas ({pc(E["ninguno_acierta"] / E["cartas"])}) no las acierta ninguno. '
    'Los resultados son compatibles con un límite impuesto por las etiquetas, hipótesis que queda por comprobar.', False)], z=9.5)

# ---------- 1 ----------
seccion('1. Introducción')
parrafo('Las alcaldías colombianas reciben peticiones, quejas, reclamos, solicitudes de información y denuncias (PQRS). Hoy una persona lee cada texto y decide de qué tipo es, y de ese tipo depende el trámite: '
        'la Ley 1755 de 2015 fija quince días para resolver una petición y diez para las de documentos e información [3]. Clasificar mal una solicitud puede, entonces, cambiar el plazo con que se atiende.')
parrafo(f'La pregunta del proyecto es si un modelo de lenguaje asigna el tipo mejor que una técnica clásica y barata. La hipótesis inicial era que BETO superaría a TF-IDF por al menos 0,08 de macro-F1 y llegaría a 0,70. '
        'El alcance es deliberadamente estrecho: un municipio, un canal y cinco tipos. El uso previsto no reemplaza a la persona: el modelo propone un tipo con su confianza y, cuando duda, decide una persona.')

# ---------- 2 ----------
seccion('2. Estado del arte')
parrafo('Para textos cortos, pesar palabras con TF-IDF [9] y ajustar un clasificador lineal sigue siendo una línea base difícil de superar con pocos datos. BERT [10] introdujo el preentrenamiento bidireccional '
        'que luego se ajusta a cada tarea; BETO [1] es un modelo de ese tipo entrenado solo con texto en español, que al ajustarse supera a los modelos multilingües en la mayoría de las tareas en que se evaluó. '
        'LoRA [2] congela los pesos del modelo y entrena matrices de bajo rango añadidas a cada capa, con una fracción de los parámetros. '
        'Los modelos generativos permiten una tercera vía: no entrenar y mostrar unos pocos ejemplos dentro de la instrucción.')
parrafo('Hay dos antecedentes cercanos. El Departamento Nacional de Planeación intentó clasificar por tipo de documento las PQRSD que recibe (ocho tipos, entre ellos petición, queja, reclamo, denuncia y solicitud de información) '
        'combinando cinco formas de limpiar el texto, cuatro representaciones (entre ellas TF-IDF y Doc2Vec) y cinco clasificadores; obtuvo un poder de predicción bajo y concluyó que hacía falta estandarizar el registro '
        'de las PQRSD o separar el análisis por canal de atención [7]. Nuestro proyecto toma esa segunda recomendación: usa un solo canal. En quejas de clientes, Blümel y Zaki [8] compararon clasificadores clásicos, '
        'redes convolucionales, BiLSTM y BERT para priorizar quejas, y encontraron que BERT y TF-IDF con regresión logística obtenían el macro-F1 más alto. Ninguno de los dos compara, sobre las mismas cartas y con intervalos de confianza, '
        'una línea base clásica con modelos de lenguaje ajustados y generativos en PQRS de una alcaldía, que es el aporte de este trabajo.')

# ---------- 3 ----------
seccion('3. Datos y método')
parrafo([('Datos. ', True), (
    f'El conjunto abierto de la alcaldía [4] trae {mil(C["filas"])} registros. Usamos solo el formulario formal ({mil(C["canal_formal"])}), porque en los otros canales casi todo viene marcado con el mismo tipo, '
    f'y quitamos los textos repetidos antes de repartir, para que una carta no quede a la vez en estudio y en examen: quedan {mil(C["sin_duplicados"])}. Cinco tipos tienen casos suficientes para evaluarse '
    f'({mil(C["casos_clases_evaluables"])} cartas); el {pc(B1["por_clase"][PET]["n"] / C["sin_duplicados"])} son peticiones y solo {B1["por_clase"][DEN]["n"]} son denuncias. '
    f'Las etiquetas son las originales de la alcaldía: hay {Q["textos_identicos_con_etiqueta_distinta"]} textos idénticos con etiqueta distinta y, de {Q["pares_casi_duplicados_sim_0.80"]} pares casi iguales, '
    f'{Q["pares_casi_duplicados_con_etiqueta_distinta"]} tienen tipos distintos. Ningún texto de solicitud se reproduce en este informe, porque pueden contener datos personales.', False)])
parrafo([('Modelos. ', True), (
    f'Línea base: TF-IDF con regresión logística. Solución propuesta: (a) BETO [1] con ajuste completo ({round(beto["parametros_entrenables"] / 1e6)} millones de parámetros) y con LoRA (r = {lora["configuracion"]["r"]}, '
    f'{pc(lora["porcentaje_entrenable"] / 100, 2)} de los parámetros); (b) modelos generativos abiertos, cuantizados a 4 bits y sin entrenar, que ven 15 ejemplos (tres por tipo, tomados de los grupos de estudio) '
    'y responden con una letra; se toma la de mayor probabilidad. Como referencia mínima se incluye responder siempre la clase mayoritaria.', False)])
parrafo([('Protocolo. ', True), (
    'Validación cruzada estratificada de cinco grupos, con los mismos grupos para todos los modelos; cada modelo, y el vocabulario de TF-IDF, se ajusta solo con los cuatro grupos de estudio. '
    'La medida principal es el macro-F1 sobre los cinco tipos, en el que cada tipo pesa lo mismo. Los intervalos del 95 % se obtienen por remuestreo estratificado con 1.000 repeticiones, '
    'y la diferencia entre dos modelos se calcula sobre las mismas cartas (comparación pareada). BETO y LoRA se entrenan con tres semillas y se reporta el promedio, no la mejor. '
    f'Como comprobación de que el resultado no depende del reparto, la línea base se repitió con otras dos particiones (macro-F1 de {n3(EST["particion_semilla_7"])} y {n3(EST["particion_semilla_2026"])}) '
    f'y obligando a que los textos casi iguales queden en el mismo grupo ({n3(EST["casi_duplicados_agrupados"])}).', False)])

# ---------- 4 ----------
seccion('4. Resultados')
parrafo(f'La Tabla 1 reúne los resultados. Responder siempre «Petición» acierta el {pc(B0["exactitud"], 0)} de las cartas, pero su macro-F1 es {n3(B0["macro_f1"])}: por eso la exactitud no sirve aquí como medida principal. '
        f'Ningún modelo supera a la línea base. {", ".join(n.replace(" *", "") for n in emp[:-1])} y {emp[-1].replace(" *", "")} empatan con ella, porque el intervalo de su diferencia incluye el cero; los demás quedan por debajo. '
        'La hipótesis inicial no se cumplió.')
FILAS = [('Modelo', 'Macro-F1', 'IC 95 %', 'Exactitud', 'Diferencia con TF-IDF (IC 95 %)', 'Lectura'), ('Clase mayoritaria', n3(B0['macro_f1']), '—', n3(B0['exactitud']), '—', '—'),
         ('TF-IDF + regresión logística (línea base)', n3(B1['macro_f1']), ic(B1['ic95']), n3(B1['exactitud']), 'referencia', '—')]
FILAS += [(f'{n} ({c})', n3(prom(n)['macro_f1']), ic(prom(n)['ic95']), n3(prom(n)['exactitud']), f'{s3(dif(n)["macro_f1"])} [{s3(dif(n)["ic95"][0])}; {s3(dif(n)["ic95"][1])}]', 'empate' if empata(n) else 'por debajo') for n, _, c in MODELOS]
ANCHOS = (2.35, .7, 1.05, .7, 1.45, .75)
t = doc.add_table(rows=len(FILAS), cols=6); t.style = 'Table Grid'; t.alignment = WD_TABLE_ALIGNMENT.CENTER; t.autofit = False
pr = t._tbl.tblPr; fijo = OxmlElement('w:tblLayout'); fijo.set(qn('w:type'), 'fixed'); pr.append(fijo)        # sin esto, Word y LibreOffice reparten las columnas por su cuenta
for k, a in enumerate(ANCHOS): t.columns[k].width = Inches(a)
for i, fila in enumerate(FILAS):
    for k, v in enumerate(fila):
        q = t.cell(i, k); q.width = Inches(ANCHOS[k]); q.text = ''; p = q.paragraphs[0]; p.alignment = AL.LEFT if k == 0 else AL.CENTER; p.paragraph_format.space_after = Pt(0)
        r = p.add_run(v); r.font.size = Pt(8); r.bold = i in (0, 2)
        if i == 0: sombrea(q, '001C64'); r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        elif i % 2 == 0: sombrea(q, 'F4F4F4')
parrafo('Tabla 1. Resultados sobre las mismas cartas. «Empate»: el intervalo de la diferencia incluye el cero. * Corrida exploratoria, posterior a los primeros resultados.', al=AL.CENTER, z=9.5, tras=6).paragraph_format.space_before = Pt(3)
figura('04a_diferencia_frente_a_tfidf', 'Figura 1. Diferencia de macro-F1 de cada modelo frente a TF-IDF, con su intervalo del 95 %.', 5.6)
parrafo([('Errores. ', True), (
    f'TF-IDF y Gemma 4 empatan en el promedio, pero fallan en cartas distintas: TF-IDF acierta {res["TF-IDF"]["peticiones_acertadas"]} de las {nP} peticiones y encuentra {res["TF-IDF"]["denuncias_encontradas"]} de las '
    f'{res["TF-IDF"]["denuncias"]} denuncias; Gemma 4 acierta {res["Gemma 4"]["peticiones_acertadas"]} peticiones y encuentra {res["Gemma 4"]["denuncias_encontradas"]} denuncias. '
    f'Al menos uno de los dos acierta en el {pc(tg["alguno_acierta"])} de las cartas, una cota que no se alcanza en la práctica pero que mide cuánto se complementan. '
    f'El error más frecuente de los seis modelos analizados es el mismo (Figura 2): llamar «solicitud de información» a una petición, {res["TF-IDF"]["peticiones_llamadas_solicitud"]} veces en TF-IDF y '
    f'{res["Gemma 4"]["peticiones_llamadas_solicitud"]} en Gemma 4. Ningún modelo acierta {E["ninguno_acierta"]} cartas ({pc(E["ninguno_acierta"] / E["cartas"])}); en {E["misma_respuesta_equivocada"]} de ellas '
    f'los seis dan la misma respuesta equivocada, y en {pares[top]} esa respuesta es «{top}».', False)])
parrafo([('Un error concreto y su causa probable. ', True), (
    'En la demostración, un texto redactado por el equipo (no es una carta real) que empieza con «Denuncio que un vecino está construyendo sin licencia» recibe de TF-IDF la respuesta Queja con 24 % de confianza, '
    f'y Denuncia queda en cuarto lugar con 12 %. La causa probable está en los datos de estudio: con {B1["por_clase"][DEN]["n"]} denuncias en total, cada modelo aprende con unas {round(B1["por_clase"][DEN]["n"] * 4 / 5)}, '
    'y las palabras propias de una denuncia pesan menos que las que comparte con quejas y peticiones. La acción es doble: como la confianza es baja, el caso pasa a una persona, y el tipo necesita más ejemplos etiquetados. '
    f'El segundo foco es la frontera entre Petición y Solicitud de información: concentra {EB["peticion_vs_solicitud_info"]} de los {EB["total"]} errores de TF-IDF ({pc(EB["proporcion"])}), '
    'y allí la causa probable no es el modelo sino la etiqueta, porque hay textos casi iguales con tipos distintos.', False)])
parrafo([('Otras medidas. ', True), (
    f'Los modelos generativos respondieron «Otro tipo», una salida que no corresponde a ninguno de los cinco tipos evaluados, en {qw["respuestas_otro_tipo"]} (Qwen 2.5), {ge["respuestas_otro_tipo"]} (Gemma 4) y '
    f'{mini["respuestas_otro_tipo"]} cartas (Ministral 3). En tiempo de respuesta, TF-IDF tarda {ms(base["latencia_p95_ms_mac"])} ms por solicitud (percentil 95) y BETO entre {ms(lat_beto[0])} y {ms(lat_beto[-1])} ms según el equipo; '
    f'los generativos, entre {dos(seg_gen[0])} y {dos(seg_gen[-1])} s por solicitud, medidos en tarjetas distintas y por eso no comparables entre sí.', False)])
figura('05b_peticiones_llamadas_solicitud', f'Figura 2. Qué respondió cada modelo en las {nP} cartas cuyo tipo real es Petición. BETO y LoRA con la semilla 42.', 5.6)

# ---------- 5 ----------
seccion('5. Discusión y límites')
parrafo('Lo medido es que, con estos datos y este protocolo, entrenar un modelo de lenguaje o usar uno generativo con ejemplos no mejora a la línea base. Lo que sigue es interpretación: que seis modelos de familias distintas '
        'coincidan en la misma respuesta equivocada es compatible con etiquetas originales discutibles en la frontera entre «Petición» y «Solicitud de información», lo que pondría un techo común a todos. '
        'La prueba de acuerdo entre personas, que es la que puede respaldar o descartar esa lectura, todavía no tiene resultados.')
parrafo(f'Límites: un solo municipio y un solo canal; solo {B1["por_clase"][DEN]["n"]} denuncias, con un intervalo muy ancho; etiquetas sin validar; los modelos generativos se probaron una sola vez; '
        f'y los tiempos no son comparables entre modelos porque se midieron en tarjetas distintas (Ministral 3 respondió en {dos(mini["segundos_por_solicitud"])} s por solicitud en una L4).')
parrafo([('Uso previsto y usos no recomendados. ', True), (
    'Siguiendo la práctica de documentar uso, evaluación y límites de un modelo [6], el uso previsto es proponer el tipo a quien clasifica y dejar a una persona los casos de baja confianza. '
    f'No lo usaríamos para asignar tipos sin revisión, ni para decidir plazos legales, ni en otro municipio u otro canal sin volver a evaluarlo, ni para detectar denuncias: la línea base encuentra {res["TF-IDF"]["denuncias_encontradas"]} de {res["TF-IDF"]["denuncias"]}. '
    f'Antes de llevarlo a un entorno real habría que medir el acuerdo entre personas, el desempeño en cartas nuevas y el error entre los casos que se asignarían solos: hoy, en el 20 % más seguro de TF-IDF, falla el {pc(F_SEG)}.', False)])
parrafo([('Acuerdo entre personas. ', True), (
    'La prueba quedó diseñada pero no se ejecutó antes de esta entrega, por lo que no se reporta ninguna cifra: 50 cartas de una muestra balanceada por tipo, cada una leída a ciegas por dos integrantes en parejas que rotan, '
    'con el kappa de Fleiss como medida y un umbral de 0,60 fijado antes de anotar. Si el acuerdo entre personas queda por debajo de ese umbral en la frontera entre «Petición» y «Solicitud de información», '
    'el techo observado se explicaría por las etiquetas y no por los modelos.', False)])

# ---------- 6 ----------
seccion('6. Conclusiones y siguiente experimento')
parrafo('Para esta tarea recomendamos empezar con TF-IDF y revisión humana de los casos de baja confianza: rinde igual que los mejores modelos de lenguaje probados y cuesta mucho menos. '
        'Un modelo abierto y pequeño basta para empatar, pero ninguno está listo para operar sin supervisión. El siguiente experimento concreto es combinar TF-IDF con un modelo generativo en los mismos cinco grupos '
        'y compararlo con el mismo remuestreo pareado; en paralelo, volver a etiquetar con una guía escrita la frontera entre «Petición» y «Solicitud de información».')

seccion('7. Reproducibilidad')
parrafo(f'El código, los notebooks ejecutados y las predicciones de cada modelo están en github.com/AlejoMoncada/pqrs-flandes-clasificacion; los datos se descargan de [4]. '
        f'Las particiones se guardan en resultados/particiones.csv (SHA-256 {cb["particiones_sha256"][:12]}…) y cada archivo de métricas registra esa huella. Semillas: 42, 7 y 2026. '
        f'BETO (revisión {rev(cb)}): tasa de aprendizaje {tasa(cb["tasa"])}, lote de {cb["lote"]}, hasta {cb["epocas_max"]} épocas con paciencia de {cb["paciencia"]}, {cb["max_tokens"]} tokens y {pc(cb["validacion_interna"], 0)} del estudio '
        f'como validación interna para detener el entrenamiento. LoRA: r = {cl["r"]}, alfa = {cl["alpha"]}, tasa {tasa(cl["tasa"])}, hasta {cl["epocas_max"]} épocas. '
        f'Generativos: revisión fija de cada modelo [5], 4 bits, semilla 42, ejemplos recortados a {ge["configuracion"]["palabras_ejemplo"]} palabras y cartas a {ge["configuracion"]["palabras_caso"]}. '
        'Pesos: los de partida de BETO y de los modelos generativos se descargan de Hugging Face en la revisión indicada [5]; los pesos ajustados de BETO y de LoRA no se publican, porque el notebook 02 los regenera con las mismas semillas; '
        'los coeficientes de la línea base van incluidos en el tablero de demostración. '
        'Cómputo: tarjetas Tesla T4 y NVIDIA L4 en Colab, y un Mac M4 para la línea base. Las versiones de las librerías se imprimen en los notebooks y el entorno local está en entorno.txt.')

# ---------- Referencias ----------
seccion('Referencias')
REFS = ['[1] Cañete, J., Chaperon, G., Fuentes, R., Ho, J.-H., Kang, H. y Pérez, J. (2020). Spanish Pre-Trained BERT Model and Evaluation Data. PML4DC Workshop at ICLR 2020. arXiv:2308.02976.',
        '[2] Hu, E. J., Shen, Y., Wallis, P., Allen-Zhu, Z., Li, Y., Wang, S., Wang, L. y Chen, W. (2022). LoRA: Low-Rank Adaptation of Large Language Models. ICLR 2022. arXiv:2106.09685.',
        '[3] Congreso de Colombia (2015). Ley 1755 de 2015, por medio de la cual se regula el derecho fundamental de petición. Artículo 14.',
        '[4] Alcaldía de Flandes, Tolima. Informe de peticiones, quejas, reclamos y solicitudes Alcaldía de Flandes. Datos Abiertos Colombia, conjunto gb9w-jt96. https://www.datos.gov.co/resource/gb9w-jt96',
        f'[5] Modelos, con su revisión, en Hugging Face: {beto["configuracion"]["modelo"]}; ' + '; '.join(M[n]['configuracion']['modelo'] for n in ('Qwen 2.5 7B', 'Gemma 4 12B', 'Ministral 3 8B *')) + '.',
        '[6] Mitchell, M. et al. (2019). Model Cards for Model Reporting. FAT* ’19. https://doi.org/10.1145/3287560.3287596',
        '[7] Departamento Nacional de Planeación, Dirección de Desarrollo Digital (s. f.). Análisis y clasificación de las peticiones, quejas, reclamos, sugerencias y denuncias (PQRSD) radicadas en el DNP. '
        'https://colaboracion.dnp.gov.co/CDT/Desarrollo%20Digital/Big%20Data/06%20PQRS/PQRSD_informe.pdf',
        '[8] Blümel, J. y Zaki, M. (2022). Comparative Analysis of Classical and Deep Learning-based Natural Language Processing for Prioritizing Customer Complaints. '
        'Proceedings of the 55th Hawaii International Conference on System Sciences. https://doi.org/10.24251/HICSS.2022.236',
        '[9] Spärck Jones, K. (1972). A Statistical Interpretation of Term Specificity and Its Application in Retrieval. Journal of Documentation, 28(1), 11-21. https://doi.org/10.1108/eb026526',
        '[10] Devlin, J., Chang, M.-W., Lee, K. y Toutanova, K. (2019). BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding. NAACL-HLT 2019, 4171-4186. https://doi.org/10.18653/v1/N19-1423']
for r in REFS: parrafo(r, al=AL.LEFT, z=8, tras=1)

salida = D/'INFORME_BASE.docx'; doc.save(salida); print(salida)
