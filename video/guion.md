# Una carta y dos sellos

Guion del video del proyecto final. Máximo permitido: 15 minutos.

**Pregunta que guía todo:** llega una carta a la alcaldía, ¿quién decide de qué tipo es?
**Carta que se repite:** la obra sin licencia. Es inventada y aparece en las escenas 1, 4, 8 y 10.

| Estado | Escenas |
|---|---|
| Se pueden grabar ya | Todas, menos el párrafo 9c. Nuevas: la 11 (Sebastián) y la 12 (Noel) |
| Esperar los resultados | 9c (acuerdo entre personas) |

## Cómo grabar

1. Usar el celular en un cuarto pequeño, sin ventilador ni eco, a un palmo de la boca.
2. Hacer un archivo por escena: `escena-03-noel.m4a`.
3. Antes de cada párrafo, decir su código («tres a») y esperar dos segundos. Esos códigos se cortan después.
4. Si hay un error, esperar dos segundos y repetir el párrafo completo. No hace falta empezar de nuevo.
5. Hablar como si se lo contaran a un familiar. Se puede cambiar una palabra, pero no las cifras.

---

## Escena 1 · El sello equivocado — William (tinta)

**1a.** Alguien le escribe a la alcaldía. Denuncia que un vecino construye sin licencia y pide una visita.

**1b.** Un modelo lee la carta.

**1c.** Y le pone un sello: queja. Se equivocó.

**1d.** Pero miren su confianza: veinticuatro por ciento.

**1e.** Está dudando. Por eso no decide solo: la carta pasa a una persona.

**1f.** Esa carta la inventamos para este video. Las solicitudes reales con las que trabajamos son mil trescientas cincuenta y tres. ¿Quién decide de qué tipo es cada una?

## Escena 2 · La ventanilla — William (tinta)

*Se ve: la funcionaria frente a una fila de cartas; cada sello abre una puerta distinta.*

**2a.** Somos Sebastián, Noel, Edgar y Alejandro. Este es nuestro proyecto final de modelos de lenguaje, y trabajamos con datos abiertos de la Alcaldía de Flandes, en el Tolima.

**2b.** Hoy una persona lee cada solicitud y le asigna un tipo: petición, solicitud de información, queja, reclamo o denuncia. De ese sello depende el camino que sigue el caso.

**2c.** Nuestra pregunta es si un modelo puede proponer ese sello. No responde al ciudadano ni reemplaza a nadie. Lee, propone y dice qué tan seguro está.

## Escena 3 · Cinco pilas muy desiguales — Noel (tinta)

*Se ve: las 1.353 cartas del muro caen y forman cinco pilas con su altura real.*

**3a.** Los datos públicos traen cuatro mil seiscientos cuarenta y tres registros, de 2018 a 2023. Dejamos solo los del formulario formal y quitamos los textos repetidos. Quedaron mil trescientos cincuenta y tres.

**3b.** Al ordenarlos por tipo aparece el primer problema. Hay setecientas ochenta y ocho peticiones y apenas veintiuna denuncias.

**3c.** Un programa que siempre respondiera «petición» acertaría el cincuenta y ocho por ciento de las veces sin leer nada. Por eso usamos otra medida, el macro-F1: cada tipo vale lo mismo, tenga muchas cartas o pocas. Va de cero a uno.

## Escena 4 · Tres maneras de leer una carta — Sebastián (tinta)

*Se ve: la carta de la escena 1. Una lupa separa palabras; después la carta entra completa en BETO; luego BETO se congela y se le agregan piezas pequeñas.*

**4a.** Volvamos a la carta. El primer modelo se llama TF-IDF y no entiende frases: corta el texto en palabras y fragmentos, y aprende cuáles son típicos de cada tipo. En esta carta, la palabra que más lo empujó hacia «queja» fue «invadiendo».

**4b.** El segundo es BETO, un modelo de lenguaje que ya había leído muchísimo español. Mira cada palabra junto con las que la rodean. Lo ajustamos completo: casi ciento diez millones de parámetros.

**4c.** El tercero usa LoRA. Deja BETO congelado y entrena solo unas piezas pequeñas: menos del uno por ciento de los parámetros.

## Escena 5 · Un examen justo — Sebastián (tinta)

*Se ve: las cartas se reparten en cinco sobres; uno queda cerrado mientras los otros cuatro se abren, y el turno rota.*

**5a.** Para compararlos, los tres presentan el mismo examen. Repartimos las cartas en cinco grupos: estudian con cuatro y responden el quinto. Después rotamos. Así, ningún modelo responde una carta que ya vio.

**5b.** Y fijamos las reglas antes de ver las notas, para no acomodarlas al resultado.

## Escena 11 · Los cuidados del examen — Sebastián (gráfico exacto) · VA ENTRE LA 5 Y LA 6

*Se ve: una carta repetida que se retira; un muro entre las cartas de estudio y las de examen; los cinco tipos con el mismo peso; un intervalo que cruza el cero; quince cartas de ejemplo.*

**11a.** Antes de las notas, tres cuidados del examen. El primero: quitamos las cartas repetidas antes de repartirlas. Si la misma carta queda para estudiar y para responder, el modelo no aprende: recuerda.

**11b.** El segundo: cada modelo aprende solo con las cartas de estudio. Hasta el vocabulario de TF-IDF se arma sin mirar las del examen.

**11c.** El tercero es la nota. Usamos macro-F1, que promedia los cinco tipos por igual. Así, las veintiuna denuncias pesan tanto como las setecientas ochenta y ocho peticiones.

**11d.** Y para comparar dos modelos usamos las mismas cartas, una por una. Repetimos la cuenta mil veces, cambiando al azar cuáles entran. Si en esas mil veces a veces gana uno y a veces el otro, lo llamamos empate.

**11e.** Más adelante aparecen modelos generativos. Esos no estudian: leen quince cartas de ejemplo, tres de cada tipo, y responden con una letra.

## Escena 6 · La apuesta — Sebastián (tinta y gráfico exacto)

*Se ve: BETO, enorme, y TF-IDF, pequeño, quedan a la misma altura. La meta está mucho más arriba.*

**6a.** Nuestra apuesta era el modelo grande. Esperábamos que BETO le ganara a TF-IDF por al menos ocho centésimas, y que llegara a cero coma siete.

**6b.** No pasó. TF-IDF sacó cero coma cuarenta y tres. BETO, cero coma cuarenta. LoRA, cero coma treinta y nueve. También probamos dos modelos generativos, sin entrenarlos: solo les mostramos quince ejemplos. Uno sacó cero coma treinta y cinco. El otro, Gemma 4, cero coma cuarenta y cinco: un empate con TF-IDF. Ninguno llegó a la meta.

**6c.** El modelo grande no le ganó al pequeño. Quedó un poco por debajo, y esa diferencia puede ser azar. Entonces, ¿qué los está frenando a todos?

## Escena 7 · Saber cuándo pedir ayuda — Noel (gráfico exacto)

*Se ve: las cartas en fila, de la más segura a la más dudosa; una línea separa las que decide el modelo de las que pasan a una persona.*

**7a.** Si ninguno acierta siempre, importa otra pregunta: ¿el modelo sabe cuándo está dudando? Ordenamos las cartas de la más segura a la más dudosa.

**7b.** En el veinte por ciento más seguro, TF-IDF acierta tres de cada cuatro. BETO, en ese mismo veinte por ciento, acierta dos de cada tres.

**7c.** No hay un punto mágico. Se puede automatizar poco y acertar más, o automatizar mucho y equivocarse más. Esa decisión le corresponde a la alcaldía, no al modelo.

## Escena 8 · La prueba en vivo — Edgar (grabación del dashboard)

*Se ve: el dashboard real. Los textos son inventados.*

**8a.** Esto ya funciona. Escribimos una solicitud: alguien pregunta qué documentos necesita para un certificado de residencia. El modelo responde «solicitud de información», con setenta y cinco por ciento de confianza. Supera el umbral de cincuenta y se asigna sola.

**8b.** Ahora, nuestra carta. Responde «queja», con veinticuatro por ciento. No alcanza el umbral y pasa a una persona, como vimos al comienzo.

**8c.** Una advertencia: también hay errores con confianza alta. El umbral reduce el riesgo, no lo elimina. Y el texto nunca sale del computador.

## Escena 12 · Dónde se equivocan — Noel (gráfico exacto) · VA ENTRE LA 8 Y LA 9

*Se ve: las peticiones de dos modelos, partidas entre aciertos y confusiones; las veintiuna denuncias que encuentra cada uno; el grupo de cartas que ningún modelo acierta.*

**12a.** Miremos los errores de cerca. Comparamos seis modelos, carta por carta. El error más común es el mismo en todos: confundir una petición con una solicitud de información. TF-IDF lo hace en ciento cuarenta y siete de las setecientas ochenta y ocho peticiones. Gemma 4, en trescientas treinta y dos.

**12b.** Empatan en la nota, pero fallan distinto. De las veintiuna denuncias, Gemma 4 encuentra quince, y TF-IDF, cuatro. En cambio, TF-IDF acierta quinientas peticiones, y Gemma 4, trescientas cuarenta y una.

**12c.** Y hay cartas que ninguno acierta: ciento sesenta y siete. En cincuenta y nueve de ellas, los seis modelos dan exactamente la misma respuesta equivocada. Y treinta y seis de esas son peticiones que todos llamaron solicitud.

**12d.** Cuando seis modelos tan distintos se equivocan igual, vale la pena sospechar del examen, y no solo del estudiante. Para mejorar hay dos caminos: combinar un modelo que encuentra denuncias con uno que acierta peticiones, y aclarar la frontera entre petición y solicitud.

## Escena 9 · La misma carta, dos sellos — Edgar (tinta)

*Se ve: dos cartas idénticas entran por ventanillas distintas y salen con sellos distintos. En 9c, una hoja de límites y tres usos tachados.*

**9a.** ¿Por qué todos se quedan cerca de la misma nota? Encontramos una pista. En los datos hay dieciocho textos repetidos, palabra por palabra. Seis de ellos recibieron tipos distintos.

**9b.** La misma carta, con dos sellos. Si el examen tiene respuestas que se contradicen, ni el mejor estudiante saca la nota máxima.

**9c.** Todavía no validamos las etiquetas. Que el techo venga de ahí sigue siendo una hipótesis. Y antes de operar falta medir si dos personas coinciden al clasificar cartas nuevas. Además, trabajamos con un solo municipio, un solo canal y apenas veintiuna denuncias. Por eso no lo usaríamos sin la revisión humana, ni para decidir plazos legales, ni en otra alcaldía sin volver a evaluarlo.

## Escena 10 · De vuelta a la primera carta — William (tinta)

*Se ve: la carta del comienzo; la persona tapa «queja» y estampa «denuncia».*

**10a.** ¿Qué le recomendamos a la alcaldía? Empezar por el modelo sencillo. En nuestra prueba ningún modelo grande lo superó con claridad, y no necesita tarjeta gráfica. Que proponga, y que una persona decida los casos dudosos.

**10b.** No está listo para trabajar sin supervisión. Y antes de buscar un modelo más grande, conviene revisar cómo se están poniendo los sellos. Y si algún día hace falta un modelo generativo, que sea uno abierto, instalado en equipos propios: así los textos no salen de la alcaldía. Y no tiene que ser grande: uno pequeño, Ministral, empató también, y respondió en menos de un segundo.

**10c.** Volvamos a la carta del comienzo. El modelo dudó, y una persona la leyó. Era una denuncia. A veces, lo más útil que puede hacer un modelo es saber cuándo preguntar.

---

## De dónde sale cada cifra

| Cifra | Fuente |
|---|---|
| 4.643 registros; 1.412 del formulario; 1.353 sin repetidos; años 2018 a 2023 | `datos/pqrs_flandes_gb9w-jt96.xlsx` |
| 788, 282, 117, 114 y 21 por tipo; 58 % de clase mayoritaria | `resultados/particiones.csv` |
| 0,43 de TF-IDF; 0,40 de BETO y 0,39 de LoRA (promedio de las semillas 42, 7 y 2026); 0,35 y 0,45 de los modelos generativos con 15 ejemplos, sin entrenar (Qwen2.5-7B y Gemma 4 12B; la diferencia de Gemma 4 con TF-IDF es +0,02, intervalo del 95 % de −0,04 a +0,08) | `resultados/metricas*.json` |
| Ministral 3 8B con los mismos 15 ejemplos, sin entrenar: 0,45 (diferencia con TF-IDF +0,02, intervalo del 95 % de −0,04 a +0,08); 0,65 segundos por solicitud en una tarjeta L4 (corrida exploratoria; Gemma 4 se midió en una T4, por eso no se comparan sus tiempos) | `resultados/metricas_fewshot_ministral8b.json` |
| Escena 12: 147 y 332 peticiones confundidas con solicitud; 4 y 15 denuncias encontradas; 500 y 341 peticiones acertadas; 167 cartas que ningún modelo acierta, 59 con la misma respuesta equivocada y 36 de ellas petición→solicitud. Sobre las 1.322 cartas de los cinco tipos, con seis modelos: TF-IDF, BETO y LoRA (semilla 42), Qwen 2.5, Gemma 4 y Ministral 3 | `resultados/predicciones_*.csv` (la escena lo recalcula al generarse) |
| Escena 11: 1.412 cartas del formulario y 1.353 sin repetidas; 1.000 repeticiones del remuestreo; 15 ejemplos, 3 por tipo | `01_datos_y_lineas_base.ipynb`, `03_modelo_con_ejemplos.ipynb` |
| BETO menos TF-IDF: −0,03, intervalo del 95 % de −0,07 a +0,01 | `resultados/metricas_beto.json` |
| Parámetros: 109,9 millones en BETO; 0,81 % en LoRA | `resultados/metricas_beto.json`, `metricas_lora.json` |
| Acierto en el 20 % más seguro: TF-IDF 74,9 %, BETO 65,7 % (promedio de sus tres semillas) | `resultados/predicciones_*.csv` |
| Carta de la obra: «queja», 24 %; «invadiendo» es la palabra de más peso. Certificado: 75 % | Demo de `dashboard/` |
| 18 textos repetidos exactos, 6 con tipos distintos | Los 1.412 del formulario, antes de quitar repetidos |
