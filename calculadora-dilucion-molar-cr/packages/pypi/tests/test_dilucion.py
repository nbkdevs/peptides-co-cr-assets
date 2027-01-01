import unittest
from calculadora_dilucion_molar_cr import calcular_dilucion, dilucion_seriada, mg_por_ml_a_micromolar, micromolar_a_mg_por_ml, calcular_solucion_madre

class TestDilucion(unittest.TestCase):
    def test_all(self):
        self.assertEqual(calcular_dilucion(10, 2, 5)["volumen_madre_ml"], 1.0)
        self.assertEqual(dilucion_seriada(100, 2, 3)[-1]["concentracion"], 12.5)
        self.assertEqual(mg_por_ml_a_micromolar(1.0, 1000.0), 1000.0)
        self.assertEqual(micromolar_a_mg_por_ml(1000.0, 1000.0), 1.0)
        self.assertEqual(calcular_solucion_madre(5.0, 2.0, 1000.0)["molar_mm"], 2.5)

if __name__ == "__main__":
    unittest.main()
