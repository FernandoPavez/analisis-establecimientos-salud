"""Ordena los datos antes de analizarlos."""
import pandas as pd

COLUMNAS = {
    "EstablecimientoCodigo": "codigo",
    "EstablecimientoGlosa": "nombre",
    "RegionCodigo": "region_codigo",
    "RegionGlosa": "region",
    "ComunaGlosa": "comuna",
    "TipoEstablecimientoGlosa": "tipo",
    "AmbitoFuncionamiento": "ambito",
    "TipoSistemaSaludGlosa": "sistema",
    "EstadoFuncionamiento": "estado",
    "TieneServicioUrgencia": "urgencia",
}


def limpiar(datos):
    tabla = datos[list(COLUMNAS)].rename(columns=COLUMNAS).copy()
    for columna in tabla.columns:
        # Quita espacios repetidos o sobrantes y rellena los vacíos.
        texto = tabla[columna].fillna("").astype(str).str.split().str.join(" ")
        tabla[columna] = texto.replace("", "Sin dato")
    # El mismo estado viene escrito con distintas mayúsculas.
    tabla["estado"] = tabla["estado"].str.capitalize()
    # La urgencia viene como "SI", "NO", "No", "No Aplica" o vacía.
    tabla["urgencia"] = tabla["urgencia"].str.upper().map({"SI": "Sí", "NO": "No"}).fillna("Sin dato")
    tabla["sistema"] = tabla["sistema"].replace("Gendamería", "Gendarmería")
    return tabla.drop_duplicates(subset="codigo")
