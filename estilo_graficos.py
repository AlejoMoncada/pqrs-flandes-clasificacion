"""Estilo común de los gráficos del proyecto (Altair), con los colores y la tipografía del video. Ver GUIA_GRAFICOS.md.

Uso:
    from estilo_graficos import *
    grafico = termina(capas, 'Título con la conclusión', ['Subtítulo: qué se mide, unidad y casos'])
    guarda(grafico, 'figuras/nombre')        # escribe nombre.png (alta resolución) y nombre.svg
"""
from pathlib import Path
import altair as alt
import vl_convert as vlc

AQUI = Path(__file__).resolve().parent
vlc.register_font_directory(str(AQUI/'video/escenas/assets'))          # Archivo Narrow, la misma del video

TINTA, SECUNDARIO = '#14213D', '#5B6673'                               # texto y títulos; texto secundario
FOCO, FOCO_TEXTO = '#E4572E', '#B23A17'                                # marcas de foco; foco con texto encima o texto de foco
SEGUNDO = '#2F5D62'                                                    # segundo foco, solo si hace falta
CONTEXTO, CONTEXTO_CLARO = '#9FB4BF', '#DDE4E8'                        # marcas de contexto: siempre con etiqueta directa en tinta
BLANCO, PAPEL = '#FFFFFF', '#F6ECD9'                                   # fondo de informe y notebooks; fondo de láminas
FUENTE = 'Archivo Narrow'

def luminancia(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]; c = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]
def contraste(a, b):
    """Contraste WCAG entre dos colores. El texto debe llegar a 4,5 sobre su fondo."""
    x, y = sorted((luminancia(a), luminancia(b))); return (y + .05) / (x + .05)
for texto, fondo in ((TINTA, BLANCO), (SECUNDARIO, BLANCO), (FOCO_TEXTO, BLANCO), (BLANCO, FOCO_TEXTO), (TINTA, CONTEXTO), (TINTA, CONTEXTO_CLARO), (TINTA, PAPEL)):
    assert contraste(texto, fondo) >= 4.5, (texto, fondo, round(contraste(texto, fondo), 2))

coma = lambda v, d=2: f'{v:.{d}f}'.replace('.', ',')                   # coma decimal
miles = lambda v: f'{v:,}'.replace(',', '.')

def termina(grafico, titulo, subtitulo, fondo=BLANCO, ancho=None):
    """Aplica el estilo común: título con la conclusión a la izquierda, sin marco ni cuadrícula, texto en tinta."""
    if ancho: grafico = grafico.properties(width=ancho)
    return (grafico.properties(title=alt.TitleParams(text=titulo, subtitle=subtitulo, anchor='start', offset=18, fontSize=24, subtitleFontSize=15, color=TINTA, subtitleColor=SECUNDARIO,
                                                     font=FUENTE, subtitleFont=FUENTE, fontWeight='bold', subtitleFontWeight='bold', subtitleLineHeight=20, subtitlePadding=6))
            .configure(background=fondo, font=FUENTE, padding=24)
            .configure_view(stroke=None)
            .configure_axis(grid=False, domain=False, ticks=False, labelColor=TINTA, titleColor=SECUNDARIO, labelFont=FUENTE, titleFont=FUENTE, labelFontSize=15, titleFontSize=14,
                            labelFontWeight='bold', titleFontWeight='bold', labelPadding=10, labelLimit=400)
            .configure_text(font=FUENTE, fontWeight='bold', fontSize=15, color=TINTA)
            .configure_legend(disable=True))

def guarda(grafico, ruta, escala=3):
    ruta = Path(ruta); grafico.save(str(ruta.with_suffix('.png')), scale_factor=escala); grafico.save(str(ruta.with_suffix('.svg'))); return ruta.with_suffix('.png')
