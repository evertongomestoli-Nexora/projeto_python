import unittest
from main import buscar_fato_aleatorio

class FakeResponse:
    def json(self):
        return {"fato": "Fato interessante de teste"}

class TestBuscarFatoAleatorio(unittest.TestCase):

    def setUp(self):
        import main
        main.requests.get = lambda url: FakeResponse()

    def test_fato_retornado(self):
        resultado = buscar_fato_aleatorio()
        self.assertEqual(resultado["fato"], "Fato interessante de teste")

    def test_retorna_dicionario(self):
        resultado = buscar_fato_aleatorio()
        self.assertIsInstance(resultado, dict)

    def test_chaves_presentes(self):
        resultado = buscar_fato_aleatorio()
        self.assertIn("fato", resultado)
        self.assertIn("data", resultado)
        self.assertIn("categoria", resultado)
        self.assertIn("sistema", resultado)

if __name__ == "__main__":
    unittest.main()
