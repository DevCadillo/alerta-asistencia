import unittest

from componente import RegistroAsistencia, PoliticaPorcentaje
from validacion_asistencia import validar_conteos


class PruebasActividad3(unittest.TestCase):
    def comprobar(self, casos, esperado):
        for asistencias, total in casos:
            with self.subTest(asistencias=asistencias, total=total):
                self.assertIs(validar_conteos(asistencias, total), esperado)

    def test_casos_normales(self):
        self.comprobar([(12, 20), (15, 20)], True)

    def test_casos_limite_validos(self):
        self.comprobar([(0, 20), (20, 20), (0, 1), (1, 1)], True)

    def test_fuera_de_rango(self):
        self.comprobar([(21, 20), (2, 1), (0, 0)], False)

    def test_valores_negativos(self):
        self.comprobar([(-1, 20), (0, -1), (-5, -5)], False)

    def test_booleanos(self):
        self.comprobar([(True, 20), (False, 20), (1, True), (0, False)], False)

    def test_decimales(self):
        self.comprobar([(12.5, 20), (12.0, 20), (12, 20.0)], False)

    def test_cadenas_de_texto(self):
        self.comprobar([("12", 20), (12, "20"), ("", 20)], False)

    def test_valores_nulos(self):
        self.comprobar([(None, 20), (12, None), (None, None)], False)

    def test_umbral_sin_error_de_redondeo(self):
        registro = RegistroAsistencia("E001", 29, 50)
        self.assertEqual(PoliticaPorcentaje(58).evaluar(registro), "REGULAR")


if __name__ == "__main__":
    unittest.main()
