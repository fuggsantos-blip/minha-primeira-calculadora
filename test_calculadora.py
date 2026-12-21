import unittest

from calculadora import calcular


class TestCalculadora(unittest.TestCase):
    def test_operacoes_basicas(self):
        self.assertEqual(calcular("2 + 3"), 5)
        self.assertEqual(calcular("10 - 4"), 6)
        self.assertEqual(calcular("6 * 7"), 42)
        self.assertEqual(calcular("9 / 2"), 4.5)

    def test_precedencia_e_parenteses(self):
        self.assertEqual(calcular("2 + 3 * 4"), 14)
        self.assertEqual(calcular("(2 + 3) * 4"), 20)

    def test_simbolos_alternativos(self):
        self.assertEqual(calcular("6 × 3 ÷ 2"), 9)
        self.assertEqual(calcular("2 ^ 10"), 1024)
        self.assertEqual(calcular("1,5 + 1,5"), 3)

    def test_negativos(self):
        self.assertEqual(calcular("-5 + 2"), -3)

    def test_arredondamento_de_float(self):
        self.assertEqual(calcular("0,1 + 0,2"), 0.3)

    def test_divisao_por_zero(self):
        with self.assertRaisesRegex(ValueError, "Divisão por zero"):
            calcular("1 / 0")

    def test_expressao_invalida(self):
        for texto in ["2 +", "abc", "", "__import__('os')", "2 ** 99999"]:
            with self.assertRaises(ValueError):
                calcular(texto)


if __name__ == "__main__":
    unittest.main()
