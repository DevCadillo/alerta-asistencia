def calcular_asistencia(asistencias, total_clases):
    if total_clases <= 0:
        raise ValueError("El total de clases debe ser mayor a cero.")

    if asistencias < 0 or asistencias > total_clases:
        raise ValueError("Cantidad de asistencias no válida.")

    return (asistencias / total_clases) * 100


def evaluar_asistencia(porcentaje):
    if porcentaje < 75:
        return "ALERTA: Baja asistencia académica"

    return "Asistencia regular"


if __name__ == "__main__":

    estudiante = "Estudiante de prueba"
    asistencias = 12
    total_clases = 20

    porcentaje = calcular_asistencia(
        asistencias, total_clases
    )

    print("===== SISTEMA DE ASISTENCIA =====")
    print("Estudiante:", estudiante)
    print("Clases asistidas:", asistencias)
    print("Total de clases:", total_clases)
    print(f"Porcentaje: {porcentaje:.2f}%")
    print("Estado:", evaluar_asistencia(porcentaje))