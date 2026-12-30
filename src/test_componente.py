import unittest

from componente import (RegistroAsistencia, PoliticaPorcentaje,
                        PoliticaInasistencias)

# Datos ficticios. Los umbrales 75 % y 5 faltas son valores de ejemplo.


class PruebasRegistro(unittest.TestCase):
    def test_normal(self):
        registro = RegistroAsistencia("E001", 12, 20)
        self.assertEqual(registro.porcentaje(), 60.0)
        self.assertEqual(registro.inasistencias(), 8)

    def test_limites_validos(self):
        self.assertEqual(RegistroAsistencia("E001", 0, 20).porcentaje(), 0.0)
        self.assertEqual(RegistroAsistencia("E001", 20, 20).porcentaje(), 100.0)
        self.assertEqual(RegistroAsistencia("E001", 1, 1).porcentaje(), 100.0)

    def test_invalidos(self):
        casos = [("E001", 21, 20), ("E001", -1, 20), ("E001", 0, 0),
                 ("", 1, 2), ("   ", 1, 2), (None, 1, 2),
                 ("E001", 12.5, 20), ("E001", 12, 20.7),
                 ("E001", True, True), ("E001", "12", 20),
                 ("E001", 12, None)]
        for caso in casos:
            with self.subTest(caso=caso):
                with self.assertRaises(ValueError):
                    RegistroAsistencia(*caso)


class PruebasPoliticas(unittest.TestCase):
    def evaluar(self, politica, asistencias):
        return politica.evaluar(RegistroAsistencia("E001", asistencias, 20))

    def test_porcentaje_en_el_umbral(self):
        self.assertEqual(self.evaluar(PoliticaPorcentaje(), 14), "ALERTA")
        self.assertEqual(self.evaluar(PoliticaPorcentaje(), 15), "REGULAR")

    def test_inasistencias_en_el_umbral(self):
        self.assertEqual(self.evaluar(PoliticaInasistencias(), 15), "REGULAR")
        self.assertEqual(self.evaluar(PoliticaInasistencias(), 14), "ALERTA")

    def test_minimo_invalido(self):
        for minimo in (-1, 101, float("nan"), True, "75", None):
            with self.subTest(minimo=minimo):
                with self.assertRaises(ValueError):
                    PoliticaPorcentaje(minimo)

    def test_maximo_invalido(self):
        for maximo in (-1, 5.5, float("nan"), True, "5", None):
            with self.subTest(maximo=maximo):
                with self.assertRaises(ValueError):
                    PoliticaInasistencias(maximo)


if __name__ == "__main__":
    unittest.main()
