from validacion_asistencia import validar_conteos

PORCENTAJE_MINIMO = 75.0
MAXIMO_INASISTENCIAS = 5


class RegistroAsistencia:
    def __init__(self, codigo: str, asistencias: int, total_clases: int):
        if not isinstance(codigo, str) or not codigo.strip():
            raise ValueError("El código no puede estar vacío")
        if not validar_conteos(asistencias, total_clases):
            raise ValueError("Cantidad de clases o asistencias inválida")
        self._codigo = codigo
        self._asistencias = asistencias
        self._total_clases = total_clases

    @property
    def codigo(self):
        return self._codigo

    def porcentaje(self):
        return self._asistencias * 100 / self._total_clases

    def inasistencias(self):
        return self._total_clases - self._asistencias


class PoliticaPorcentaje:
    def __init__(self, minimo=PORCENTAJE_MINIMO):
        if type(minimo) not in (int, float) or not 0 <= minimo <= 100:
            raise ValueError("El mínimo debe estar entre 0 y 100")
        self._minimo = minimo

    def evaluar(self, registro):
        return "ALERTA" if registro.porcentaje() < self._minimo else "REGULAR"


class PoliticaInasistencias:
    def __init__(self, maximo=MAXIMO_INASISTENCIAS):
        if type(maximo) is not int or maximo < 0:
            raise ValueError("El máximo debe ser un entero no negativo")
        self._maximo = maximo

    def evaluar(self, registro):
        return "ALERTA" if registro.inasistencias() > self._maximo else "REGULAR"


class RepositorioAsistencia:
    def __init__(self):
        self._registros = {}

    def guardar(self, registro):
        self._registros[registro.codigo] = registro

    def obtener(self, codigo):
        if codigo not in self._registros:
            raise ValueError(f"No existe el registro {codigo}")
        return self._registros[codigo]


class ServicioAsistencia:
    def __init__(self, repositorio, politica):
        self._repositorio = repositorio
        self._politica = politica

    def evaluar(self, codigo):
        registro = self._repositorio.obtener(codigo)
        return self._politica.evaluar(registro)

class PoliticaCombinada:
    def __init__(self, politicas):
        self._politicas = tuple(politicas)

        if not self._politicas:
            raise ValueError(
                "Se requiere al menos una política de asistencia"
            )

    def evaluar(self, registro):
        hay_alerta = any(
            politica.evaluar(registro) == "ALERTA"
            for politica in self._politicas
        )

        return "ALERTA" if hay_alerta else "REGULAR"