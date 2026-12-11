"""Crea las cuatro planillas ciegas de anotación y la clave. Ejecutar desde PF/ una sola vez.

Muestra: 20 casos por cada uno de los cinco tipos evaluables, semilla 42, como máximo un caso por
grupo de textos casi iguales. El balance da evidencia sobre los tipos pequeños; acuerdo.py reporta
también los valores ponderados por la frecuencia real de cada tipo.

Reparto: cada caso lo leen dos personas y cada persona lee 50 casos, 10 por tipo. Las seis parejas
posibles comparten 16 o 17 casos, para que el acuerdo no dependa de una sola pareja.
"""
import math, sys
from pathlib import Path
import numpy as np, pandas as pd
from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.properties import PageSetupProperties

SAL = Path('anotacion'); SEMILLA, POR_TIPO = 42, 20
EQUIPO = ['Sebastián', 'Noel', 'Edgar', 'William']
TANDAS = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]     # en cada tanda participan los cuatro
if any(SAL.glob('planilla_*.xlsx')) and '--reemplazar' not in sys.argv:
    sys.exit('Las planillas ya existen y pueden tener respuestas. Use --reemplazar para crearlas de nuevo.')

d = pd.read_excel('datos/pqrs_flandes_gb9w-jt96.xlsx')
d.columns = ['id', 'fecha', 'tipo', 'anonima', 'texto', 'estado', 'delegada', 'origen']
df = d[d.origen == 'PQRDS'].drop_duplicates('texto').reset_index(drop=True)
part = pd.read_csv('resultados/particiones.csv')
assert (df.id.values == part.id.values).all() and (df.tipo.values == part.tipo.values).all()
df['grupo'] = part.grupo
n = df.tipo.value_counts(); EVAL = n[n >= 20].index.tolist()

rng = np.random.default_rng(SEMILLA); filas, usados = [], set()
for t in sorted(EVAL, key=lambda k: n[k]):                 # primero los tipos con menos casos
    tomados = 0
    for i in rng.permutation(df.index[df.tipo == t]):
        if df.grupo[i] in usados: continue
        usados.add(df.grupo[i]); filas.append(i); tomados += 1
        if tomados == POR_TIPO: break
    assert tomados == POR_TIPO, t
m = df.loc[rng.permutation(filas), ['id', 'tipo', 'texto']].reset_index(drop=True)
m.insert(0, 'caso', np.arange(1, len(m) + 1))
m['p1'] = m['p2'] = ''
for j, t in enumerate(EVAL):                               # 4, 3 y 3 casos por pareja; la tanda de 4 rota entre tipos
    ix = list(rng.permutation(m.index[m.tipo == t]))
    for k, tanda in enumerate(TANDAS):
        for a, b in tanda:
            for _ in range(4 if j % 3 == k else 3):
                i = ix.pop(); m.loc[i, ['p1', 'p2']] = [EQUIPO[a], EQUIPO[b]]
    assert not ix
m[['caso', 'id', 'tipo', 'p1', 'p2']].to_csv(SAL/'clave_no_abrir.csv', index=False)

OPCIONES = ['Petición', 'Solicitud de información', 'Queja', 'Reclamo', 'Denuncia', 'No se puede determinar']
FUENTE = 'MinTIC, página de PQRSD (actualizada el 13 de junio de 2025)'
GUIA = [
    ('Petición', 'Pide que la entidad haga, entregue, autorice o resuelva algo.', 'Solicito que reparen la luminaria de mi cuadra.'),
    ('Solicitud de información', 'Pide saber algo o recibir datos: requisitos, horarios, estado de un trámite.', '¿Qué documentos necesito para el certificado de residencia?'),
    ('Queja', 'Expresa inconformidad con la conducta de un servidor público.', 'El funcionario de la ventanilla me trató mal.'),
    ('Reclamo', 'Expresa insatisfacción con la prestación de un servicio o con una atención deficiente de la entidad.', 'Llevamos dos semanas sin recolección de basura.'),
    ('Denuncia', 'Informa una conducta posiblemente irregular para que se investigue.', 'Denuncio una construcción sin licencia.'),
    ('No se puede determinar', 'El texto no alcanza para decidir o no corresponde a ninguno de los cinco tipos.', 'Buenos días.'),
]
PASOS = [
    'Trabaje solo. No comente los casos con el equipo hasta que los cuatro terminen.',
    'No consulte la etiqueta original, las predicciones ni el archivo clave_no_abrir.csv.',
    'En la hoja Casos, llene solo las celdas amarillas: elija el tipo en la lista. El comentario es opcional.',
    'Si hay varios propósitos, elija el principal: lo que la persona espera que haga la entidad.',
    'Juzgue por el contenido, no por la palabra que use el ciudadano. «Presento una queja» puede ser un reclamo.',
    'Responda los 50 casos. Si no puede decidir, use «No se puede determinar»; no deje celdas vacías.',
    'Si un texto largo aparece cortado, seleccione la celda y léalo completo en la barra de fórmulas.',
    'Los textos pueden tener datos personales. No comparta este archivo por canales públicos.',
]
AZUL, AMARILLO, GRIS = '1F3A5F', 'FFF8D6', 'D9DEE5'
F = lambda **k: Font(name='Arial', size=k.pop('size', 11), **k)
borde = Border(*[Side(style='thin', color=GRIS)] * 4)
def celda(h, r, c, v, fuente=None, relleno=None, centro=False, b=True):
    x = h.cell(r, c, v); x.font = fuente or F()
    x.alignment = Alignment(wrap_text=True, vertical='top', horizontal='center' if centro else 'left')
    if relleno: x.fill = PatternFill('solid', fgColor=relleno)
    if b: x.border = borde
    return x
def encabezado(h, r, textos):
    for c, t in enumerate(textos, 1): celda(h, r, c, t, F(bold=True, color='FFFFFF'), AZUL)

def planilla(persona, orden):
    fin = len(orden) + 1
    wb = Workbook(); g = wb.active; g.title = 'Guía'; g.sheet_view.showGridLines = False
    for c, a in zip('ABC', (28, 62, 58)): g.column_dimensions[c].width = a
    g['A1'] = f'Anotación de {len(orden)} solicitudes · {persona}'; g['A1'].font = F(size=16, bold=True, color=AZUL)
    celda(g, 3, 1, 'Casos respondidos', F(bold=True)); celda(g, 3, 2, f'=COUNTA(Casos!$C$2:$C${fin})&" de {len(orden)}"')
    g['A6'] = 'Instrucciones'; g['A6'].font = F(size=13, bold=True, color=AZUL); r = 7
    for i, p in enumerate(PASOS, 1):
        g.merge_cells(start_row=r, end_row=r, start_column=1, end_column=3); celda(g, r, 1, f'{i}. {p}', b=False); g.row_dimensions[r].height = 18; r += 1
    r += 1; g.cell(r, 1, 'Tipos').font = F(size=13, bold=True, color=AZUL); r += 1
    encabezado(g, r, ['Tipo', 'Cuándo usarlo', 'Ejemplo inventado']); r += 1
    for t, u, e in GUIA:
        celda(g, r, 1, t, F(bold=True)); celda(g, r, 2, u); celda(g, r, 3, e); g.row_dimensions[r].height = 32; r += 1
    r += 1
    for t in (f'Queja, reclamo y denuncia resumen las definiciones de {FUENTE}.',
              'Esa página incluye las solicitudes de información dentro de las peticiones. La regla que separa los dos tipos (pedir que se haga algo o pedir saber algo) la fijó el equipo para este ejercicio.'):
        g.merge_cells(start_row=r, end_row=r, start_column=1, end_column=3); celda(g, r, 1, t, F(size=10, color='555555'), b=False); g.row_dimensions[r].height = 28; r += 1

    h = wb.create_sheet('Casos'); encabezado(h, 1, ['Caso', 'Texto', 'Tipo', 'Comentario (opcional)'])
    for c, a in zip('ABCD', (8, 110, 28, 36)): h.column_dimensions[c].width = a
    for r, (_, f) in enumerate(m.loc[orden].iterrows(), 2):
        texto = str(f.texto).replace('\r\n', '\n').replace('_x000D_', '').strip()
        celda(h, r, 1, int(f.caso), centro=True); celda(h, r, 2, texto).data_type = 's'
        celda(h, r, 3, None, relleno=AMARILLO); celda(h, r, 4, None, relleno=AMARILLO)
        lineas = sum(max(1, math.ceil(len(l) / 100)) for l in texto.split('\n'))
        h.row_dimensions[r].height = min(409, max(30, 15 * lineas + 6))
    dv = DataValidation(type='list', formula1='"' + ','.join(OPCIONES) + '"', allow_blank=True, showErrorMessage=True,
                        errorTitle='Tipo no válido', error='Elija una opción de la lista.')
    h.add_data_validation(dv); dv.add(f'C2:C{fin}')
    h.conditional_formatting.add(f'A2:A{fin}', FormulaRule(formula=['$C2<>""'], fill=PatternFill('solid', bgColor='CFE8D5')))
    h.freeze_panes = 'C2'
    for x in (g, h):
        x.page_setup.orientation = 'landscape'; x.page_setup.fitToWidth, x.page_setup.fitToHeight = 1, 0; x.sheet_properties.pageSetUpPr = PageSetupProperties(fitToPage=True)
    wb.save(SAL/f'planilla_{persona}.xlsx')

for persona in EQUIPO:                                     # cada persona ve sus casos en otro orden
    suyos = m.index[(m.p1 == persona) | (m.p2 == persona)]
    assert len(suyos) == 50 and (m.tipo[suyos].value_counts() == 10).all()
    planilla(persona, rng.permutation(suyos))
print('Planillas creadas:', ', '.join(EQUIPO), '| casos:', len(m), '| parejas:', sorted(m.groupby(['p1', 'p2']).size()))
