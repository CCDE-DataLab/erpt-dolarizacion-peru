"""Serie empalmada del IPM por origen (nacional, importado y general).

Une los tres tramos de data/interim/ (bases 1990, 1994 y dic-2013) con empalmes en
dic-1998 y dic-2013. El resultado tiene base dic-2013 = 100.

Uso, desde la raíz del repositorio:
    python -m src.erpt.ipm
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[2]
DIR_INTERIM = RAIZ / "data" / "interim"
RUTA_SERIE = RAIZ / "data" / "processed" / "ipm_origen_empalmado.csv"
RUTA_FIGURA = RAIZ / "resultados" / "figuras" / "ipm_origen_empalmado.png"

COLUMNAS = ["ipm_nacional", "ipm_importado", "ipm_general"]
EMPALME_1 = pd.Timestamp("1998-12-31")  # base 1990 a base 1994
EMPALME_2 = pd.Timestamp("2013-12-31")  # base 1994 a base dic-2013


def _leer(nombre: str) -> pd.DataFrame:
    return pd.read_csv(DIR_INTERIM / nombre, parse_dates=["fecha"], index_col="fecha")


def empalmar_ipm() -> pd.DataFrame:
    """Une los tres tramos. Cada tramo antiguo se multiplica por un factor fijo,
    por lo que las variaciones mensuales originales no cambian.
    """
    b1990 = _leer("ipm_origen_1996_1998.csv")
    b1994 = _leer("ipm_origen_1998_2013.csv")
    b2013 = _leer("ipm_origen_2013_2026.csv")

    factor_1 = b1994.loc[EMPALME_1, COLUMNAS].astype(float) / b1990.loc[EMPALME_1, COLUMNAS].astype(float)
    factor_2 = 100 / b1994.loc[EMPALME_2, COLUMNAS].astype(float)

    tramos = [
        (b1990[b1990.index < EMPALME_1], factor_1 * factor_2),
        (b1994[b1994.index < EMPALME_2], factor_2),
        (b2013, pd.Series(1.0, index=COLUMNAS)),
    ]
    partes = []
    for tramo, factor in tramos:
        parte = tramo[COLUMNAS] * factor
        parte["base_original"] = tramo["base"]
        parte["tipo_dato_origen"] = tramo["tipo_dato_origen"]
        partes.append(parte)
    serie = pd.concat(partes)

    esperado = pd.date_range(serie.index[0], serie.index[-1], freq=pd.offsets.MonthEnd())
    if not serie.index.equals(esperado):
        raise ValueError("La serie empalmada tiene meses faltantes o repetidos.")
    return serie


def graficar_ipm(serie: pd.DataFrame, ruta: Path = RUTA_FIGURA) -> Path:
    """Dibuja el IPM nacional e importado y guarda la figura."""
    import matplotlib.dates as mdates
    import matplotlib.pyplot as plt

    tinta, gris, rejilla, linea = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
    fig, ax = plt.subplots(figsize=(11, 6.2), dpi=160)
    fig.subplots_adjust(left=0.06, right=0.86, top=0.80, bottom=0.12)

    marcas = [
        (EMPALME_1, "Empalme\ndic-1998", "-"),
        (pd.Timestamp("2002-01-31"), "Metas de inflación\ndesde ene-2002", "--"),
        (EMPALME_2, "Empalme\ndic-2013", "-"),
    ]
    for fecha, texto, estilo in marcas:
        ax.axvline(fecha, color=linea, lw=1, ls=estilo, zorder=1)
        ax.text(fecha + pd.Timedelta(days=60), 149, texto, fontsize=9, color=gris, va="top")

    for columna, nombre, color in [
        ("ipm_nacional", "Nacional", "#257de0"),
        ("ipm_importado", "Importado", "#f47230"),
    ]:
        ax.plot(serie.index, serie[columna], color=color, lw=2, label=nombre, zorder=3)
        ultimo = serie[columna].iloc[-1]
        ax.plot(serie.index[-1], ultimo, "o", ms=8, color=color, mec="white", mew=2, zorder=4)
        ax.annotate(f"{nombre}  {ultimo:.1f}", (serie.index[-1], ultimo), xytext=(10, 0),
                    textcoords="offset points", va="center", fontsize=10.5, color=tinta)

    ax.set_ylim(40, 150)
    ax.set_xlim(serie.index[0] - pd.Timedelta(days=120), serie.index[-1] + pd.Timedelta(days=90))
    ax.grid(axis="y", color=rejilla, lw=0.8)
    ax.set_axisbelow(True)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.spines["bottom"].set_color(linea)
    ax.tick_params(length=0, colors=gris, labelsize=10)
    ax.tick_params(axis="x", pad=10)
    ax.xaxis.set_major_locator(mdates.YearLocator(4, month=1))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    ax.legend(loc="lower left", bbox_to_anchor=(-0.01, 1.005), ncol=2, frameon=False, labelcolor=gris)

    fig.text(0.06, 0.945, "Precios al por mayor por origen, serie empalmada",
             fontsize=15, fontweight="bold", color=tinta)
    fig.text(0.06, 0.905, "Índice dic-2013 = 100, mensual", fontsize=10.5, color=gris)
    fig.text(0.06, 0.035, "Fuente: INEI. Empalme propio. Enero y febrero de 1996, calculados "
             "a partir de los índices por sector.", fontsize=8.8, color=gris)

    ruta.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(ruta)
    plt.close(fig)
    return ruta


def main() -> None:
    serie = empalmar_ipm()
    RUTA_SERIE.parent.mkdir(parents=True, exist_ok=True)
    serie.to_csv(RUTA_SERIE, float_format="%.6f", date_format="%Y-%m-%d", lineterminator="\n")
    graficar_ipm(serie)
    print(f"{len(serie)} meses guardados en {RUTA_SERIE.relative_to(RAIZ)}")
    print(f"Figura guardada en {RUTA_FIGURA.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
