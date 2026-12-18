# Asistentes de código con inteligencia artificial generativa

Investigación de la asignatura de Epistemología, semestre 2026-II. Universidad Nacional de Juliaca, Escuela Profesional de Ingeniería de Software y Sistemas.

## Integrantes

- Perez Gonzales Franck Pedro Dominic
- Chuquicallata Paricanaza Ricardo
- Ortiz Vilca Cristhian Remi

Docente: Prof. Dr. Fidel Huanco Ramos.

## Objetivo

Analizar, a partir de 40 estudios publicados entre 2023 y 2026, cómo los asistentes de código con IA generativa se relacionan con la productividad en el desarrollo de software, el aprendizaje de programadores principiantes, la calidad y seguridad del código y la depuración de errores.

El programa realiza un **análisis descriptivo del conjunto bibliográfico**. No ejecuta los experimentos de las publicaciones, no valida automáticamente su contenido ni demuestra una relación causal.

## Contenido del repositorio

| Ruta | Contenido |
|---|---|
| `analisis_corpus_slr.py` | Carga, normalización, comprobaciones, conteos y gráficos |
| `datos/corpus_40_estudios_original.csv` | Los 40 registros originales aportados por el equipo, sin cambios |
| `datos/corpus_40_estudios_corregido.csv` | Copia de trabajo con DOI y síntesis corregidos; entrada del análisis |
| [`investigaciones/INDICE.md`](investigaciones/INDICE.md) | 40 referencias verificadas con sus DOI y enlaces |
| `investigaciones/pdfs_licencia_abierta/` | 26 PDF organizados por tema, con licencias registradas |
| [`investigaciones/correcciones_bibliograficas.md`](investigaciones/correcciones_bibliograficas.md) | Correcciones y verificaciones pendientes |
| `datos/diccionario_variables.md` | Descripción de las variables originales y derivadas |
| `resultados/` | Datos procesados, tablas CSV, auditoría JSON y gráficos PDF/PNG |
| `pruebas/test_analisis.py` | Pruebas de integridad, concordancia y generación de archivos |
| `documentos/articulo.docx`, `articulo.pdf` | Artículo científico en español (Word y PDF) |
| `documentos/articulo_en.docx`, `articulo_en.pdf` | Artículo científico en inglés (Word y PDF); traducción del mismo trabajo |
| `documentos/poster.pdf`, `poster_editable.svg` | Póster A0 para impresión y edición (Inkscape) |
| `requirements.txt` | Dependencias principales con versiones probadas |

## Instalación y ejecución en Windows

Se utilizó Python 3.12.16, pandas 2.2.3 y Matplotlib 3.10.8. Se recomienda Python 3.12.

1. Descargar o clonar el repositorio y abrir PowerShell en su carpeta raíz.
2. Ejecutar los comandos de instalación:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

3. Ejecutar el análisis y las pruebas:

```powershell
.\.venv\Scripts\python.exe analisis_corpus_slr.py
.\.venv\Scripts\python.exe -m unittest discover -s pruebas -v
```

En Linux o macOS:

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python analisis_corpus_slr.py
.venv/bin/python -m unittest discover -s pruebas -v
```

El programa se puede ejecutar desde cualquier ubicación. Si se desea indicar otro CSV o carpeta de salida, usar los argumentos `--entrada` y `--salida`. No hay muestreo aleatorio; los conteos son deterministas y se reproducen con el mismo archivo.

## Cómo se obtienen los resultados

1. Se carga el CSV de trabajo corregido sin modificarlo; se conserva además el original.
2. Se comprueban las columnas, datos vacíos, años, categorías y duplicados.
3. Se eliminan espacios exteriores y se normaliza el formato de los DOI.
4. Se cuentan los estudios por año y tema. Se identifican menciones de herramientas mediante expresiones regulares sobre el campo `herramienta_ia`.
5. Se exportan los datos procesados, las tablas, un resumen de auditoría y tres gráficos a 300 ppp (PNG) y vectoriales (PDF).

## Resultados reproducibles

| Año | Estudios | Porcentaje |
|---|---:|---:|
| 2023 | 4 | 10 % |
| 2024 | 13 | 32,5 % |
| 2025 | 16 | 40 % |
| 2026 | 7 | 17,5 % |
| Total | 40 | 100 % |

La colección incluye 10 registros por cada uno de los cuatro temas. El total de menciones de ChatGPT/GPT es 18 (45 %) y el de **Copilot en sus distintas variantes o denominaciones** es 15 (37,5 %). Solo 9 registros nombran explícitamente a GitHub Copilot en ese campo. Las categorías de herramientas no son excluyentes y sus porcentajes pueden superar el 100 % al sumarse. Los conteos describen el corpus seleccionado, no la adopción mundial de las herramientas.

La auditoría encontró 40 DOI con formato sintáctico correcto y no detectó DOI ni ID duplicados. La verificación bibliográfica externa identificó las 40 referencias mediante Crossref y/o OpenAlex: se corrigió el DOI [25] y se completaron tres títulos. La indexación en Scopus/Web of Science y la comprobación integral de las cifras siguen pendientes.

## Procedencia, licencia y limitaciones

El CSV original fue proporcionado por el equipo a partir de su revisión bibliográfica. Contiene metadatos y síntesis de hallazgos. Las referencias y DOI están en el artículo y en el CSV. La consulta bibliográfica del 18 de diciembre de 2026 permitió localizar las 40 obras y descargar 28 PDF: 26 se incluyen por tener licencia Creative Commons registrada; los otros 2, de consulta privada, no se incluyen. De los 12 no descargados se mantienen enlaces DOI y, cuando están disponibles, enlaces abiertos. Revisar versiones y licencias antes de publicar. Los datos originales permiten auditar las correcciones.

La licencia del código y del conjunto bibliográfico debe ser acordada por los integrantes antes de publicar. No se concede una licencia abierta por defecto. Las publicaciones citadas mantienen sus correspondientes derechos.

El artículo y el póster contienen cifras de investigaciones ajenas (por ejemplo, la proporción de debilidades en código). No se han calculado esas cifras a partir del CSV, que solo registra síntesis de los estudios. La revisión es descriptiva y no incluye una comparación experimental propia frente a una línea base sin asistencia. La guía del curso exige dicha comparación, así como la trazabilidad de las fuentes y un repositorio público; estos elementos deben completarse para la entrega definitiva.

## Uso de IA generativa

Se utilizaron Gemini y ChatGPT como apoyo en la organización, revisión de redacción y preparación de materiales. ChatGPT también apoyó la mejora de la estructura del código, las pruebas y la documentación. La revisión de fuentes, la interpretación de resultados y la autorización de la publicación corresponden al equipo.

## Antes de publicar

- Acordar con los tres integrantes la publicación de sus nombres y correos institucionales presentes en el artículo y el póster, y decidir la licencia del trabajo propio.
- Revisar las licencias registradas de los PDF en [ATRIBUCIONES.md](investigaciones/ATRIBUCIONES.md), en especial la licencia no comercial y sin obras derivadas del estudio [9]. No agregar los PDF de consulta privada.
- Crear el repositorio, subir estos archivos desde la carpeta descomprimida y añadir su enlace y QR en los documentos.
