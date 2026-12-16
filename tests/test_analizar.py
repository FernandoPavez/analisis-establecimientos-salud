from analizar import analizar
from ejemplo import DATOS


def test_cuenta_solo_establecimientos_vigentes(tmp_path):
    resultados = analizar(DATOS, tmp_path)
    assert resultados["por_region"]["establecimientos"].tolist() == [2]
    assert resultados["publico_privado_por_region"]["porcentaje_publico"].tolist() == [50.0]
    assert len(resultados) == 5
    assert (tmp_path / "establecimientos.csv").exists()
    analizar(DATOS, tmp_path)  # se puede volver a correr
