"""Descarga de series del BCRP mediante la API de BCRPData.

Documentación de la API: https://estadisticas.bcrp.gob.pe/estadisticas/series/ayuda/api
Formato: https://estadisticas.bcrp.gob.pe/estadisticas/series/api/[códigos]/[formato]/[inicio]/[fin]
Periodos mensuales con formato 'AAAA-M' (p. ej., '2003-1').
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import requests

URL_BASE = "https://estadisticas.bcrp.gob.pe/estadisticas/series/api"
RAIZ = Path(__file__).resolve().parents[2]
DIR_RAW = RAIZ / "data" / "raw"

_MESES = {
    "Ene": 1, "Feb": 2, "Mar": 3, "Abr": 4, "May": 5, "Jun": 6,
    "Jul": 7, "Ago": 8, "Set": 9, "Sep": 9, "Oct": 10, "Nov": 11, "Dic": 12,
}


def _fecha_mensual(nombre: str) -> pd.Timestamp:
    """Convierte 'Ene.2003' (formato BCRP) en un Timestamp de fin de mes."""
    mes, anio = nombre.replace(".", " ").split()
    return pd.Timestamp(year=int(anio), month=_MESES[mes[:3].title()], day=1) + pd.offsets.MonthEnd(0)


def descargar_bcrp(codigos: str | list[str], inicio: str, fin: str, timeout: int = 60) -> pd.DataFrame:
    """Descarga una o varias series mensuales del BCRP.

    Parameters
    ----------
    codigos : código o lista de códigos BCRP (ver tabla en ia/contexto.md).
    inicio, fin : periodos en formato 'AAAA-M'.

    Returns
    -------
    DataFrame con índice de fechas (fin de mes) y una columna por serie.
    """
    if isinstance(codigos, str):
        codigos = [codigos]

    # Una consulta por código: si se piden varios juntos, la API los devuelve
    # en orden alfabético y no en el orden pedido, y las columnas quedarían mal rotuladas.
    columnas, nombres = [], {}
    for codigo in codigos:
        resp = requests.get(f"{URL_BASE}/{codigo}/json/{inicio}/{fin}", timeout=timeout)
        resp.raise_for_status()
        datos = resp.json()
        if len(datos["config"]["series"]) != 1:
            raise ValueError(f"Se esperaba una sola serie para {codigo}.")
        nombres[codigo] = datos["config"]["series"][0]["name"]
        valores = {_fecha_mensual(p["name"]): p["values"][0] for p in datos["periods"]}
        columnas.append(pd.to_numeric(pd.Series(valores, name=codigo), errors="coerce"))

    df = pd.concat(columnas, axis=1).sort_index()
    df.index.name = "fecha"
    df.attrs["nombres"] = nombres
    return df


def guardar_raw(df: pd.DataFrame, nombre: str) -> Path:
    """Guarda un DataFrame descargado en data/raw/<nombre>.csv (sin modificarlo)."""
    DIR_RAW.mkdir(parents=True, exist_ok=True)
    ruta = DIR_RAW / f"{nombre}.csv"
    df.to_csv(ruta)
    return ruta


def variacion(df: pd.DataFrame, periodos: int = 1, log: bool = True) -> pd.DataFrame:
    """Variación porcentual (log-diferencias x100 por defecto)."""
    import numpy as np

    if log:
        return 100 * np.log(df).diff(periodos)
    return 100 * df.pct_change(periodos)
