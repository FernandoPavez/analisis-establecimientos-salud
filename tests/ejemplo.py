"""Registros inventados que imitan el desorden de los datos reales."""
import pandas as pd


def registro(codigo, estado, sistema, urgencia, ambito="Establecimiento de Salud", comuna="Arica"):
    return {
        "EstablecimientoCodigo": codigo, "EstablecimientoGlosa": f"Centro  {codigo} ",
        "RegionCodigo": "15", "RegionGlosa": "Arica Parinacota", "ComunaGlosa": comuna,
        "TipoEstablecimientoGlosa": "Posta", "AmbitoFuncionamiento": ambito,
        "TipoSistemaSaludGlosa": sistema, "EstadoFuncionamiento": estado,
        "TieneServicioUrgencia": urgencia,
    }


DATOS = pd.DataFrame([
    registro("1", "Vigente en Operación Habitual", "Público", "SI"),
    registro("2", "Vigente en operación habitual", "Privado", "No"),
    registro("3", "Cerrado", "Público", "SI"),
    registro("4", "Vigente en Operación Habitual", "Público", None, ambito="Programa de Atención"),
])
