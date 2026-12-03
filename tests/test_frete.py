import unittest
from src.frete import calcular_frete


class TestCalcularFrete(unittest.TestCase):

    def test_frete_ate_um_kg(self):
        self.assertEqual(calcular_frete(0.5), 10.0)

    def test_frete_acima_de_um_kg(self):
        self.assertEqual(calcular_frete(3), 20.0)

    def test_peso_invalido(self):
        with self.assertRaises(ValueError):
            calcular_frete(0)

        with self.assertRaises(ValueError):
            calcular_frete(-1)


if __name__ == "__main__":
    unittest.main()