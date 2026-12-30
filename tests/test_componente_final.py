import pytest
from componente import (
    RegistroAsistencia, PoliticaPorcentaje, PoliticaInasistencias,
    PoliticaCombinada, RepositorioAsistencia, ServicioAsistencia,
)
from validacion_asistencia import validar_conteos


@pytest.mark.parametrize("asistencias,total,porcentaje,faltas", [
    (12, 20, 60, 8), (15, 20, 75, 5), (0, 20, 0, 20), (20, 20, 100, 0),
])
def test_calculo(asistencias, total, porcentaje, faltas):
    registro = RegistroAsistencia("E001", asistencias, total)
    assert registro.porcentaje() == pytest.approx(porcentaje)
    assert registro.inasistencias() == faltas


@pytest.mark.parametrize("asistencias,total", [
    (-1, 20), (21, 20), (0, 0), (1, -1),
    (True, 20), (1, False), (1.5, 20), ("1", 20), (None, 20),
])
def test_rechaza_conteos_invalidos(asistencias, total):
    assert validar_conteos(asistencias, total) is False
    with pytest.raises(ValueError):
        RegistroAsistencia("E001", asistencias, total)


@pytest.mark.parametrize("codigo", ["", "  ", None, 123])
def test_rechaza_codigo_invalido(codigo):
    with pytest.raises(ValueError):
        RegistroAsistencia(codigo, 15, 20)


@pytest.mark.parametrize("asistencias,total,esperado", [
    (14,20,"ALERTA"), (15,20,"REGULAR"), (16,20,"REGULAR"),
])
def test_politica_porcentaje(asistencias,total,esperado):
    assert PoliticaPorcentaje(75).evaluar(RegistroAsistencia("E001",asistencias,total)) == esperado


@pytest.mark.parametrize("asistencias,total,esperado", [
    (14,20,"ALERTA"), (15,20,"REGULAR"), (16,20,"REGULAR"),
])
def test_politica_faltas(asistencias,total,esperado):
    assert PoliticaInasistencias(5).evaluar(RegistroAsistencia("E001",asistencias,total)) == esperado


@pytest.mark.parametrize("minimo", [-1, 101, True, "75"])
def test_rechaza_umbral_porcentaje_invalido(minimo):
    with pytest.raises(ValueError):
        PoliticaPorcentaje(minimo)


@pytest.mark.parametrize("maximo", [-1, True, 1.5, "5"])
def test_rechaza_maximo_faltas_invalido(maximo):
    with pytest.raises(ValueError):
        PoliticaInasistencias(maximo)


def test_repositorio_y_servicio():
    repo = RepositorioAsistencia()
    registro = RegistroAsistencia("E001", 12, 20)
    repo.guardar(registro)
    assert repo.obtener("E001") is registro
    politica = PoliticaCombinada([PoliticaPorcentaje(75), PoliticaInasistencias(5)])
    assert ServicioAsistencia(repo, politica).evaluar("E001") == "ALERTA"


def test_registro_inexistente():
    with pytest.raises(ValueError):
        RepositorioAsistencia().obtener("NO-EXISTE")
