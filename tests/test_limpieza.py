from ejemplo import DATOS
from limpieza import limpiar


def test_unifica_textos():
    tabla = limpiar(DATOS)
    assert tabla["estado"].nunique() == 2
    assert list(tabla["urgencia"]) == ["Sí", "No", "Sí", "Sin dato"]
    assert tabla["nombre"].iloc[0] == "Centro 1"
