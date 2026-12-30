from componente import *


def main():
    repositorio = RepositorioAsistencia()
    for codigo, asistencias, esperado in [("A", 12, "ALERTA"), ("B", 15, "REGULAR"), ("C", 20, "REGULAR")]:
        registro = RegistroAsistencia(codigo, asistencias, 20)
        repositorio.guardar(registro)
        assert ServicioAsistencia(repositorio, PoliticaPorcentaje()).evaluar(codigo) == esperado
    assert ServicioAsistencia(repositorio, PoliticaInasistencias()).evaluar("A") == "ALERTA"
    assert ServicioAsistencia(repositorio, PoliticaInasistencias()).evaluar("B") == "REGULAR"
    assert ServicioAsistencia(repositorio, PoliticaPorcentaje(50)).evaluar("A") == "REGULAR"
    for operacion in (lambda: RegistroAsistencia("X", 21, 20), lambda: RegistroAsistencia("X", 0, 0), lambda: repositorio.obtener("Z")):
        try:
            operacion()
        except ValueError:
            continue
        raise AssertionError("Se esperaba ValueError")
    print("9 comprobaciones correctas")

if __name__ == "__main__":
    main()
