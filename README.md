# Establecimientos de salud en Chile

Análisis de datos abiertos con Python, SQL y Power BI: descarga el registro de establecimientos de salud, lo limpia, lo carga en SQLite y responde preguntas concretas.

## Preguntas

1. ¿Cuántos establecimientos vigentes hay en cada región?
2. ¿Qué parte de cada región es pública y qué parte privada?
3. ¿Qué 15 comunas tienen menos establecimientos?
4. ¿Cuántos establecimientos con urgencia hay en cada región?
5. ¿Cuáles son los tipos de establecimiento más comunes?

## Fuente

[Establecimientos de Salud, Ministerio de Salud, datos.gob.cl](https://datos.gob.cl/dataset/establecimientos-de-salud-vigentes/resource/2c44d782-3365-44e3-aefb-2c8b8363a1bc). Licencia Creative Commons CCZero.

## Cómo correrlo

Requiere Python 3.10 o superior e internet.

```bash
pip install -r requirements.txt
python analizar.py
```

La carpeta `resultados/` queda con la base `salud.db`, los datos limpios y un CSV por pregunta.

## Qué se limpia

- El mismo estado viene con distintas mayúsculas.
- La urgencia viene como `SI`, `NO`, `No`, `No Aplica` o vacía.
- Gendarmería aparece mal escrita como "Gendamería".
- Hay espacios sobrantes en algunos textos.

Para contar se usan solo establecimientos vigentes: quedan fuera los cerrados, los programas y las unidades de atención. Las comunas sin ningún establecimiento no aparecen en los resultados.

## Tablero en Power BI

Pendiente.

## Pruebas

```bash
pip install -r requirements-dev.txt
pytest
```

Usan registros inventados, así que no necesitan internet.
