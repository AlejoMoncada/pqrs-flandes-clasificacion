# Hoja de cifras del proyecto

Generada por `hoja_de_cifras.py` a partir de `resultados/`. **No se edita a mano.** Sirve para que el informe, la presentación y el video digan lo mismo.

Regla del equipo: toda cifra del informe debe estar aquí o en un notebook ejecutado. Si falta una, se calcula; no se estima.

## 1. Datos

| Dato | Valor | Notebook |
|---|---|---|
| Registros en el conjunto abierto (datos.gov.co, `gb9w-jt96`, Alcaldía de Flandes, Tolima) | 4.643 | 01 |
| Registros del formulario formal | 1.412 | 01 |
| Sin textos repetidos (los que se usan) | 1.353 | 01 |
| Tipos evaluables | 5 (Petición, Solicitud de información, Reclamo, Queja, Denuncia) | 01 |
| Cartas en esos cinco tipos | 1.322 | 01 |

## 2. Protocolo (igual para todos los modelos)

- Validación cruzada estratificada de 5 grupos sobre las 1.353 cartas; los grupos se guardan en `resultados/particiones.csv` y todos los modelos usan los mismos.
- Los textos repetidos se quitan **antes** de repartir, para que una carta no quede a la vez en estudio y en examen.
- Cada modelo se ajusta solo con los cuatro grupos de estudio. El vocabulario de TF-IDF también.
- Medida principal: macro-F1 sobre los cinco tipos evaluables (cada tipo pesa lo mismo).
- Intervalos del 95 % por remuestreo estratificado con 1.000 repeticiones. La diferencia entre dos modelos se calcula sobre las mismas cartas (comparación pareada).
- BETO y LoRA: semillas 42, 7 y 2026, y se reporta el promedio. No se elige la mejor.
- Modelos generativos: sin entrenar, a 4 bits, con 15 ejemplos (3 por tipo) tomados de los grupos de estudio; responden con una letra y se toma la de mayor probabilidad.

## 3. Resultados

| Modelo | Macro-F1 | IC 95 % | Exactitud | Diferencia con TF-IDF (IC 95 %) | Lectura | Notebook |
|---|---|---|---|---|---|---|
| Clase mayoritaria (B0) | 0,147 | — | 0,582 | — | — | 01 |
| **TF-IDF + regresión logística (B1, línea base)** | **0,432** | [0,383; 0,483] | 0,569 | referencia | — | 01 |
| BETO, ajuste completo | 0,405 | [0,367; 0,442] | 0,526 | −0,028 [−0,068; 0,013] | empate | 02 (3 semillas) |
| BETO con LoRA | 0,385 | [0,353; 0,417] | 0,505 | −0,047 [−0,086; −0,007] | por debajo | 02 (3 semillas) |
| Qwen 2.5 7B, 15 ejemplos | 0,348 | [0,311; 0,384] | 0,426 | −0,085 [−0,136; −0,031] | por debajo | 03 (1 corrida) |
| Gemma 4 12B, 15 ejemplos | 0,451 | [0,416; 0,487] | 0,494 | +0,019 [−0,036; 0,077] | empate | 04 (1 corrida) |
| Ministral 3 8B, 15 ejemplos (exploratorio) | 0,447 | [0,408; 0,485] | 0,510 | +0,015 [−0,044; 0,079] | empate | 06 (1 corrida) |
| K2 Horizon 7B, 15 ejemplos (exploratorio) | 0,371 | [0,340; 0,404] | 0,441 | −0,062 [−0,118; −0,004] | por debajo | 06 (1 corrida) |
| Nanbeige 4.3 3B, 15 ejemplos (exploratorio) | 0,290 | [0,242; 0,334] | 0,248 | −0,143 [−0,195; −0,086] | por debajo | 06 (1 corrida) |

«Empate» significa que el intervalo de la diferencia incluye el cero. Los tres modelos del notebook 06 son una corrida exploratoria hecha después de conocer los primeros resultados: se reportan, pero no cambian la conclusión.

Otros datos medidos:

- BETO: 109.857.032 parámetros, todos entrenables. LoRA entrena el 0,81 % (891.656).
- Desviación entre semillas del macro-F1: BETO 0,027; LoRA 0,015.
- Hipótesis inicial: BETO superaría a TF-IDF por al menos 0,08 y llegaría a 0,70. **No se cumplió.**

## 4. Análisis de errores (notebook 07)

Alcance: 1.322 cartas de los cinco tipos, seis modelos. BETO y LoRA entran con la semilla 42, por eso su macro-F1 aquí difiere del promedio de la tabla anterior.

| Modelo | Macro-F1 (una corrida) | Peticiones acertadas (de 788) | Peticiones llamadas «solicitud» | Denuncias encontradas (de 21) | Error más frecuente |
|---|---|---|---|---|---|
| TF-IDF | 0,432 | 500 | 147 | 4 | Petición → Solicitud de información (147) |
| BETO | 0,436 | 467 | 186 | 6 | Petición → Solicitud de información (186) |
| LoRA | 0,402 | 428 | 166 | 8 | Petición → Solicitud de información (166) |
| Qwen 2.5 | 0,348 | 330 | 279 | 10 | Petición → Solicitud de información (279) |
| Gemma 4 | 0,451 | 341 | 332 | 15 | Petición → Solicitud de información (332) |
| Ministral 3 | 0,447 | 404 | 201 | 13 | Petición → Solicitud de información (201) |

- TF-IDF y Gemma 4: aciertan las dos 454 cartas; solo TF-IDF 311; solo Gemma 4 215; ninguna 342. Al menos una de las dos acierta en el 74,1 % (cota que no se alcanza en la práctica; mide cuánto se complementan).
- Ningún modelo acierta 167 cartas (12,6 %). Todos aciertan 200.
- En 59 de esas 167, los seis dan la misma respuesta equivocada. Las más comunes: Petición → Solicitud de información: 36; Solicitud de información → Petición: 8; Petición → Reclamo: 4; Reclamo → Queja: 3.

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
