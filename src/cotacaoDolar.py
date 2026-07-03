import requests
def buscar_cotacao_dolar() -> float:
    resposta = requests.get("https://api.exchangerate-api.com/v4/latest/USD")
    dados = resposta.json()
    return dados["rates"]["BRL"]


def converter_para_real(valor_dolar: float) -> float:
    cotacao = buscar_cotacao_dolar()
    return valor_dolar * cotacao


def funcao_feia(x, y, z):
    resultado = x + y + z
    return resultado