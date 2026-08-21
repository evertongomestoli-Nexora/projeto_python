import requests
from datetime import datetime

def buscar_fato_aleatorio() -> dict:
    resposta = requests.get(
        "https://uselessfacts.jsph.pl/api/v2/facts/random?language=pt-br"
    )
    return {
        "fato": resposta.json()["text"],
        "data": datetime.now().isoformat(),
    }
