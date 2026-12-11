# Guía de gráficos del proyecto

Reglas para todos los gráficos: notebooks, informe, PPTX, dashboard y video. La sección 1 recoge lo que pidió Alejandro en sus entregas de Big Data y RAG. La 2 es lo que se acordó al aplicarlo. La 3 y la 4 son propuestas para este proyecto.

## 1. Lo que pidió Alejandro (textual)
- Big Data, 6 dic: «Veo un dashboard con pésimos contrastes, nada de reglas de BI. Gráficos que no se entienden, un Storytelling casi nulo. Valida libros como Storytelling with data, graph this, inclusive sitios como https://www.theanalystacademy.com/»
- Big Data, 6 dic: señaló imágenes con textos cortados y un encabezado que no se mostraba bien.
- RAG, 8 dic: pidió pasar los gráficos a Altair u otra librería más adecuada y validar lo logrado en Big Data, porque «esa mejora fue significativa en Storytelling» y elegir la gráfica más cercana a lo que se necesitaba «es mas de mi gusto».
- Este proyecto, 11 dic: «la graficas etan muy feas», sobre `figuras/05_analisis_de_errores.png`. Y el PPTX debe coincidir con el estilo del video.

## 2. Reglas
1. **El título dice la conclusión.** El subtítulo dice qué se mide, en qué unidad y con cuántos casos.
2. **Una idea por gráfico.** Si hacen falta dos títulos, son dos gráficos.
3. **Gris para el contexto y un solo color para el foco.** Nunca la paleta por defecto ni un color por modelo.
4. **Mismo significado, mismo color** en todas las piezas.
5. **La forma sale de la pregunta:**
   - comparar dos modelos por clase: pesas (dos puntos unidos)
   - diferencia con margen de error: punto con intervalo y línea en cero
   - ranking: barras horizontales ordenadas
   - partes de un total: una barra al 100 % con pocas partes
   - dónde se confunde: mapa de calor de un solo tono
6. **Etiqueta directa sobre el dato.** Leyenda solo si no hay otra salida. Si cada valor ya está escrito, sobran la cuadrícula y los números del eje.
7. **Sin adornos:** sin marcos, sin doble eje, sin 3D, cuadrícula tenue o ninguna.
8. **Ejes con nombre y unidad,** salvo que el subtítulo y las etiquetas ya lo digan. Barras siempre desde cero. Coma decimal.
9. **Contraste medido:** texto de 4,5:1 o más sobre su fondo, incluido el texto dentro de barras y celdas. El color nunca es la única pista.
10. **Nada cortado ni encimado.** Texto horizontal, nombres completos de las clases y legible al tamaño final.
11. **La honestidad manda sobre la estética:** mostrar `n`, intervalos y semillas; no decir «gana» si el intervalo cruza cero.
12. **Librería: Altair,** con un tema único compartido. Exportar a PNG de alta resolución y a SVG.

## 3. Estilo: el del video
Colores que ya están en `video/escenas/tinta.py`; contraste calculado sobre blanco.

| Uso | Color | Contraste | Nota |
|---|---|---|---|
| Texto y títulos | `#14213D` | 16,0 | |
| Texto secundario | `#5B6673` | 5,8 | |
| Foco (marcas) | `#E4572E` | 3,7 | No usar para texto pequeño |
| Foco (texto) | `#B23A17` | 6,0 | Coral oscuro |
| Segundo foco, si hace falta | `#2F5D62` | 7,3 | |
| Contexto (marcas) | `#9FB4BF` | 2,2 | Siempre con etiqueta directa en tinta; nunca para texto |

- Tipografía: Archivo Narrow (`video/escenas/assets/archivo.ttf`). Kalam solo en el video, no en ejes ni cifras.
- Fondo: blanco en informe y notebooks; papel `#F6ECD9` o `#FFFAF0` en PPTX y video.

## 4. Qué cambiar en cada figura

| Figura | Problema | Propuesta |
|---|---|---|
| `05_analisis_de_errores` | Tres gráficos en uno, 30 barras con 6 colores por defecto, textos inclinados, dos matrices que obligan a buscar | Dividirla en dos o tres (abajo) |
| `04_comparacion_modelos` | 18 barras, título que solo describe, números pisados por la línea, sin los modelos con ejemplos | Punto con intervalo: diferencia de macro-F1 frente a TF-IDF, línea en cero, todos los modelos |
| `03_matriz_confusion_tfidf` | Título descriptivo; texto blanco sobre azul claro | Un solo tono, contraste correcto y resaltada la confusión de Petición con Solicitud de información |
| `02_f1_por_clase_tfidf` | Título descriptivo; todo en el mismo azul | Título con la conclusión; gris más un foco. Aclarar que 0,70 es meta del promedio, no de cada clase |
| `01_distribucion_clases` | La mejor del grupo | Conservar la forma; pasarla al estilo común y enfocar Petición |

**La 05, dividida:**
- **A. Fallan distinto.** Pesas por clase, TF-IDF frente a Gemma 4, con el porcentaje de casos encontrados y `n`. Los otros modelos, como puntos grises o fuera. Mensaje: Gemma 4 encuentra 15 de 21 denuncias y TF-IDF 4, pero TF-IDF acierta 500 peticiones y Gemma 4 acierta 341.
- **B. La confusión principal.** Una barra al 100 % por modelo sobre las 788 peticiones: acertó, la llamó solicitud, otro error. Es la misma idea de la escena 12.
- **C. Opcional, para anexo.** Matrices de confusión, con porcentaje por fila.

**Dato por revisar en la 05:** las filas de las matrices no suman el total de la clase (Petición: 786 en TF-IDF y 773 en Gemma 4, de 788), porque se quitan las respuestas fuera de las cinco clases, y el color se calcula sobre esa suma recortada. Usar el total real de la clase e incluir una columna «Otra respuesta».

## 5. Antes de darla por lista
- [ ] ¿Se entiende el mensaje en 5 segundos, sin explicación?
- [ ] ¿El título es cierto con las cifras de `resultados/` y `HOJA_DE_CIFRAS.md`?
- [ ] ¿Hay un solo foco y todo lo demás retrocede?
- [ ] ¿Se lee en escala de grises y al tamaño real del informe y de la lámina?
- [ ] ¿Se abrió el PNG exportado y no hay nada cortado, inclinado ni encimado?
