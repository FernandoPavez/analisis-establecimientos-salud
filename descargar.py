"""Descarga los establecimientos de salud desde la API de datos.gob.cl."""
import json
import urllib.request

import pandas as pd

API = "https://datos.gob.cl/api/3/action/datastore_search"
RECURSO = "2c44d782-3365-44e3-aefb-2c8b8363a1bc"


def pedir(url):
    solicitud = urllib.request.Request(url, headers={"User-Agent": "analisis-establecimientos"})
    with urllib.request.urlopen(solicitud, timeout=60) as respuesta:
        return json.load(respuesta)


def descargar(pedir=pedir, por_pagina=1000):
    """La API entrega los registros por páginas; se piden hasta completar el total."""
    registros = []
    while True:
        url = f"{API}?resource_id={RECURSO}&limit={por_pagina}&offset={len(registros)}"
        resultado = pedir(url)["result"]
        registros.extend(resultado["records"])
        if not resultado["records"] or len(registros) >= resultado["total"]:
            return pd.DataFrame(registros)
