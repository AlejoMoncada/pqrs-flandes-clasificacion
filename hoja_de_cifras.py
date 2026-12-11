"""Arma HOJA_DE_CIFRAS.md con las cifras medidas, para escribir el informe y la presentación sin copiar números a mano.

Uso: python hoja_de_cifras.py   (desde la carpeta PF). Todo sale de resultados/*.json; si cambia un resultado, se vuelve a generar.
"""
import json
from pathlib import Path

R = Path(__file__).resolve().parent/'resultados'; lee = lambda n: json.loads((R/n).read_text())
n3 = lambda v: f'{v:.3f}'.replace('.', ','); ic = lambda p: f'[{n3(p[0])}; {n3(p[1])}]'; s3 = lambda v: f'{v:+.3f}'.replace('.', ',').replace('-', '−')
base = lee('metricas.json'); C = base['conteos']; B1 = base['B1']; E = lee('analisis_errores.json')
MODELOS = [('BETO, ajuste completo', 'metricas_beto.json', '02', '3 semillas'), ('BETO con LoRA', 'metricas_lora.json', '02', '3 semillas'),
           ('Qwen 2.5 7B, 15 ejemplos', 'metricas_fewshot.json', '03', '1 corrida'), ('Gemma 4 12B, 15 ejemplos', 'metricas_fewshot_gemma.json', '04', '1 corrida'),
           ('Ministral 3 8B, 15 ejemplos (exploratorio)', 'metricas_fewshot_ministral8b.json', '06', '1 corrida'),
           ('K2 Horizon 7B, 15 ejemplos (exploratorio)', 'metricas_fewshot_k2h7b.json', '06', '1 corrida'), ('Nanbeige 4.3 3B, 15 ejemplos (exploratorio)', 'metricas_fewshot_nanbeige3b.json', '06', '1 corrida')]
filas = [f'| Clase mayoritaria (B0) | {n3(base["B0"]["macro_f1"])} | — | {n3(base["B0"]["exactitud"])} | — | — | 01 |',
         f'| **TF-IDF + regresión logística (B1, línea base)** | **{n3(B1["macro_f1"])}** | {ic(B1["ic95"])} | {n3(B1["exactitud"])} | referencia | — | 01 |']
for nombre, f, nb, corridas in MODELOS:
    p = lee(f)['promedio_semillas']; d = p['diferencia_vs_B1']; lo, hi = d['ic95']
    veredicto = 'empate' if lo < 0 < hi else ('por debajo' if hi < 0 else 'por encima')
    filas.append(f'| {nombre} | {n3(p["macro_f1"])} | {ic(p["ic95"])} | {n3(p["exactitud"])} | {s3(d["macro_f1"])} {ic([lo, hi]).replace("-", "−")} | {veredicto} | {nb} ({corridas}) |')
be, lo_ = lee('metricas_beto.json'), lee('metricas_lora.json'); r = E['resumen']; tg = E['tfidf_vs_gemma']; mil = lambda v: f'{v:,}'.replace(',', '.')
errores = '\n'.join(f'| {m} | {n3(E["macro_f1"][m])} | {int(r[m]["peticiones_acertadas"])} | {int(r[m]["peticiones_llamadas_solicitud"])} | {int(r[m]["denuncias_encontradas"])} | {E["error_mas_frecuente"][m]} |' for m in E['modelos'])
pares = '; '.join(f'{k}: {v}' for k, v in list(E['pares_misma_respuesta'].items())[:4])

texto = f'''# Hoja de cifras del proyecto

Generada por `hoja_de_cifras.py` a partir de `resultados/`. **No se edita a mano.** Sirve para que el informe, la presentación y el video digan lo mismo.

Regla del equipo: toda cifra del informe debe estar aquí o en un notebook ejecutado. Si falta una, se calcula; no se estima.

## 1. Datos

| Dato | Valor | Notebook |
|---|---|---|
| Registros en el conjunto abierto (datos.gov.co, `gb9w-jt96`, Alcaldía de Flandes, Tolima) | {mil(C["filas"])} | 01 |
| Registros del formulario formal | {mil(C["canal_formal"])} | 01 |
| Sin textos repetidos (los que se usan) | {mil(C["sin_duplicados"])} | 01 |
| Tipos evaluables | {C["clases_evaluables"]} (Petición, Solicitud de información, Reclamo, Queja, Denuncia) | 01 |
| Cartas en esos cinco tipos | {mil(C["casos_clases_evaluables"])} | 01 |

## 2. Protocolo (igual para todos los modelos)

- Validación cruzada estratificada de 5 grupos sobre las {mil(C["sin_duplicados"])} cartas; los grupos se guardan en `resultados/particiones.csv` y todos los modelos usan los mismos.
- Los textos repetidos se quitan **antes** de repartir, para que una carta no quede a la vez en estudio y en examen.
- Cada modelo se ajusta solo con los cuatro grupos de estudio. El vocabulario de TF-IDF también.
- Medida principal: macro-F1 sobre los cinco tipos evaluables (cada tipo pesa lo mismo).
- Intervalos del 95 % por remuestreo estratificado con 1.000 repeticiones. La diferencia entre dos modelos se calcula sobre las mismas cartas (comparación pareada).
- BETO y LoRA: semillas 42, 7 y 2026, y se reporta el promedio. No se elige la mejor.
- Modelos generativos: sin entrenar, a 4 bits, con 15 ejemplos (3 por tipo) tomados de los grupos de estudio; responden con una letra y se toma la de mayor probabilidad.

## 3. Resultados

| Modelo | Macro-F1 | IC 95 % | Exactitud | Diferencia con TF-IDF (IC 95 %) | Lectura | Notebook |
|---|---|---|---|---|---|---|
{chr(10).join(filas)}

«Empate» significa que el intervalo de la diferencia incluye el cero. Los tres modelos del notebook 06 son una corrida exploratoria hecha después de conocer los primeros resultados: se reportan, pero no cambian la conclusión.

Otros datos medidos:

- BETO: {mil(be["parametros_totales"])} parámetros, todos entrenables. LoRA entrena el {str(round(lo_["porcentaje_entrenable"], 2)).replace(".", ",")} % ({mil(lo_["parametros_entrenables"])}).
- Desviación entre semillas del macro-F1: BETO {n3(be["desviacion_entre_semillas"])}; LoRA {n3(lo_["desviacion_entre_semillas"])}.
- Hipótesis inicial: BETO superaría a TF-IDF por al menos 0,08 y llegaría a 0,70. **No se cumplió.**

## 4. Análisis de errores (notebook 07)

Alcance: {mil(E["cartas"])} cartas de los cinco tipos, seis modelos. BETO y LoRA entran con la semilla 42, por eso su macro-F1 aquí difiere del promedio de la tabla anterior.

| Modelo | Macro-F1 (una corrida) | Peticiones acertadas (de 788) | Peticiones llamadas «solicitud» | Denuncias encontradas (de 21) | Error más frecuente |
|---|---|---|---|---|---|
{errores}

- TF-IDF y Gemma 4: aciertan las dos {tg["ambos"]} cartas; solo TF-IDF {tg["solo_tfidf"]}; solo Gemma 4 {tg["solo_gemma"]}; ninguna {tg["ninguno"]}. Al menos una de las dos acierta en el {str(round(100 * tg["alguno_acierta"], 1)).replace(".", ",")} % (cota que no se alcanza en la práctica; mide cuánto se complementan).
- Ningún modelo acierta {E["ninguno_acierta"]} cartas ({str(round(100 * E["ninguno_acierta"] / E["cartas"], 1)).replace(".", ",")} %). Todos aciertan {E["todos_aciertan"]}.
- En {E["misma_respuesta_equivocada"]} de esas {E["ninguno_acierta"]}, los seis dan la misma respuesta equivocada. Las más comunes: {pares}.

Figuras listas para usar, en `figuras/` (PNG y SVG, mismo estilo que el video): `01a_distribucion_de_tipos`, `02a_f1_por_tipo_tfidf`, `03a_matriz_de_confusion_tfidf`, `04a_diferencia_frente_a_tfidf`, `05a_fallan_distinto`, `05b_peticiones_llamadas_solicitud`, `05c_matrices_de_confusion`. Las que no terminan en letra son la versión anterior.

## 5. Qué se puede afirmar y qué no

**Medido:** las tablas de arriba.

**Interpretación (decirla como hipótesis):** que seis modelos distintos coincidan en la misma respuesta equivocada es compatible con etiquetas originales discutibles en la frontera «Petición»/«Solicitud de información». La prueba de acuerdo entre personas (`anotacion/`) es la que lo puede respaldar, y todavía no tiene resultados.

**Límites:** un solo municipio; 21 denuncias; etiquetas originales sin validar; los modelos generativos se probaron una sola vez; Ministral se midió en una tarjeta L4 y Gemma 4 en una T4, así que sus tiempos no son comparables.

**Siguiente experimento concreto:** combinar TF-IDF con un modelo generativo en los mismos cinco grupos y compararlo con el mismo remuestreo pareado; y volver a etiquetar con una guía escrita la frontera «Petición»/«Solicitud de información».

## 6. Para el informe (4 páginas, PDF)

| Sección que pide la rúbrica | Puntos | De dónde sale |
|---|---|---|
| Problema y estado del arte | 1,0 | Sección 1 de esta hoja y el notebook 01. Las referencias hay que buscarlas y comprobarlas una por una: no citar de memoria. |
| Dataset y método | 1,0 | Secciones 1 y 2 |
| Resultados (mismos casos, tablas, ejemplos de errores) | 1,5 | Secciones 3 y 4, figuras 04 y 05 |
| Discusión y límites, siguiente experimento | 1,0 | Sección 5 |
| Claridad y referencias | 0,5 | Las cifras deben coincidir con esta hoja |

No se puede copiar el texto de ninguna solicitud ciudadana en el informe: pueden traer datos personales. Los ejemplos del video y del dashboard son inventados y sí se pueden usar, diciendo que lo son.
'''
(Path(__file__).resolve().parent/'HOJA_DE_CIFRAS.md').write_text(texto); print(len(texto.splitlines()), 'líneas')
