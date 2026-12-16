"""Descarga, limpia, carga a SQLite y responde las preguntas.

Uso:  python analizar.py
"""
import re
import sqlite3
from contextlib import closing
from pathlib import Path

import pandas as pd

from descargar import descargar
from limpieza import limpiar

AQUI = Path(__file__).parent

# "Vigentes" deja fuera los cerrados y también programas y unidades de atención.
VISTA = """
CREATE VIEW vigentes AS
SELECT * FROM establecimientos
WHERE estado LIKE 'Vigente%' AND ambito = 'Establecimiento de Salud'
"""


def leer_consultas(texto):
    """Separa consultas.sql según las líneas '-- nombre: ...'."""
    partes = re.split(r"^-- nombre: (\w+)\s*$", texto, flags=re.MULTILINE)
    return dict(zip(partes[1::2], partes[2::2]))


def analizar(datos, carpeta):
    carpeta = Path(carpeta)
    carpeta.mkdir(exist_ok=True)
    tabla = limpiar(datos)
    consultas = leer_consultas((AQUI / "consultas.sql").read_text(encoding="utf-8"))
    resultados = {}
    with closing(sqlite3.connect(carpeta / "salud.db")) as conexion:
        conexion.execute("DROP VIEW IF EXISTS vigentes")
        tabla.to_sql("establecimientos", conexion, index=False, if_exists="replace")
        conexion.execute(VISTA)
        for nombre, sql in consultas.items():
            resultados[nombre] = pd.read_sql_query(sql, conexion)
    # ";" y utf-8-sig hacen que Excel en español abra bien los archivos.
    for nombre, resultado in {"establecimientos": tabla, **resultados}.items():
        resultado.to_csv(carpeta / f"{nombre}.csv", sep=";", index=False, encoding="utf-8-sig")
    return resultados


def main():
    print("Descargando desde datos.gob.cl...")
    resultados = analizar(descargar(), AQUI / "resultados")
    for nombre, resultado in resultados.items():
        print(f"\n== {nombre} ==")
        print(resultado.to_string(index=False))


if __name__ == "__main__":
    main()
