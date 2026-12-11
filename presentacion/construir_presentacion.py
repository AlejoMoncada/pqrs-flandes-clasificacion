"""Genera PQRS_Flandes_presentacion.pptx y guion_video.md.  Uso: uv run --with python-pptx python PF/presentacion/construir_presentacion.py"""
import json
from pathlib import Path
import pandas as pd, numpy as np
from pptx import Presentation
from pptx.util import Inches as I, Pt
from pptx.dml.color import RGBColor
from pptx.chart.data import CategoryChartData, XyChartData
from pptx.enum.chart import XL_CHART_TYPE as X, XL_LEGEND_POSITION as LP, XL_LABEL_POSITION as LB, XL_MARKER_STYLE as MK
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN as A, MSO_ANCHOR as V
from pptx.enum.dml import MSO_LINE
D=Path(__file__).resolve().parent; R=D.parent/'resultados'
j=lambda n: json.load(open(R/n)); m=j('metricas.json'); be=j('metricas_beto.json'); lo=j('metricas_lora.json')
B1=m['B1']; BE=be['promedio_semillas']; LO=lo['promedio_semillas']; EV=m['clases_evaluables']
sem=len(be['semillas_completas']); f=lambda x,d=2:f'{x:.{d}f}'.replace('.',',')
lat=lambda q:round(list(q['latencia_p95_ms'].values())[0])
h=lambda s:RGBColor.from_string(s); TI,SU,AZ,GR,NA,LI,FO='1C2530','5B6673','2267B8','A9B2BD','C65A11','DFE4EA','F3F6F9'
P=Presentation(); P.slide_width,P.slide_height=I(13.333),I(7.5); guion=[]
def txt(s,t,x,y,w,hh,z=18,c=TI,b=False,al=A.LEFT,an=V.TOP):
    q=s.shapes.add_textbox(I(x),I(y),I(w),I(hh)).text_frame; q.word_wrap=True; q.vertical_anchor=an
    q.margin_left=q.margin_right=q.margin_top=q.margin_bottom=0
    for i,l in enumerate(t if isinstance(t,list) else [t]):
        p=q.paragraphs[0] if i==0 else q.add_paragraph(); p.alignment=al; p.space_after=Pt(8 if isinstance(t,list) else 0)
        for k,(u,bb) in enumerate(l if isinstance(l,list) else [(l,b)]):
            r=p.add_run(); r.text=u; r.font.size=Pt(z); r.font.bold=bb; r.font.color.rgb=h(c); r.font.name='Arial'
def lam(tit,quien,seg,voz,lay=5):
    s=P.slides.add_slide(P.slide_layouts[5]); t=s.shapes.title; t.left,t.top,t.width,t.height=I(.7),I(.5),I(11.9),I(1.15)
    t.text_frame.word_wrap=True; t.text_frame.vertical_anchor=V.TOP; t.text_frame.margin_left=0; t.text=tit; p=t.text_frame.paragraphs[0]; p.alignment=A.LEFT
    for r in p.runs: r.font.size=Pt(30); r.font.bold=True; r.font.name='Arial'; r.font.color.rgb=h(TI)
    seg=5*round((len(voz.split())/125*60+(25 if '[' in voz else 5))/5); s.notes_slide.notes_text_frame.text=voz; guion.append((tit,quien,seg,voz))
    if len(guion)>1: txt(s,str(len(guion)),12.1,6.98,.6,.3,12,SU,al=A.RIGHT)
    return s
def fuente(s,t): txt(s,t,.7,6.95,11,.35,12,SU)
def caja(s,x,y,w,hh,t,fill=FO,c=TI,z=18,b=True):
    q=s.shapes.add_shape(MSO_SHAPE.RECTANGLE,I(x),I(y),I(w),I(hh)); q.fill.solid(); q.fill.fore_color.rgb=h(fill); q.line.fill.background(); q.shadow.inherit=False; q._element.remove(q._element.find('{http://schemas.openxmlformats.org/presentationml/2006/main}style'))
    tf=q.text_frame; tf.word_wrap=True; tf.vertical_anchor=V.MIDDLE; tf.text=t
    for p in tf.paragraphs:
        p.alignment=A.CENTER
        for r in p.runs: r.font.size=Pt(z); r.font.bold=b; r.font.color.rgb=h(c); r.font.name='Arial'
def flecha(s,x1,y1,x2,y2):
    c=s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,I(x1),I(y1),I(x2),I(y2)); c.line.color.rgb=h(SU); c.line.width=Pt(2)
    ln=c.line._get_or_add_ln(); ln.append(ln.makeelement('{http://schemas.openxmlformats.org/drawingml/2006/main}tailEnd',{'type':'triangle'}))
def graf(s,tipo,cd,x,y,w,hh,col,leg=False,maxv=None,fmt='0.00',et=True,z=16,gap=50):
    c=s.shapes.add_chart(tipo,I(x),I(y),I(w),I(hh),cd).chart; c.font.size=Pt(z); c.font.name='Arial'; c.font.color.rgb=h(TI); c.has_title=False
    c.has_legend=leg
    if leg: c.legend.position=LP.TOP; c.legend.include_in_layout=False
    va=c.value_axis; va.minimum_scale=0; va.has_major_gridlines=not et; va.visible=not et
    if maxv: va.maximum_scale=maxv
    c.category_axis.format.line.color.rgb=h(LI); c.category_axis.major_tick_mark=-4142
    pl=c.plots[0]
    if hasattr(pl,'gap_width') and tipo!=X.LINE: pl.gap_width=gap
    for q,k in zip(pl.series,col): q.format.fill.solid(); q.format.fill.fore_color.rgb=h(k)
    if et: pl.has_data_labels=True; dl=pl.data_labels; dl.number_format=fmt; dl.number_format_is_linked=False; dl.position=LB.OUTSIDE_END; dl.font.size=Pt(z); dl.font.bold=True
    return c
def tabla(s,filas,x,y,an,alto,z=17,res=None):
    t=s.shapes.add_table(len(filas),len(filas[0]),I(x),I(y),I(sum(an)),I(alto*len(filas))).table
    tp=t._tbl.tblPr; tp.set('bandRow','0'); tp.set('firstRow','1')
    for k,a in enumerate(an): t.columns[k].width=I(a)
    for i,fi in enumerate(filas):
        for k,v in enumerate(fi):
            c=t.cell(i,k); c.text=v; c.vertical_anchor=V.MIDDLE; c.fill.solid(); c.fill.fore_color.rgb=h('E4EEF9' if i==res else 'FFFFFF' if i else FO)
            p=c.text_frame.paragraphs[0]; p.alignment=A.LEFT if k==0 else A.CENTER
            for r in p.runs: r.font.size=Pt(z); r.font.name='Arial'; r.font.bold=(i==0 or k==0); r.font.color.rgb=h(TI)

W,S,N,E='William','Sebastián','Noel','Edgar'
# 1
s=lam('¿Puede un modelo ordenar las PQRS de una alcaldía?',W,35,"Buenas tardes. Somos Sebastián, Noel, Edgar y William. Nuestro proyecto parte de una pregunta práctica: ¿puede un modelo de lenguaje ordenar las solicitudes que los ciudadanos envían a una alcaldía? Trabajamos con datos abiertos de Flandes, Tolima. Les adelantamos la respuesta: puede ayudar, pero no puede decidir solo. Y el modelo más complejo no resultó ser el más conveniente.")
t=s.shapes.title; t.top,t.height,t.width=I(2.0),I(1.8),I(10.5); t.text_frame.paragraphs[0].runs[0].font.size=Pt(46)
txt(s,'Clasificación automática en español con datos abiertos de Flandes, Tolima',.7,4.0,10.5,.6,22,SU)
txt(s,['Juan Sebastián Bravo Espejo  ·  William Alejandro Moncada Cifuentes','Noel Eduardo Pérez Barrios  ·  Edgar Julián Méndez Ortegón','Modelos de lenguaje de gran escala  ·  Universidad de La Sabana  ·  Diciembre de 2026'],.7,5.45,11.5,1.4,16)
# 2
s=lam('Hoy una persona lee cada solicitud y decide de qué tipo es',W,70,"Cuando alguien escribe a la alcaldía, una persona lee el texto y elige una etiqueta: petición, queja, reclamo, denuncia o solicitud de información. De esa etiqueta depende el camino que sigue el caso. En los datos públicos hay 4.643 solicitudes entre 2018 y 2023, y 952 seguían abiertas. Lo que proponemos no responde al ciudadano ni reemplaza al funcionario. El modelo lee el texto, propone un tipo y dice qué tan seguro está. Si la confianza es suficiente, lo asigna. Si no, el caso pasa a una persona.")
caja(s,.7,2.75,2.6,1.2,'Texto del ciudadano'); flecha(s,3.35,3.35,4.15,3.35); caja(s,4.2,2.75,2.6,1.2,'El modelo propone tipo y confianza','E4EEF9')
flecha(s,6.85,3.15,8.15,2.5); flecha(s,6.85,3.55,8.15,4.2); caja(s,8.2,1.95,4.4,1.1,'Confianza alta: asigna el tipo',AZ,'FFFFFF'); caja(s,8.2,3.65,4.4,1.1,'Confianza baja: decide una persona','FDF1DC')
for k,(a,b) in enumerate([('4.643','solicitudes publicadas, 2018 a 2023'),('952','seguían abiertas (20,5 %)'),('8','tipos de solicitud')]): txt(s,a,.7+k*4.1,5.2,3.8,.75,40,AZ,True); txt(s,b,.7+k*4.1,5.98,3.8,.5,17,SU)
fuente(s,'Fuente: Alcaldía de Flandes, datos.gov.co, gb9w-jt96.')
# 3
s=lam('Más de la mitad de los casos son peticiones',N,75,"No usamos las 4.643 solicitudes. En el chat y la encuesta casi todo está marcado como sugerencia, así que un modelo aprendería a reconocer el canal y no la intención. Nos quedamos con el formulario formal: 1.412 casos, que son 1.353 al quitar textos repetidos. Aquí aparece la primera dificultad. Hay 788 peticiones y solo 21 denuncias. Si un programa respondiera siempre petición, acertaría el 58 por ciento de las veces sin entender nada. Por eso no medimos solo el acierto: usamos macro-F1, que le da el mismo peso a cada tipo. Evaluamos cinco tipos; los otros tres tienen menos de 20 casos.")
cd=CategoryChartData(); cd.categories=EV[::-1]; cd.add_series('Casos',[B1['por_clase'][k]['n'] for k in EV][::-1]); graf(s,X.BAR_CLUSTERED,cd,.5,1.7,7.6,5.0,[AZ],fmt='0',z=18)
txt(s,[[('4.643',True),(' solicitudes publicadas',False)],[('1.412',True),(' del formulario formal',False)],[('1.353',True),(' sin textos repetidos',False)]],8.7,2.1,4,1.8,20)
txt(s,'Responder siempre «Petición» acierta el 58 %, pero su macro-F1 es de apenas 0,15.',8.7,4.3,3.9,1.7,20,AZ,True)
fuente(s,'Otros tres tipos suman 31 casos: entran al entrenamiento, pero no al macro-F1.')
# 4
s=lam('Una técnica clásica contra dos modelos de lenguaje',S,85,"Comparamos tres caminos. El primero, TF-IDF, es la técnica clásica: cuenta palabras y fragmentos, y aprende cuáles son típicos de cada tipo. El segundo es BETO, un modelo de lenguaje ya entrenado en español que ajustamos completo, con cerca de 110 millones de parámetros. El tercero es LoRA: congela BETO y entrena unas piezas pequeñas, menos del uno por ciento del total. Para que la comparación sea justa, todos usan los mismos casos. Dividimos los datos en cinco partes; entrenamos con cuatro, evaluamos con la quinta y rotamos. Así, cada predicción sale de un modelo que nunca vio ese caso. Además, fijamos la configuración antes de mirar los resultados.")
tabla(s,[['Modelo','Cómo trabaja','Qué se entrena'],['TF-IDF','Pesa palabras y fragmentos','Una regresión logística'],['BETO','Lee la frase completa en español','110 millones de parámetros'],['LoRA sobre BETO','Agrega piezas pequeñas a BETO',f"{f(lo['porcentaje_entrenable'],1)} % de los parámetros"]],.7,1.8,[3.1,4.7,4.1],.68,18)
for k in range(5): caja(s,.7+k*1.05,5.2,.98,.7,'Evalúa' if k==2 else 'Entrena',AZ if k==2 else FO,'FFFFFF' if k==2 else TI,13)
txt(s,'Cinco divisiones que rotan. Cada caso se evalúa con un modelo que no lo vio al entrenar.',6.5,5.2,6,.9,19)
# 5
s=lam('BETO empata con TF-IDF y ningún modelo llega a la meta',S,85,f"Este es el resultado central. TF-IDF obtiene 0,43. BETO obtiene 0,44. LoRA, 0,40. La meta que nos pusimos era 0,70, y ninguno se acerca. ¿BETO es mejor que TF-IDF? No lo podemos afirmar: la diferencia es de tres milésimas, y el intervalo va de menos 0,04 a más 0,05. Es un empate. Esperábamos una mejora de al menos 0,08, así que esa hipótesis no se cumplió. Una aclaración: BETO y LoRA se entrenaron con una sola semilla de las tres previstas. Es un resultado parcial.")
cd=CategoryChartData(); cd.categories=['Responder siempre «Petición»','TF-IDF','BETO','LoRA sobre BETO','Meta del proyecto']; cd.add_series('Macro-F1',[m['B0']['macro_f1'],B1['macro_f1'],BE['macro_f1'],LO['macro_f1'],.7])
c=graf(s,X.COLUMN_CLUSTERED,cd,.5,1.7,8.1,5.0,[GR],maxv=.8,z=16,gap=45)
for i,k in enumerate([GR,AZ,AZ,AZ]): pt=c.plots[0].series[0].points[i]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb=h(k)
pt=c.plots[0].series[0].points[4]; pt.format.fill.background(); pt.format.line.color.rgb=h(SU); pt.format.line.dash_style=MSO_LINE.DASH; pt.format.line.width=Pt(2)
rg=lambda q:f"{f(q['ic95'][0])} a {f(q['ic95'][1])}"; dv=BE['diferencia_vs_B1']
txt(s,'Intervalos del 95 %',9.0,2.0,3.8,.4,18,SU); txt(s,[f'TF-IDF: {rg(B1)}',f'BETO: {rg(BE)}',f'LoRA: {rg(LO)}'],9.0,2.45,3.8,1.4,19)
txt(s,f"BETO menos TF-IDF: +{f(dv['macro_f1'],3)}, con un intervalo de −{f(-dv['ic95'][0])} a +{f(dv['ic95'][1])}. Es un empate.",9.0,4.3,3.7,1.7,20,AZ,True)
fuente(s,'Macro-F1 sobre cinco tipos, 1.353 casos. '+('BETO y LoRA: una semilla de tres.' if sem==1 else f'BETO y LoRA: promedio de {sem} semillas.'))
# 6
s=lam('Reclamos, quejas y denuncias son lo más difícil',N,70,"Si miramos cada tipo por separado, el patrón es el mismo en los tres modelos. Las peticiones salen mejor, con 0,68 en TF-IDF. Reclamos y quejas quedan cerca de 0,35. En denuncia parece que BETO gana, 0,34 contra 0,26, pero son solo 21 casos y los intervalos son muy amplios: no alcanza para concluir. Además, los tipos se parecen. Entre petición y solicitud de información ocurre el 41 por ciento de los errores de TF-IDF. Tiene sentido: pedir un certificado y preguntar cómo obtenerlo se escriben casi igual.")
cd=CategoryChartData(); cd.categories=EV
for n,q in (('TF-IDF',B1),('BETO',BE),('LoRA sobre BETO',LO)): cd.add_series(n,[q['por_clase'][k]['f1'] for k in EV])
graf(s,X.COLUMN_CLUSTERED,cd,.5,1.6,12.3,4.5,[GR,AZ,NA],True,.8,z=15,gap=60)
txt(s,'El 41 % de los errores de TF-IDF ocurre entre «Petición» y «Solicitud de información».',.7,6.25,11.9,.5,19,AZ,True)
fuente(s,'F1 por tipo. Denuncia tiene 21 casos: la diferencia entre modelos no es concluyente.')
# 7
b=pd.read_csv(R/'predicciones_base.csv').set_index('id'); q0=pd.read_csv(R/'predicciones_beto.csv'); q0=q0[q0.semilla==42].set_index('id').loc[b.index]
def cob(c,p):
    o=np.argsort(-c.values,kind='stable'); a=(p==b.tipo).values[o]; return [a[:round(g*len(a))].mean() for g in G]
G=[.1,.2,.3,.4,.5,.6,.7,.8,.9,1]; ct,cb=cob(b.b1_confianza,b.b1),cob(q0.confianza,q0.pred)
s=lam('TF-IDF sabe mejor cuándo conviene pedir ayuda',N,75,f"Como ninguno acierta siempre, importa otra pregunta: ¿el modelo sabe cuándo está seguro? Ordenamos los casos de mayor a menor confianza. Si TF-IDF asigna solo el 20 por ciento más seguro, acierta en el {ct[1]*100:.0f} por ciento. BETO, con el mismo volumen, acierta en el {cb[1]*100:.0f} por ciento. A medida que automatizamos más, los dos pierden acierto. Esto muestra el equilibrio real: podemos automatizar poco con más calidad, o mucho con más errores. No hay un punto mágico; es una decisión de la alcaldía.")
cd=CategoryChartData(); cd.categories=[f'{g*100:.0f} %' for g in G]; cd.add_series('TF-IDF',ct); cd.add_series('BETO',cb)
c=graf(s,X.LINE,cd,.5,1.9,8.2,4.7,[AZ,NA],True,et=False,z=15); c.value_axis.minimum_scale=.4; c.value_axis.maximum_scale=.9; c.value_axis.major_unit=.1; c.value_axis.tick_labels.number_format='0 %'; c.value_axis.tick_labels.number_format_is_linked=False; c.value_axis.major_gridlines.format.line.color.rgb=h(LI); c.value_axis.format.line.fill.background()
for q,k in zip(c.plots[0].series,(AZ,NA)): q.smooth=False; q.format.line.color.rgb=h(k); q.format.line.width=Pt(3); q.marker.style=MK.CIRCLE; q.marker.size=7; q.marker.format.fill.solid(); q.marker.format.fill.fore_color.rgb=h(k); q.marker.format.line.color.rgb=h(k)
txt(s,'Acierto según la parte de casos que se asigna sin revisión',.7,1.55,8,.4,16,SU)
txt(s,'Si se automatiza el 20 % más seguro:',9.2,2.3,3.5,.8,19); txt(s,f'{ct[1]*100:.0f} %',9.2,3.2,3,.8,44,AZ,True); txt(s,'acierta TF-IDF',9.2,3.95,3,.4,18); txt(s,f'{cb[1]*100:.0f} %',9.2,4.65,3,.8,44,NA,True); txt(s,'acierta BETO',9.2,5.4,3,.4,18)
fuente(s,'Casos ordenados por confianza. Predicciones fuera de pliegue; BETO con la semilla 42.')
# 8, 9
s=lam('Demo: un acierto que se asigna solo',E,80,"Ahora lo vemos funcionando. [Abrir el dashboard y presionar «Copia de un documento»]. Este texto lo escribimos nosotros; no es de un ciudadano real. Pregunta qué documentos se necesitan para un certificado de residencia. El modelo responde solicitud de información, con 75 por ciento de confianza. Supera el umbral del 50, así que se asigna solo. Abajo se ven en azul las palabras que más pesaron. Todo corre en el navegador: el texto no sale del computador. [Mover el umbral]. Con 50 por ciento se asigna solo el 15 por ciento de los casos, con 77 por ciento de acierto.")
s.shapes.add_picture(str(D/'img/acierto.png'),I(1.9),I(1.5),width=I(9.5)); s.shapes[-1].crop_top=.0; fuente(s,'Dashboard con TF-IDF. Ejemplo redactado por el equipo, no es un caso real.')
def recorta(s,arch,y=1.45):
    pic=s.shapes[-2]; pic.crop_top=.335; pic.crop_bottom=.04; pic.crop_left=pic.crop_right=.035; pic.left=I(.7); pic.top=I(y+.15); pic.width=I(11.9); pic.height=int(I(11.9)*(660*.625)/(1320*.93))
recorta(s,''); txt(s,'Con el umbral en 50 %, asigna solo el 15 % de los casos y acierta en el 77 % de ellos.',.7,5.95,11.9,.6,20,AZ,True)
s=lam('Demo: un error que pasa a revisión humana',E,70,"Ahora un fallo. [Presionar «Obra sin permiso»]. El texto dice que un vecino construye sin licencia. Para nosotros es una denuncia; de hecho, empieza con la palabra denuncio. El modelo dice queja. Se equivoca. Pero miren la confianza: 24 por ciento. Está por debajo del umbral y el caso pasa a una persona. Eso es lo que buscamos: no un sistema que nunca falle, sino uno que avise cuando no está seguro. Ojo, esto no siempre ocurre: también hay errores con confianza alta, y por eso el umbral no elimina el riesgo.")
s.shapes.add_picture(str(D/'img/fallo.png'),I(1.9),I(1.5),width=I(9.5)); fuente(s,'Tipo esperado: Denuncia. Ejemplo redactado por el equipo, no es un caso real.'); recorta(s,''); txt(s,'El umbral reduce el riesgo, pero no lo elimina: también hay errores con confianza alta.',.7,5.95,11.9,.6,20,AZ,True)
# 10
lb=pd.read_csv(R/'predicciones_lora.csv'); lb=lb[lb.semilla==42].set_index('id').loc[b.index]
nin=((b.b1!=b.tipo)&(q0.pred!=b.tipo)&(lb.pred!=b.tipo)).sum(); tres=((b.b1==q0.pred)&(q0.pred==lb.pred)&(b.b1!=b.tipo)).sum()
s=lam('Las etiquetas podrían estar limitando a los modelos',E,80,f"¿Por qué se quedan todos cerca del mismo valor? Tenemos una sospecha: las etiquetas. Encontramos 6 textos idénticos, salvo detalles de escritura, con etiquetas distintas. De 61 parejas de textos casi iguales, 11 tienen tipos diferentes. Y hay {nin} casos, uno de cada cuatro, que ningún modelo acierta. En {tres} de ellos los tres modelos coinciden entre sí y contradicen la etiqueta. Eso no demuestra que la etiqueta esté mal; los tres modelos también pueden equivocarse igual. Para saberlo, dos personas deben etiquetar los mismos 100 casos y medir cuánto coinciden. Es nuestro siguiente paso.")
for k,(a,bb) in enumerate([('11 de 61','parejas de textos casi iguales tienen tipos distintos'),(str(nin),'casos no los acierta ningún modelo: uno de cada cuatro'),(str(tres),'veces los tres modelos coinciden entre sí y contradicen la etiqueta')]): txt(s,a,.7+k*4.15,2.1,3.8,.9,46,AZ,True); txt(s,bb,.7+k*4.15,3.1,3.6,1.3,20)
caja(s,.7,5.0,11.9,1.1,'Es una hipótesis, no una conclusión. Falta medir si dos personas coinciden.','FDF1DC',z=20)
# 11
s=lam('Recomendamos empezar con TF-IDF y revisión humana',W,80,f"¿Qué recomendamos? Empezar con TF-IDF. Rinde igual que BETO, responde en unos 3 milisegundos frente a {lat(be)} en el mismo computador, no necesita tarjeta gráfica y su confianza ordena mejor los casos. El anteproyecto ya lo decía: si BETO no supera a la línea base, se recomienda la línea base. Eso no significa que los modelos de lenguaje no sirvan. Significa que, con 1.353 ejemplos y estas etiquetas, la complejidad no se paga. Y ningún modelo está listo para operar sin supervisión: lo usaríamos como sugerencia, en un piloto.")
tabla(s,[['','TF-IDF','BETO','LoRA sobre BETO'],['Macro-F1',f(B1['macro_f1']),f(BE['macro_f1']),f(LO['macro_f1'])],['Acierto total']+[f"{q['exactitud']*100:.0f} %" for q in (B1,BE,LO)],['Tiempo por solicitud (p95)',f"{m['latencia_p95_ms_mac']:.0f} ms",f'{lat(be)} ms',f'{lat(lo)} ms'],['Parámetros de BETO que entrena','No usa BETO','Todos',f"{f(lo['porcentaje_entrenable'],1)} %"]],.7,1.85,[4.4,2.4,2.4,2.7],.66,18)
txt(s,'Rinde igual que BETO, es más rápido y ordena mejor sus dudas. Ninguno está listo para operar sin supervisión.',.7,5.6,11.9,1,21,AZ,True)
fuente(s,'Tiempos medidos en un Mac M4; son indicativos.')
# 12
s=lam('Lo que aprendimos y lo que falta',S,75,"Para cerrar. Aprendimos que una buena línea base cambia la conclusión: sin TF-IDF, habríamos presentado a BETO como un logro. Aprendimos que el acierto total engaña cuando un tipo domina. Y que la confianza sirve para repartir el trabajo entre el modelo y las personas. Todavía falta: repetir BETO y LoRA con las otras dos semillas, probar un modelo grande con ejemplos, revisar a mano los errores de mayor confianza y medir el acuerdo entre personas. Con lo que tenemos hoy, la mejora más prometedora parece estar en las etiquetas, no en un modelo más grande. Gracias.")
txt(s,'Aprendimos',.7,1.9,5.5,.5,22,AZ,True); txt(s,['Una buena línea base puede cambiar la conclusión.','El acierto total engaña cuando un tipo domina.','La confianza ayuda a repartir el trabajo entre el modelo y las personas.'],.7,2.6,5.3,3.4,21)
txt(s,'Falta',7.0,1.9,5.5,.5,22,AZ,True); txt(s,(['Repetir BETO y LoRA con dos semillas más.'] if sem==1 else [])+['Probar un modelo grande con ejemplos.','Revisar a mano los errores de mayor confianza.','Medir el acuerdo entre dos personas en 100 casos.'],7.0,2.6,5.6,3.4,21)
P.core_properties.title='Clasificación automática de PQRS ciudadanas'; P.core_properties.author='Equipo PQRS Flandes'; P.save(D/'PQRS_Flandes_presentacion.pptx')
tot=sum(g[2] for g in guion); t=0; L=[f'# Guion del video\n\nDuración prevista: {tot//60} min {tot%60} s. Máximo permitido: 15 min.\n\nEl reparto de voces es una propuesta. Entre corchetes van las acciones en pantalla.\n']
for i,(a,q,z,v) in enumerate(guion,1): L.append(f'## {i}. {a}\n\n**{q}** · {t//60}:{t%60:02d} a {(t+z)//60}:{(t+z)%60:02d}\n\n{v}\n'); t+=z; print(i,q,z,'s',len(v.split()),'pal',round(len(v.split())/z*60),'ppm')
(D/'guion_video.md').write_text('\n'.join(L)); print('total',tot, {n:sum(g[2] for g in guion if g[1]==n) for n in (W,S,N,E)}, nin,tres,ct[1],cb[1])
