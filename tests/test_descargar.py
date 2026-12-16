from descargar import descargar


def test_junta_todas_las_paginas():
    paginas = [[{"a": 1}, {"a": 2}], [{"a": 3}]]
    tabla = descargar(pedir=lambda url: {"result": {"records": paginas.pop(0), "total": 3}}, por_pagina=2)
    assert list(tabla["a"]) == [1, 2, 3]
