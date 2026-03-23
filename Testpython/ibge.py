import requests
from config import IBGE_BASE_URL


def carregar_municipios_ibge():
    url = f"{IBGE_BASE_URL}/localidades/municipios"

    try:
        response = requests.get(url)

        if response.status_code != 200:
            print(" Erro ao acessar API do IBGE")
            return []

        municipios = response.json()

        print(f" {len(municipios)} municípios carregados do IBGE")

        return municipios

    except requests.exceptions.RequestException as e:
        print(" Falha na conexão com API do IBGE")
        print(e)
        return []