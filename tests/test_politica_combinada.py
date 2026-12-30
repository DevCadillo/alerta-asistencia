import pytest
import componente

from componente import (
    RegistroAsistencia,
    PoliticaPorcentaje,
    PoliticaInasistencias,
)


@pytest.mark.parametrize(
    "asistencias,total,esperado",
    [
        (15, 20, "REGULAR"),
        (30, 40, "ALERTA"),
        (3, 5, "ALERTA"),
        (8, 20, "ALERTA"),
    ],
)
def test_evaluacion_combinada(asistencias, total, esperado):
    politica = componente.PoliticaCombinada([
        PoliticaPorcentaje(75),
        PoliticaInasistencias(5),
    ])

    registro = RegistroAsistencia(
        "E001", asistencias, total
    )

    assert politica.evaluar(registro) == esperado

def test_rechaza_lista_vacia():
    with pytest.raises(ValueError):
        componente.PoliticaCombinada([])