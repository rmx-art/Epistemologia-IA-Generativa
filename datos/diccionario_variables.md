# Diccionario de variables

## Datos originales

Fuente: corpus bibliográfico entregado por el equipo (40 registros; publicaciones 2023-2026). Unidad de análisis: un estudio bibliográfico.

| Variable | Tipo | Descripción | Ejemplo o dominio |
|---|---|---|---|
| id | Texto | Identificador del registro que coincide con la numeración IEEE del artículo. | [1] a [40] |
| autores | Texto | Autores principales de la publicación, según la información registrada. | France |
| anio | Entero | Año de publicación registrado. | 2023, 2024, 2025, 2026 |
| coleccion | Categoría | Tema principal asignado a cada estudio. | Productividad; Educación; Calidad y Seguridad; Depuración y Pruebas |
| herramienta_ia | Texto | Herramientas o modelos de inteligencia artificial mencionados. Puede contener múltiples nombres. | ChatGPT / GitHub Copilot |
| metodologia_muestra | Texto | Resumen de metodología o muestra informado en la revisión. | Revisión (n=67) |
| hallazgo_principal | Texto | Síntesis del hallazgo registrada por el equipo. | Texto libre |
| doi | Texto | Identificador DOI registrado para la publicación. | 10.1016/j.bushor.2024.05.009 |

## Datos procesados

La salida `resultados/corpus_40_estudios_procesado.csv` conserva las ocho variables originales, normaliza espacios y DOI, y añade:

| Variable | Tipo | Descripción |
|---|---|---|
| doi_formato_correcto | Booleano | Indica si el DOI tiene la sintaxis esperada (no verifica su existencia). |
| en_periodo_2021_2026 | Booleano | Señala si el año está comprendido entre 2021 y 2026 inclusive. |

## Tablas agregadas

- `tabla_anios.csv`: año, cantidad de estudios y porcentaje respecto del corpus.
- `tabla_temas.csv`: colección temática, cantidad de estudios y porcentaje.
- `tabla_herramientas.csv`: categoría de IA, cantidad de registros coincidentes y porcentaje. Las categorías pueden solaparse; se utiliza una coincidencia por registro y patrón.
- `tabla_anio_tema.csv`: frecuencia de registros en cada combinación de año y colección.

Los porcentajes se calculan como número de registros de la categoría dividido entre el total de registros, multiplicado por 100.

## Versiones de entrada

El script usa `corpus_40_estudios_corregido.csv`. Se mantiene `corpus_40_estudios_original.csv` sin cambios. La comparación bibliográfica y los cambios de interpretación están documentados en `../investigaciones/correcciones_bibliograficas.md`.
