"""Modelos para estimar el traspaso cambiario (ERPT).

- `proyecciones_locales`: Jordà (2005), con interacción opcional (p. ej., dolarización).
- `erpt_acumulado`: cociente de respuestas acumuladas precios / tipo de cambio.
- TVP-VAR: pendiente (ver ia/tareas.md). Opciones: implementación propia (Primiceri, 2005; Nakajima, 2011)
  o paquetes externos en R (bvarsv) / Python.
"""

from __future__ import annotations

import pandas as pd
import statsmodels.api as sm


def proyecciones_locales(
    df: pd.DataFrame,
    y: str,
    choque: str,
    horizontes: int = 24,
    rezagos: int = 4,
    controles: list[str] | None = None,
    interaccion: str | None = None,
) -> pd.DataFrame:
    """Estima respuestas al impulso por proyecciones locales.

    Para cada h estima: y_{t+h} - y_{t-1} = a_h + b_h * choque_t (+ c_h * choque_t * interaccion_{t-1}) + rezagos + controles.
    `y` debe estar en niveles (log x100) para obtener respuestas acumuladas.
    Errores estándar Newey-West (HAC).

    Returns
    -------
    DataFrame indexado por h con columnas: coef, ee, li, ls (y coef_int, ee_int si hay interacción).
    """
    controles = controles or []
    resultados = []
    for h in range(horizontes + 1):
        datos = pd.DataFrame({"dep": df[y].shift(-h) - df[y].shift(1), "choque": df[choque]})
        if interaccion:
            datos["interaccion"] = df[interaccion].shift(1)
            datos["choque_x_int"] = df[choque] * datos["interaccion"]
        for k in range(1, rezagos + 1):
            datos[f"dy_l{k}"] = df[y].diff().shift(k)
            datos[f"choque_l{k}"] = df[choque].shift(k)
            for c in controles:
                datos[f"{c}_l{k}"] = df[c].shift(k)
        datos = datos.dropna()
        X = sm.add_constant(datos.drop(columns="dep"))
        modelo = sm.OLS(datos["dep"], X).fit(cov_type="HAC", cov_kwds={"maxlags": h + 1})
        fila = {
            "h": h,
            "coef": modelo.params["choque"],
            "ee": modelo.bse["choque"],
        }
        if interaccion:
            fila["coef_int"] = modelo.params["choque_x_int"]
            fila["ee_int"] = modelo.bse["choque_x_int"]
        resultados.append(fila)
    res = pd.DataFrame(resultados).set_index("h")
    res["li"] = res["coef"] - 1.96 * res["ee"]
    res["ls"] = res["coef"] + 1.96 * res["ee"]
    return res


def erpt_acumulado(resp_precios: pd.Series, resp_tc: pd.Series) -> pd.Series:
    """ERPT en el horizonte h = respuesta acumulada de precios / respuesta acumulada del tipo de cambio."""
    return resp_precios / resp_tc
