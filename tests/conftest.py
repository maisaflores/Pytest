import pytest

@pytest.fixture
def numeros():
    return {"a": 10, "b": 5}

@pytest.fixture
def numeros_negativos():
    return {"a": -10, "b": -5}