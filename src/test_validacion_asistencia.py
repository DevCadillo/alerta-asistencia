import unittest

from validacion_asistencia import validar_conteos


class PruebasValidarConteos(unittest.TestCase):
    def test_validos(self):
        for caso in [(12, 20), (0, 20), (20, 20), (0, 1), (1, 1)]:
            with self.subTest(caso=caso):
                self.assertIs(validar_conteos(*caso), True)

    def test_invalidos(self):
        casos = [(21, 20), (0, 0), (-1, 20), (0, -5), (12.5, 20),
                 (12.0, 20), (12, 20.0), ("12", 20), (12, "20"),
                 (True, 20), (1, True), (None, 20), (12, None)]
        for caso in casos:
            with self.subTest(caso=caso):
                self.assertIs(validar_conteos(*caso), False)


if __name__ == "__main__":
    unittest.main()
