import unittest
from calculadora import Calculadora


# ISSO precisa ser instalado:
# pip install unittest-xml-reporting
# pip install coverage
# USE um desses códigos para executar os casos de teste
# py -m unittest discover -v
# py -m unittest teste_calculadora.py

class TestCalculadora(unittest.TestCase):
    def test_soma(self):
        self.assertEqual(Calculadora.soma(3, 2), 5)
        self.assertEqual(Calculadora.soma(-1, 1), 0)
        


if __name__ == '__main__':
    unittest.main()




    