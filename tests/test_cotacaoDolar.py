from src.cotacaoDolar import converter_para_real
import pytest 
from unittest.mock import patch # pytest-mock — é uma forma mais moderna de fazer mocks, mais limpa que o unittest.mock

# Mock # unittest.mock — jeito antigo
def test_converter_para_real():
    # substitui buscar_cotacao_dolar por uma função falsa que retorna 5.0
    with patch("src.cotacaoDolar.buscar_cotacao_dolar", return_value=5.0):
        resultado = converter_para_real(100)
        assert resultado == 500.0

# pytest-mock — jeito moderno
def test_converter_para_real_mock(mocker):
    mocker.patch("src.cotacaoDolar.buscar_cotacao_dolar", return_value=5.0)
    resultado = converter_para_real(100)
    assert resultado == 500.0