"""Validación de los conteos de asistencia."""


def validar_conteos(asistencias, total_clases):
    """Indica si los conteos permiten calcular el porcentaje de asistencia.

    Ambos valores deben ser enteros (no se aceptan booleanos, decimales
    ni texto), con total_clases > 0 y 0 <= asistencias <= total_clases.
    """
    if type(asistencias) is not int or type(total_clases) is not int:
        return False
    return total_clases > 0 and 0 <= asistencias <= total_clases
