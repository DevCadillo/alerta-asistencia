from componente import (RegistroAsistencia, PoliticaPorcentaje,
                        PoliticaInasistencias, RepositorioAsistencia,
                        ServicioAsistencia)


def main():
    repositorio = RepositorioAsistencia()
    registro = RegistroAsistencia("E001", 12, 20)
    repositorio.guardar(registro)
    print(f"Estudiante: {registro.codigo} | Asistencia: {registro.porcentaje():.2f}%")
    for politica in (PoliticaPorcentaje(), PoliticaInasistencias()):
        servicio = ServicioAsistencia(repositorio, politica)
        print(f"{type(politica).__name__}: {servicio.evaluar(registro.codigo)}")


if __name__ == "__main__":
    main()
