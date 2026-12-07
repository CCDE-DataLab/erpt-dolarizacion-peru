"""Gráficos estándar del proyecto. Guardan en resultados/figuras/."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

RAIZ = Path(__file__).resolve().parents[2]
DIR_FIGURAS = RAIZ / "resultados" / "figuras"


def guardar(fig: plt.Figure, nombre: str) -> Path:
    """Guarda la figura en PNG (300 dpi) en resultados/figuras/."""
    DIR_FIGURAS.mkdir(parents=True, exist_ok=True)
    ruta = DIR_FIGURAS / f"{nombre}.png"
    fig.savefig(ruta, dpi=300, bbox_inches="tight")
    return ruta


def series(df: pd.DataFrame, titulo: str = "", ylabel: str = "") -> plt.Figure:
    """Gráfico de líneas de una o varias series de tiempo."""
    fig, ax = plt.subplots(figsize=(9, 4))
    df.plot(ax=ax, linewidth=1.5)
    ax.axvline(pd.Timestamp("2002-01-31"), color="gray", linestyle="--", linewidth=1, label="Metas de inflación")
    ax.set_title(titulo)
    ax.set_ylabel(ylabel)
    ax.set_xlabel("")
    ax.legend(frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    return fig


def impulso_respuesta(res: pd.DataFrame, titulo: str = "", ylabel: str = "%") -> plt.Figure:
    """Grafica una función impulso-respuesta con banda de confianza (columnas coef, li, ls)."""
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(res.index, res["coef"], color="black", linewidth=1.8)
    ax.fill_between(res.index, res["li"], res["ls"], color="gray", alpha=0.3)
    ax.axhline(0, color="black", linewidth=0.8)
    ax.set_title(titulo)
    ax.set_xlabel("Meses")
    ax.set_ylabel(ylabel)
    ax.spines[["top", "right"]].set_visible(False)
    return fig
