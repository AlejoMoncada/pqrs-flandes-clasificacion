# Clasificación del tipo de PQRS ciudadanas

Proyecto final del curso de Modelos de Lenguaje (Maestría en Inteligencia Artificial, Universidad de La Sabana).
Equipo: Sebastián, Noel, Edgar y Alejandro.

Comparamos varios modelos para clasificar el tipo de una solicitud ciudadana (petición, queja, reclamo, solicitud, denuncia) con las PQRS de la Alcaldía de Flandes, Tolima, publicadas en datos.gov.co (conjunto `gb9w-jt96`).

## Por dónde empezar

| Si necesitas | Abre |
|---|---|
| Todas las cifras del proyecto, ya verificadas | [`HOJA_DE_CIFRAS.md`](HOJA_DE_CIFRAS.md) |
| Qué pide la entrega y qué falta | [`REQUISITOS_ENTREGA.md`](REQUISITOS_ENTREGA.md) |
| La versión base del informe, para editarla | [`informe/INFORME_BASE.docx`](informe/INFORME_BASE.docx) (3 páginas; lo que falta está marcado «Por completar») |
| El texto que le toca a cada persona en el video | [`video/guia_grabacion.html`](video/guia_grabacion.html) (descárgalo y ábrelo en el navegador; trae teleprompter) |
| El guion completo del video | [`video/guion.md`](video/guion.md) |
| Las reglas de los gráficos | [`GUIA_GRAFICOS.md`](GUIA_GRAFICOS.md) |

## Notebooks

Todos están ejecutados y con sus salidas. Ninguno muestra textos de las solicitudes.

| Notebook | Qué hace |
|---|---|
| `01_datos_y_lineas_base.ipynb` | Datos, particiones, clase mayoritaria y TF-IDF con regresión logística |
| `02_beto_y_lora.ipynb` | BETO con ajuste completo y con LoRA, tres semillas |
| `02_beto_y_lora_colab.ipynb` | La misma corrida preparada para Colab |
| `03_modelo_con_ejemplos.ipynb` | Qwen 2.5 de 7B con 15 ejemplos |
| `04_modelo_con_ejemplos_gemma.ipynb` | Gemma 4 de 12B con 15 ejemplos |
| `06_modelos_pequenos_con_ejemplos.ipynb` | Ministral 3 de 8B, K2-Horizon de 7B y Nanbeige de 3B (exploratorio) |
| `07_analisis_de_errores.ipynb` | Dónde y cómo se equivoca cada modelo |

Se leen en ese orden. El principal es el **01** (datos, particiones y línea base); el **07** reúne los resultados de todos y es el más útil para el informe, junto con la hoja de cifras. Cada notebook imprime sus versiones, su semilla y, cuando aplica, la revisión del modelo y la tarjeta gráfica; el 01 no imprime versiones de librerías: las del entorno local están en `entorno.txt`.

## Carpetas

- `resultados/`: métricas y predicciones de cada modelo. De aquí sale cualquier cifra.
- `figuras/`: gráficos. Los que terminan en letra (`01a`, `02a`, `03a`, `04a`, `05a`, `05b`, `05c`) son la versión nueva, con el estilo del video: usen esos en el informe. Hay PNG y SVG.
- `dashboard/`: tablero en HTML con los resultados.
- `presentacion/`: `PQRS_Flandes_presentacion.pptx`, 12 láminas con el estilo del video y las cifras actuales. Se genera con `construir_presentacion.py`. En `anterior/` queda la del avance (desactualizada).
- `informe/`: versión base del informe técnico en Word y el código que la genera con las cifras de `resultados/`.
- `video/`: guion, guía de grabación y el código de las escenas.
- `anotacion/`: código del ejercicio de anotación a ciegas.
- `replica_t3/`: réplica independiente de la primera fase.

## Qué no está aquí y por qué

- **Los datos** (`datos/`): las solicitudes pueden traer nombres, cédulas, correos y direcciones. Se descargan de [datos.gov.co](https://www.datos.gov.co/resource/gb9w-jt96) y se guardan como `datos/pqrs_flandes_gb9w-jt96.xlsx`.
- **Las planillas de anotación y su clave**: contienen textos de solicitudes. Se comparten por aparte.
- **Las voces y el video**: pesan demasiado y las voces son de personas. El video se comparte por enlace.

## Reproducir

Para repetir todo desde cero:

1. Python 3.14 y las librerías de `entorno.txt` (`uv pip install -r entorno.txt`).
2. Descargar los datos de [datos.gov.co](https://www.datos.gov.co/resource/gb9w-jt96) y guardarlos como `datos/pqrs_flandes_gb9w-jt96.xlsx`.
3. Ejecutar los notebooks en orden. El 01 crea `resultados/particiones.csv`; todos los demás leen esas mismas particiones y registran su huella SHA-256 en su archivo de métricas.

Qué queda registrado y dónde:

| Qué | Dónde |
|---|---|
| Particiones | `resultados/particiones.csv` |
| Semillas (42, 7 y 2026), hiperparámetros y revisión exacta de cada modelo | campo `configuracion` de cada `resultados/metricas_*.json` |
| Versiones de librerías y tarjeta gráfica | primera salida de cada notebook; entorno local en `entorno.txt` |
| Predicción de cada modelo para cada carta (sin el texto) | `resultados/predicciones_*.csv` |

### Dónde están los pesos de los modelos

Este repositorio no guarda pesos de modelos de lenguaje: pesan varios gigabytes. Se obtienen así:

- **Pesos de partida.** Se descargan de Hugging Face al ejecutar cada notebook, siempre en la misma revisión (la huella completa está en el campo `configuracion` de cada `resultados/metricas_*.json`):

| Modelo | Repositorio en Hugging Face | Revisión |
|---|---|---|
| BETO (punto de partida de BETO y LoRA) | `dccuchile/bert-base-spanish-wwm-cased` | `c4d86612f51b` |
| Qwen 2.5 7B | `Qwen/Qwen2.5-7B-Instruct` | `a09a35458c70` |
| Gemma 4 12B | `google/gemma-4-12B-it` | `43c9d014b231` |
| Ministral 3 8B | `mistralai/Ministral-3-8B-Instruct-2512-BF16` | `fb3313d27dd7` |
| K2 Horizon 7B | `IFM/K2-Horizon-7B` | `4e551ff236ee` |
| Nanbeige 4.3 3B | `Nanbeige/Nanbeige4.3-3B` | `2840e39d4ab7` |

- **Pesos ajustados de BETO y de LoRA.** No se conservaron: son 15 entrenamientos de cada uno (5 grupos por 3 semillas). Se regeneran ejecutando el notebook 02 con las mismas semillas y particiones; sumando las tres semillas, el entrenamiento tomó unos 101 minutos para BETO y 65 para LoRA (tiempos en `resultados/metricas_beto.json` y `metricas_lora.json`). Lo que sí queda guardado es la predicción de cada uno para cada carta, en `resultados/predicciones_beto.csv` y `predicciones_lora.csv`.
- **Modelos generativos.** No se entrenan, así que no producen pesos nuevos: se usan los de partida, cuantizados a 4 bits al cargarlos.
- **TF-IDF con regresión logística.** Se reentrena en segundos con el notebook 01. Sus coeficientes están además dentro de `dashboard/dashboard.html`, con el vocabulario cifrado, que es lo que usa la demo.

Los notebooks 01 y 07 corren en un computador normal. Los 02, 03, 04 y 06 necesitan GPU (se corrieron en Colab).
Los gráficos nuevos se generan con:

```bash
uv run --with altair --with vl-convert-python python graficos_resultados.py   # figuras 01a a 04a
uv run --with altair --with vl-convert-python python graficos_errores.py      # figuras 05a a 05c
python hoja_de_cifras.py
```
