from src.calculadora import somar, subtrair, dividir, multiplicar
import pytest 
from unittest.mock import patch # pytest-mock — é uma forma mais moderna de fazer mocks, mais limpa que o unittest.mock


def test_somar():
    resultado = somar(2, 3)
    assert resultado == 5

def test_subtracao():
    resultado = subtrair(6, 7)
    assert resultado == -1

def test_multiplicar_zero():
    resultado = multiplicar(2,0)
    assert resultado == 0

def test_multiplicar():
    resultado = multiplicar(7,9)
    assert resultado == 63

def test_dividir():
    resultado = dividir(6,3)
    assert resultado == 2

def test_dividir_por_zero():
    with pytest.raises(ValueError):
        dividir(10, 0)

# @pytest.fixture ## defini os dados uma vez só e reutiliza em todos os testes
##def numeros():
    ##return {"a": 10, "b": 5}

def test_somar1(numeros):
    assert somar(numeros["a"], numeros["b"]) == 15

def test_subtrair1(numeros):
    assert subtrair(numeros["a"], numeros["b"]) == 5

def test_multiplicar1(numeros):
    assert multiplicar(numeros["a"], numeros["b"]) == 50

def test_dividir1(numeros):
    assert dividir(numeros["a"], numeros["b"]) == 2

def test_somar_n(numeros_negativos):
    assert somar(numeros_negativos["a"], numeros_negativos["b"]) == -15

def test_subtrair_n(numeros_negativos):
    assert subtrair(numeros_negativos["a"], numeros_negativos["b"]) == -5

def test_multiplicar_n(numeros_negativos):
    assert multiplicar(numeros_negativos["a"], numeros_negativos["b"]) == 50

def test_dividir_n(numeros_negativos):
    assert dividir(numeros_negativos["a"], numeros_negativos["b"]) == 2

@pytest.mark.parametrize("a, b, esperado", [ ## vários inputs de uma vez
    (2, 3, 5),      # caso 1
    (0, 0, 0),      # caso 2
    (-1, -1, -2),   # caso 3
    (100, 200, 300) # caso 4
])
def test_somar_parametrizado(a, b, esperado):
    assert somar(a, b) == esperado



