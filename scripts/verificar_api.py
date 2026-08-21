# scripts/verificar_api.py

import requests

URL = "http://uselessfacts.jsph.pl/api/v2/facts/random?language=pt"

def verificar_api():
    try:
        resposta = requests.get(URL, timeout=5)
        resposta.raise_for_status()
        print("API está online - Status:", resposta.status_code)
    except requests.Timeout:
        print("API está offline - falha na conexão")
    except requests.RequestException as e:
        if e.response is not None:
            print("API com erro - Status:", e.response.status_code)
        else:
            print("API com erro - falha desconhecida")

if __name__ == "__main__":
    verificar_api()
