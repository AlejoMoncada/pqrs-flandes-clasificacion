# Guion del video

Duración prevista: 10 min 20 s. Máximo permitido: 15 min.

El reparto de voces es una propuesta. Entre corchetes van las acciones en pantalla.

## 1. ¿Puede un modelo ordenar las PQRS de una alcaldía?

**William** · 0:00 a 0:35

Buenas tardes. Somos Sebastián, Noel, Edgar y William. Nuestro proyecto parte de una pregunta práctica: ¿puede un modelo de lenguaje ordenar las solicitudes que los ciudadanos envían a una alcaldía? Trabajamos con datos abiertos de Flandes, Tolima. Les adelantamos la respuesta: puede ayudar, pero no puede decidir solo. Y el modelo más complejo no resultó ser el más conveniente.

## 2. Hoy una persona lee cada solicitud y decide de qué tipo es

**William** · 0:35 a 1:20

Cuando alguien escribe a la alcaldía, una persona lee el texto y elige una etiqueta: petición, queja, reclamo, denuncia o solicitud de información. De esa etiqueta depende el camino que sigue el caso. En los datos públicos hay 4.643 solicitudes entre 2018 y 2023, y 952 seguían abiertas. Lo que proponemos no responde al ciudadano ni reemplaza al funcionario. El modelo lee el texto, propone un tipo y dice qué tan seguro está. Si la confianza es suficiente, lo asigna. Si no, el caso pasa a una persona.

## 3. Más de la mitad de los casos son peticiones

**Noel** · 1:20 a 2:15

No usamos las 4.643 solicitudes. En el chat y la encuesta casi todo está marcado como sugerencia, así que un modelo aprendería a reconocer el canal y no la intención. Nos quedamos con el formulario formal: 1.412 casos, que son 1.353 al quitar textos repetidos. Aquí aparece la primera dificultad. Hay 788 peticiones y solo 21 denuncias. Si un programa respondiera siempre petición, acertaría el 58 por ciento de las veces sin entender nada. Por eso no medimos solo el acierto: usamos macro-F1, que le da el mismo peso a cada tipo. Evaluamos cinco tipos; los otros tres tienen menos de 20 casos.

## 4. Una técnica clásica contra dos modelos de lenguaje

**Sebastián** · 2:15 a 3:10

Comparamos tres caminos. El primero, TF-IDF, es la técnica clásica: cuenta palabras y fragmentos, y aprende cuáles son típicos de cada tipo. El segundo es BETO, un modelo de lenguaje ya entrenado en español que ajustamos completo, con cerca de 110 millones de parámetros. El tercero es LoRA: congela BETO y entrena unas piezas pequeñas, menos del uno por ciento del total. Para que la comparación sea justa, todos usan los mismos casos. Dividimos los datos en cinco partes; entrenamos con cuatro, evaluamos con la quinta y rotamos. Así, cada predicción sale de un modelo que nunca vio ese caso. Además, fijamos la configuración antes de mirar los resultados.

## 5. BETO empata con TF-IDF y ningún modelo llega a la meta

**Sebastián** · 3:10 a 3:55

Este es el resultado central. TF-IDF obtiene 0,43. BETO obtiene 0,44. LoRA, 0,40. La meta que nos pusimos era 0,70, y ninguno se acerca. ¿BETO es mejor que TF-IDF? No lo podemos afirmar: la diferencia es de tres milésimas, y el intervalo va de menos 0,04 a más 0,05. Es un empate. Esperábamos una mejora de al menos 0,08, así que esa hipótesis no se cumplió. Una aclaración: BETO y LoRA se entrenaron con una sola semilla de las tres previstas. Es un resultado parcial.

## 6. Reclamos, quejas y denuncias son lo más difícil

**Noel** · 3:55 a 4:40

Si miramos cada tipo por separado, el patrón es el mismo en los tres modelos. Las peticiones salen mejor, con 0,68 en TF-IDF. Reclamos y quejas quedan cerca de 0,35. En denuncia parece que BETO gana, 0,34 contra 0,26, pero son solo 21 casos y los intervalos son muy amplios: no alcanza para concluir. Además, los tipos se parecen. Entre petición y solicitud de información ocurre el 41 por ciento de los errores de TF-IDF. Tiene sentido: pedir un certificado y preguntar cómo obtenerlo se escriben casi igual.

## 7. TF-IDF sabe mejor cuándo conviene pedir ayuda

**Noel** · 4:40 a 5:25

Como ninguno acierta siempre, importa otra pregunta: ¿el modelo sabe cuándo está seguro? Ordenamos los casos de mayor a menor confianza. Si TF-IDF asigna solo el 20 por ciento más seguro, acierta en el 75 por ciento. BETO, con el mismo volumen, acierta en el 67 por ciento. A medida que automatizamos más, los dos pierden acierto. Esto muestra el equilibrio real: podemos automatizar poco con más calidad, o mucho con más errores. No hay un punto mágico; es una decisión de la alcaldía.

## 8. Demo: un acierto que se asigna solo

**Edgar** · 5:25 a 6:40

Ahora lo vemos funcionando. [Abrir el dashboard y presionar «Copia de un documento»]. Este texto lo escribimos nosotros; no es de un ciudadano real. Pregunta qué documentos se necesitan para un certificado de residencia. El modelo responde solicitud de información, con 75 por ciento de confianza. Supera el umbral del 50, así que se asigna solo. Abajo se ven en azul las palabras que más pesaron. Todo corre en el navegador: el texto no sale del computador. [Mover el umbral]. Con 50 por ciento se asigna solo el 15 por ciento de los casos, con 77 por ciento de acierto.

## 9. Demo: un error que pasa a revisión humana

**Edgar** · 6:40 a 7:50

Ahora un fallo. [Presionar «Obra sin permiso»]. El texto dice que un vecino construye sin licencia. Para nosotros es una denuncia; de hecho, empieza con la palabra denuncio. El modelo dice queja. Se equivoca. Pero miren la confianza: 24 por ciento. Está por debajo del umbral y el caso pasa a una persona. Eso es lo que buscamos: no un sistema que nunca falle, sino uno que avise cuando no está seguro. Ojo, esto no siempre ocurre: también hay errores con confianza alta, y por eso el umbral no elimina el riesgo.

## 10. Las etiquetas podrían estar limitando a los modelos

**Edgar** · 7:50 a 8:40

¿Por qué se quedan todos cerca del mismo valor? Tenemos una sospecha: las etiquetas. Encontramos 6 textos idénticos, salvo detalles de escritura, con etiquetas distintas. De 61 parejas de textos casi iguales, 11 tienen tipos diferentes. Y hay 338 casos, uno de cada cuatro, que ningún modelo acierta. En 185 de ellos los tres modelos coinciden entre sí y contradicen la etiqueta. Eso no demuestra que la etiqueta esté mal; los tres modelos también pueden equivocarse igual. Para saberlo, dos personas deben etiquetar los mismos 100 casos y medir cuánto coinciden. Es nuestro siguiente paso.

## 11. Recomendamos empezar con TF-IDF y revisión humana

**William** · 8:40 a 9:30

¿Qué recomendamos? Empezar con TF-IDF. Rinde igual que BETO, responde en unos 3 milisegundos frente a 22 en el mismo computador, no necesita tarjeta gráfica y su confianza ordena mejor los casos. El anteproyecto ya lo decía: si BETO no supera a la línea base, se recomienda la línea base. Eso no significa que los modelos de lenguaje no sirvan. Significa que, con 1.353 ejemplos y estas etiquetas, la complejidad no se paga. Y ningún modelo está listo para operar sin supervisión: lo usaríamos como sugerencia, en un piloto.

## 12. Lo que aprendimos y lo que falta

**Sebastián** · 9:30 a 10:20

Para cerrar. Aprendimos que una buena línea base cambia la conclusión: sin TF-IDF, habríamos presentado a BETO como un logro. Aprendimos que el acierto total engaña cuando un tipo domina. Y que la confianza sirve para repartir el trabajo entre el modelo y las personas. Todavía falta: repetir BETO y LoRA con las otras dos semillas, probar un modelo grande con ejemplos, revisar a mano los errores de mayor confianza y medir el acuerdo entre personas. Con lo que tenemos hoy, la mejora más prometedora parece estar en las etiquetas, no en un modelo más grande. Gracias.
