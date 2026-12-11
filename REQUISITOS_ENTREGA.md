# Requisitos de la entrega final (LLM, Unidad 6)

Leído en Moodle el 11 de diciembre de 2026 y cruzado con la clase del 10 de diciembre (transcripción automática: las citas pueden tener errores menores).

**Cierre de todo: domingo 13 de diciembre de 2026, 23:59 (Bogotá).** A la fecha de lectura no hay nada entregado.

## 1. Qué pide Moodle

### Actividad 1. Código y reproducibilidad
Bloqueada hasta llenar la «Encuesta de percepción Asignatura virtual». Su guía y su rúbrica **no se han podido leer**. No suponer su contenido.

### Actividad 2. Informe técnico (10 % de la unidad, grupal)
- Entregable: artículo o informe de 4 páginas, en `.pdf`.
- Guía: «Redactar problema y estado del arte, dataset, método y baseline, protocolo de evaluación, resultados y discusión. Las conclusiones deben estar sustentadas en las mismas métricas, aciertos, errores y limitaciones observadas en el código.»
- Recomendaciones: «Distinguir resultados medidos de afirmaciones generales. Reportar límites y proponer un siguiente experimento concreto.»

| Criterio | Puntos | Nivel excelente |
|---|---|---|
| Problema y estado del arte | 1,0 | Define tarea, relevancia, alcance y antecedentes pertinentes |
| Dataset y método | 1,0 | Describe datos, preparación, baseline, solución y protocolo de evaluación |
| Resultados | 1,5 | Compara sobre los mismos casos con métricas, tablas y ejemplos de errores |
| Discusión y límites | 1,0 | Interpreta resultados, reconoce límites y propone un siguiente experimento |
| Claridad y referencias | 0,5 | Mantiene coherencia con el notebook, figuras legibles y referencias pertinentes |

### Actividad 3. Presentación y defensa (18 % de la unidad, grupal)
- Entregable: «PowerPoint (.pptx), demostración y defensa oral».
- Guía: «Presentar problema, datos, baseline, arquitectura/método, resultados, demo, límites y próximos pasos. Mostrar al menos un acierto y una falla. Todos los integrantes participan y responden preguntas sobre decisiones, métricas y evidencia.»
- Recomendaciones: «La demo complementa la evaluación, no la reemplaza. La presentación debe ser coherente con el notebook y el informe técnico.»

| Criterio | Puntos | Nivel excelente |
|---|---|---|
| Problema, arquitectura y metodología | 1,25 | Explica necesidad, datos, baseline, arquitectura y decisiones técnicas |
| Resultados y evidencia | 1,25 | Presenta métricas y comparación controlada, sin seleccionar solo casos favorables |
| Demostración, errores y límites | 1,0 | La demo es coherente y muestra aciertos, fallas, límites y próximos pasos |
| Claridad y síntesis | 0,75 | La presentación es clara, concreta y visualmente consistente con el informe |
| Defensa y dominio | 0,75 | Todos participan y sustentan decisiones y conclusiones con evidencia |

Niveles en ambas: Bueno, omisión menor; Necesita mejorar, falta una comprobación o explicación relevante; Deficiente, errores importantes; 0, no entrega.

Límites de subida (actividades 2 y 3): 250 MB por archivo, hasta 20 archivos, y aceptar la revisión antiplagio de StrikePlagiarism.

## 2. Qué dijo el profesor en clase (10 de diciembre)
- Se entregan cuatro cosas: paper, código, PowerPoint y video. Se puede comprimir todo: «es más fácil si lo comprimen todo».
- Video: 15 minutos; «no se pasen de los 20». Reemplaza la presentación en vivo para quienes no presentaron.
- Orden: problema muy bien explicado, objetivo, retos, dataset, método («explicar muy bien el método»), resultados y «un análisis de error un poco más profundo», que muestre debilidades y hacia dónde mejorar.
- Paper: las 4 páginas de la guía, en formato artículo: título, abstract, introducción, estado del arte, método, resultados, discusión y conclusiones.
- Código: no hace falta GitHub. Prefiere los notebooks ejecutados, «con las celdas de salida».
- Si el video no sube: enlace de Drive o YouTube abierto para cualquiera.
- Plazo: «el domingo medianoche máximo». Califica lunes y martes.
- Comentarios a otro grupo que aplican aquí: más contexto del dominio para quien lo ve por primera vez; dejar claro qué es baseline y qué es la solución propuesta; profundizar en los errores.

No dijo en qué actividad de Moodle va el ZIP.

**No mezclar con Big Data.** Ese otro curso pide video de 12 minutos, no acepta Drive y habla de Prefect. Nada de eso aplica aquí.

## 3. Brechas vistas el 11 de diciembre
1. **Informe PDF de 4 páginas:** no existe.
2. **Participación de todos:** las voces de Noel, Sebastián y Edgar siguen siendo una guía provisional, y la de Alejandro es clonada.
3. **PPTX desactualizado:** usa solo la semilla 42, dice «BETO empata» y no trae los modelos con ejemplos.
4. **Análisis de error:** hoy el video trata sobre todo contradicciones de etiquetas. Faltan confusiones por clase, ejemplos de acierto y falla, y la dirección de mejora.
5. **Método en el video:** falta el bloque técnico (sin fuga, comparación pareada, qué se entrenó en cada modelo).
6. **Contexto de dominio y siguiente experimento concreto:** reforzar.
7. **Notebooks:** 01, 02, 03, 04 y 06 tienen sus salidas guardadas (la última celda del 06 solo define cosas y no imprime). Falta decidir cuál de las dos versiones del 02 se entrega. El 05 no está.
8. **Acuerdo entre anotadores (escena 9c):** depende de las planillas. Si no se llenan, se quita o se declara pendiente; no se inventa.
9. **ZIP:** el video pesa 171 MB; el conjunto debe quedar por debajo de 250 MB, o el video va por enlace abierto.

## 4. Sin verificar
- Rúbrica de la Actividad 1.
- Si una sola entrega cubre a todo el grupo o cada integrante debe subirla.
