from projeto_aula.fatos import buscar_fato_aleatorio

def test_buscar_fato_aleatorio():
    resultado = buscar_fato_aleatorio()
    assert "fato" in resultado
    assert "data" in resultado
    assert isinstance(resultado["fato"], str)
    assert isinstance(resultado["data"], str)
