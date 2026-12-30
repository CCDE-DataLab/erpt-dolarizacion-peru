"""Dolarización del crédito al sector privado, a tipo de cambio corriente y constante.

La versión constante valora todos los saldos en dólares con un mismo tipo de cambio,
de modo que solo cambia cuando cambian los saldos:

    100 x (1 - crédito en moneda nacional / crédito total a tipo de cambio constante)

El BCRP renueva cada año el tipo de cambio constante y recalcula toda la serie. Por eso
los códigos PN00496MM y PN00505MM deben venir siempre de la misma descarga.

Uso, desde la raíz del repositorio:
    python -m src.erpt.dolarizacion
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[2]
RUTA_BCRP = RAIZ / "data" / "raw" / "bcrp_mensual.csv"
RUTA_SERIE = RAIZ / "data" / "processed" / "dolarizacion_credito.csv"
RUTA_FIGURA = RAIZ / "resultados" / "figuras" / "dolarizacion_credito.png"

CREDITO_MN = "PN00496MM"        # crédito en moneda nacional, millones de soles
CREDITO_TOTAL = "PN00505MM"     # crédito total a tipo de cambio constante, millones de soles
COEF_CORRIENTE = "PN00511MM"    # coeficiente de dolarización a tipo de cambio corriente, %
TC_FIN = "PN01216PM"            # tipo de cambio bancario de fin de periodo, soles por dólar


def _leer() -> pd.DataFrame:
    columnas = ["fecha", CREDITO_MN, CREDITO_TOTAL, COEF_CORRIENTE, TC_FIN]
    return pd.read_csv(RUTA_BCRP, usecols=columnas, parse_dates=["fecha"], index_col="fecha")


def tipo_cambio_implicito(datos: pd.DataFrame) -> pd.Series:
    """Despeja el tipo de cambio constante que usó el BCRP en cada mes.

    Si las series son coherentes entre sí, el resultado es casi igual en todos los meses.
    """
    coef = datos[COEF_CORRIENTE] / 100
    credito_dolares = datos[CREDITO_MN] * coef / (1 - coef) / datos[TC_FIN]
    return (datos[CREDITO_TOTAL] - datos[CREDITO_MN]) / credito_dolares


def calcular_dolarizacion(datos: pd.DataFrame | None = None) -> pd.DataFrame:
    """Devuelve los coeficientes corriente y constante, en porcentaje."""
    datos = _leer() if datos is None else datos

    esperado = pd.date_range(datos.index[0], datos.index[-1], freq=pd.offsets.MonthEnd())
    if not datos.index.equals(esperado):
        raise ValueError("Hay meses faltantes o repetidos.")
    if datos.isna().any().any():
        raise ValueError("Hay datos vacíos en las series de crédito o tipo de cambio.")
    if not (datos[CREDITO_MN] < datos[CREDITO_TOTAL]).all():
        raise ValueError("El crédito en moneda nacional supera al crédito total.")
    implicito = tipo_cambio_implicito(datos)
    if ((implicito / implicito.median() - 1).abs() > 0.02).any():
        raise ValueError("El tipo de cambio constante varía entre meses: "
                         "las series de crédito podrían venir de descargas distintas.")

    return pd.DataFrame({
        "dolarizacion_corriente": datos[COEF_CORRIENTE],
        "dolarizacion_constante": 100 * (1 - datos[CREDITO_MN] / datos[CREDITO_TOTAL]),
    })


def graficar_dolarizacion(serie: pd.DataFrame, ruta: Path = RUTA_FIGURA) -> Path:
    """Dibuja ambos coeficientes desde 1996 y guarda la figura."""
    import matplotlib.dates as mdates
    import matplotlib.pyplot as plt

    serie = serie.loc["1996":]
    tinta, gris, rejilla, linea = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
    fig, ax = plt.subplots(figsize=(11, 6.2), dpi=160)
    fig.subplots_adjust(left=0.06, right=0.85, top=0.80, bottom=0.12)

    metas = pd.Timestamp("2002-01-31")
    ax.axvline(metas, color=linea, lw=1, ls="--", zorder=1)
    ax.text(metas + pd.Timedelta(days=60), 98, "Metas de inflación\ndesde ene-2002",
            fontsize=9, color=gris, va="top")

    for columna, nombre, color, dy in [
        ("dolarizacion_constante", "Constante", "#257de0", -9),
        ("dolarizacion_corriente", "Corriente", "#f47230", 9),
    ]:
        ax.plot(serie.index, serie[columna], color=color, lw=2, zorder=3,
                label=f"A tipo de cambio {nombre.lower()}")
        ultimo = serie[columna].iloc[-1]
        ax.annotate(f"{nombre}  {ultimo:.1f}%", (serie.index[-1], ultimo), xytext=(10, dy),
                    textcoords="offset points", va="center", fontsize=10.5, color=tinta)

    ax.set_ylim(0, 100)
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

    fig.text(0.06, 0.945, "Dolarización del crédito al sector privado",
             fontsize=15, fontweight="bold", color=tinta)
    fig.text(0.06, 0.905, "Porcentaje del crédito total, mensual", fontsize=10.5, color=gris)
    fig.text(0.06, 0.035, "Fuente: BCRP. La versión constante es cálculo propio y valora todos los "
             "saldos en dólares con un mismo tipo de cambio.", fontsize=8.8, color=gris)

    ruta.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(ruta)
    plt.close(fig)
    return ruta


def main() -> None:
    datos = _leer()
    serie = calcular_dolarizacion(datos)
    RUTA_SERIE.parent.mkdir(parents=True, exist_ok=True)
    serie.to_csv(RUTA_SERIE, float_format="%.6f", date_format="%Y-%m-%d", lineterminator="\n")
    graficar_dolarizacion(serie)
    print(f"Tipo de cambio constante implícito: {tipo_cambio_implicito(datos).median():.2f} soles por dólar")
    print(f"{len(serie)} meses guardados en {RUTA_SERIE.relative_to(RAIZ)}")
    print(f"Figura guardada en {RUTA_FIGURA.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
