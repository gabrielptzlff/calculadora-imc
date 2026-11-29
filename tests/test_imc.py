import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from imc import calcular_imc, classificar_imc


class TestCalculoIMC(unittest.TestCase):
    def test_calculo_basico(self):
        self.assertAlmostEqual(calcular_imc(70, 1.75), 22.857, places=3)

    def test_peso_invalido(self):
        with self.assertRaises(ValueError):
            calcular_imc(0, 1.75)

    def test_altura_invalida(self):
        with self.assertRaises(ValueError):
            calcular_imc(70, 0)


class TestClassificacaoIMC(unittest.TestCase):
    def test_faixas(self):
        casos = {
            17.0: "Abaixo do peso",
            18.5: "Peso normal",
            24.9: "Peso normal",
            25.0: "Sobrepeso",
            29.9: "Sobrepeso",
            30.0: "Obesidade grau I",
            35.0: "Obesidade grau II",
            40.0: "Obesidade grau III",
            55.0: "Obesidade grau III",
        }
        for imc, esperado in casos.items():
            with self.subTest(imc=imc):
                self.assertEqual(classificar_imc(imc), esperado)


if __name__ == "__main__":
    unittest.main()
