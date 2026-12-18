#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Análisis descriptivo reproducible de estudios sobre asistentes de código con IA.
Universidad Nacional de Juliaca | Epistemología, 2026-II.
Autores: Perez Gonzales Franck Pedro Dominic; Chuquicallata Paricanaza Ricardo;
Ortiz Vilca Cristhian Remi.
"""
from pathlib import Path
import argparse
import json
import re
import sys
import platform
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

RAIZ = Path(__file__).resolve().parent
COLUMNAS = [
    "id", "autores", "anio", "coleccion", "herramienta_ia",
    "metodologia_muestra", "hallazgo_principal", "doi"
]
TEMAS = ["Productividad", "Educación", "Calidad y Seguridad", "Depuración y Pruebas"]
PATRONES = {
    "ChatGPT / GPT": r"ChatGPT|GPT",
    "Copilot (varios)": r"Copilot",
    "LLM / IA generativa": r"LLM|Modelos Extensos|GenAI|Generativa",
    "Gemini / Bard": r"Gemini|Bard",
    "Claude": r"Claude",
    "CodeWhisperer": r"CodeWhisperer",
    "DeepSeek / CodeLlama / Mistral": r"DeepSeek|CodeLlama|Mistral",
}
AZUL, VERDE = "#547C96", "#116F78"


def cargar_datos(ruta: Path) -> pd.DataFrame:
    """Comprueba estructura, datos faltantes, años e identificadores duplicados."""
    df = pd.read_csv(ruta, dtype="string", encoding="utf-8-sig")
    if list(df.columns) != COLUMNAS:
        raise ValueError(f"Columnas esperadas: {COLUMNAS}")
    if df.empty:
        raise ValueError("El archivo CSV no contiene registros.")
    # Normalización no destructiva: el CSV original se conserva sin cambios.
    for c in COLUMNAS:
        df[c] = df[c].str.strip()
    faltantes = df.isna() | df.eq("")
    if faltantes.any().any():
        raise ValueError(f"Campos vacíos: {faltantes.sum().to_dict()}")
    anios = pd.to_numeric(df["anio"], errors="coerce")
    if anios.isna().any() or (anios % 1 != 0).any():
        raise ValueError("Hay años inválidos.")
    df["anio"] = anios.astype(int)
    invalidos = set(df["coleccion"]) - set(TEMAS)
    if invalidos:
        raise ValueError(f"Grupos desconocidos: {sorted(invalidos)}")
    df["doi"] = df["doi"].str.lower().str.replace(
        r"^https?://(?:dx\.)?doi\.org/", "", regex=True
    )
    if df["id"].duplicated().any() or df["doi"].duplicated().any():
        raise ValueError("Se detectaron ID o DOI duplicados; revisar el origen.")
    df["doi_formato_correcto"] = df["doi"].str.fullmatch(r"10\.\d{4,9}/\S+")
    df["en_periodo_2021_2026"] = df["anio"].between(2021, 2026)
    return df


def calcular(df: pd.DataFrame):
    """Cuenta estudios por año, tema y menciones no excluyentes de herramientas."""
    n = len(df)
    por_anio = df.groupby("anio").size().rename("estudios").reset_index()
    por_anio["porcentaje"] = (por_anio["estudios"] / n * 100).round(2)
    por_tema = df["coleccion"].value_counts().reindex(TEMAS, fill_value=0).rename("estudios").rename_axis("coleccion").reset_index()
    por_tema["porcentaje"] = (por_tema["estudios"] / n * 100).round(2)
    herramientas = pd.DataFrame([
        {"herramienta": nombre,
         "estudios": int(df["herramienta_ia"].str.contains(p, flags=re.I, regex=True).sum())}
        for nombre, p in PATRONES.items()
    ])
    herramientas["porcentaje"] = (herramientas["estudios"] / n * 100).round(2)
    cruce = pd.crosstab(df["anio"], df["coleccion"]).reindex(columns=TEMAS, fill_value=0)
    return por_anio, por_tema, herramientas, cruce


def guardar_figura(fig, carpeta, nombre):
    fig.tight_layout()
    for extension in ("png", "pdf"):
        fig.savefig(carpeta / f"{nombre}.{extension}", dpi=300, bbox_inches="tight")
    plt.close(fig)


def generar_graficos(por_anio, por_tema, herramientas, cruce, n, carpeta):
    """Genera figuras con ejes, unidades, etiquetas y los mismos datos del póster."""
    plt.rcParams.update({"font.family": "DejaVu Sans", "axes.spines.top": False,
                         "axes.spines.right": False, "font.size": 10})
    fig, ax = plt.subplots(figsize=(7.2, 4.6))
    barras = ax.bar(por_anio["anio"].astype(str), por_anio["estudios"], color=AZUL)
    ax.bar_label(barras, padding=4)
    ax.set(title=f"Estudios por año de publicación (n = {n})", xlabel="Año", ylabel="Estudios")
    ax.set_ylim(0, max(por_anio["estudios"]) * 1.25)
    ax.grid(axis="y", alpha=.2); ax.set_axisbelow(True)
    guardar_figura(fig, carpeta, "fig1_estudios_por_anio")

    orden = herramientas.sort_values("estudios", ascending=True, kind="stable")
    fig, ax = plt.subplots(figsize=(8.7, 4.8))
    barras = ax.barh(orden["herramienta"], orden["estudios"], color=VERDE)
    ax.bar_label(barras, labels=[f"{a} ({b:.1f}%)".replace(".", ",") for a, b in zip(orden["estudios"], orden["porcentaje"])], padding=4)
    ax.set(title=f"Menciones de asistentes y modelos de IA (n = {n})", xlabel="Estudios (categorías no excluyentes)")
    ax.set_xlim(0, max(orden["estudios"]) * 1.4 + 1)
    ax.grid(axis="x", alpha=.2); ax.set_axisbelow(True)
    guardar_figura(fig, carpeta, "fig2_herramientas_ia")

    fig, ax = plt.subplots(figsize=(9, 5))
    cruce.plot(kind="bar", stacked=True, ax=ax, color=["#132E48", "#547C96", "#116F78", "#C1A050"])
    ax.set(title=f"Distribución de estudios por año y tema (n = {n})",
           xlabel="Año", ylabel="Estudios")
    ax.tick_params(axis="x", rotation=0)
    ax.legend(title="Tema", loc="upper left", bbox_to_anchor=(1.02, 1))
    ax.grid(axis="y", alpha=.2); ax.set_axisbelow(True)
    guardar_figura(fig, carpeta, "fig3_anio_y_tema")


def ejecutar(entrada: Path, salida: Path):
    df = cargar_datos(entrada)
    salida.mkdir(parents=True, exist_ok=True)
    por_anio, por_tema, herramientas, cruce = calcular(df)
    df.to_csv(salida / "corpus_40_estudios_procesado.csv", index=False, encoding="utf-8-sig")
    por_anio.to_csv(salida / "tabla_anios.csv", index=False, encoding="utf-8-sig")
    por_tema.to_csv(salida / "tabla_temas.csv", index=False, encoding="utf-8-sig")
    herramientas.to_csv(salida / "tabla_herramientas.csv", index=False, encoding="utf-8-sig")
    cruce.to_csv(salida / "tabla_anio_tema.csv", encoding="utf-8-sig")
    generar_graficos(por_anio, por_tema, herramientas, cruce, len(df), salida)
    # El criterio de DOI solo evalúa su sintaxis; no consulta el registro externo.
    resumen = {
        "registros": len(df),
        "periodo_observado": [int(df.anio.min()), int(df.anio.max())],
        "registros_en_periodo_2021_2026": int(df.en_periodo_2021_2026.sum()),
        "doi_con_formato_correcto": int(df.doi_formato_correcto.sum()),
        "doi_duplicados": int(df.doi.duplicated().sum()),
        "id_duplicados": int(df.id.duplicated().sum()),
        "menciones_copilot_cualquier_variante": int(df.herramienta_ia.str.contains(r"Copilot", flags=re.I).sum()),
        "menciones_gitHub_copilot_explicitas": int(df.herramienta_ia.str.contains(r"GitHub\s+Copilot", flags=re.I).sum()),
        "verificacion_externa_doi": "El programa no consulta catálogos externos; véase investigaciones/indice_40_investigaciones.csv para la verificación bibliográfica independiente.",
        "versiones": {"python": platform.python_version(), "pandas": pd.__version__, "matplotlib": matplotlib.__version__}
    }
    (salida / "resumen_auditoria.json").write_text(json.dumps(resumen, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(resumen, ensure_ascii=False, indent=2))
    print("\nEstudios por año:\n" + por_anio.to_string(index=False))
    print("\nMenciones de herramientas:\n" + herramientas.to_string(index=False))
    print(f"\nResultados guardados en: {salida}")
    return resumen


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--entrada", type=Path, default=RAIZ / "datos" / "corpus_40_estudios_corregido.csv")
    parser.add_argument("--salida", type=Path, default=RAIZ / "resultados")
    args = parser.parse_args()
    try:
        ejecutar(args.entrada, args.salida)
    except (FileNotFoundError, ValueError, pd.errors.ParserError) as exc:
        parser.exit(1, f"Error: {exc}\n")


if __name__ == "__main__":
    main()
