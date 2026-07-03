# Aprendendo pytest Dia 5

Projeto criado para aprender os fundamentos de testes em Python com **pytest**, usando uma calculadora simples e cotação de dólar como exemplo prático. Ruff e black para melhoria da qualidade do código e da legibilidade.

---

## O que foi feito

### `src/calculadora.py`

Módulo com as funções que são testadas:

| Função | O que faz |
|---|---|
| `somar(a, b)` | Retorna a soma de dois números |
| `subtrair(a, b)` | Retorna a subtração de dois números |
| `multiplicar(a, b)` | Retorna a multiplicação de dois números |
| `dividir(a, b)` | Retorna a divisão — lança `ValueError` se `b == 0` |

---

### `src/cotacaoDolar.py`

Módulo separado com as funções de cotação e conversão de moeda:

| Função | O que faz |
|---|---|
| `buscar_cotacao_dolar()` | Consulta a cotação atual do dólar em uma API externa |
| `converter_para_real(valor_dolar)` | Converte um valor em dólar para reais usando a cotação atual |

---

### `tests/test_cotacaoDolar.py`

Testes para o módulo `cotacaoDolar`. O foco aqui é praticar mock — a função `buscar_cotacao_dolar` faz uma chamada de rede real, então ela é substituída por uma versão falsa nos testes para que não dependam de internet.

**Mock com `unittest.mock`** — jeito clássico:
```python
def test_converter_para_real():
    with patch("src.cotacaoDolar.buscar_cotacao_dolar", return_value=5.0):
        assert converter_para_real(100) == 500.0
```

**Mock com `pytest-mock`** — jeito moderno, mais limpo:
```python
def test_converter_para_real_mock(mocker):
    mocker.patch("src.cotacaoDolar.buscar_cotacao_dolar", return_value=5.0)
    assert converter_para_real(100) == 500.0
```

> O caminho no `patch` precisa apontar para o módulo onde a função é **usada**, não onde ela foi definida. Por isso `"src.cotacaoDolar.buscar_cotacao_dolar"` e não `"src.calculadora.buscar_cotacao_dolar"`.

---

### `tests/conftest.py`

Arquivo especial do pytest onde ficam as **fixtures** compartilhadas entre todos os testes.

Fixtures criadas:

- `numeros` — retorna `{"a": 10, "b": 5}`, usado em testes com valores positivos
- `numeros_negativos` — retorna `{"a": -10, "b": -5}`, usado em testes com valores negativos

> Fixtures evitam repetição: você define os dados uma vez e o pytest injeta automaticamente em qualquer teste que declare o nome da fixture como parâmetro.

---

### `tests/test_calculadora.py`

Arquivo com todos os testes. Foram praticados os seguintes conceitos:

**Testes simples** — verifica o resultado de uma função com `assert`:
```python
def test_somar():
    assert somar(2, 3) == 5
```

**Teste de exceção** — garante que a função lança o erro esperado:
```python
def test_dividir_por_zero():
    with pytest.raises(ValueError):
        dividir(10, 0)
```

**Fixtures** — dados reutilizáveis injetados pelo pytest:
```python
def test_somar1(numeros):
    assert somar(numeros["a"], numeros["b"]) == 15
```

**Parametrize** — roda o mesmo teste com vários inputs de uma vez:
```python
@pytest.mark.parametrize("a, b, esperado", [
    (2, 3, 5),
    (0, 0, 0),
    (-1, -1, -2),
])
def test_somar_parametrizado(a, b, esperado):
    assert somar(a, b) == esperado
```

**Mock com `unittest.mock`** — jeito clássico de substituir uma função por uma versão falsa:
```python
def test_converter_para_real():
    with patch("src.cotacaoDolar.buscar_cotacao_dolar", return_value=5.0):
        assert converter_para_real(100) == 500.0
```

**Mock com `pytest-mock`** — jeito moderno, mais limpo:
```python
def test_converter_para_real_mock(mocker):
    mocker.patch("src.cotacaoDolar.buscar_cotacao_dolar", return_value=5.0)
    assert converter_para_real(100) == 500.0
```

---

## Ferramentas de qualidade de código

### Ruff

Linter extremamente rápido para Python. Detecta problemas de estilo, imports desnecessários, código ultrapassado, e muito mais — tudo em uma única ferramenta.

Configuração usada (`pyproject.toml`):

```toml
[tool.ruff]
line-length = 88

[tool.ruff.lint]
select = ["E", "F", "I", "UP"]
```

Categorias ativadas via `select`:

| Código | Categoria | O que verifica |
|---|---|---|
| `E` | pycodestyle errors | Erros de estilo: espaços extras, indentação errada, linhas longas |
| `F` | pyflakes | Erros lógicos: imports não usados, variáveis não definidas |
| `I` | isort | Ordem e agrupamento dos imports |
| `UP` | pyupgrade | Código antigo que pode ser atualizado para sintaxe moderna do Python |

---

### Black

Formatador de código que reescreve o seu código automaticamente no estilo padrão. Não discute estilo — só formata. O objetivo é eliminar qualquer debate sobre formatação no time.

Configuração usada:

```toml
[tool.black]
line-length = 88
target-version = ["py314"]
```

| Opção | O que faz |
|---|---|
| `line-length` | Tamanho máximo de uma linha (88 é o padrão do Black) |
| `target-version` | Versão do Python alvo — permite que o Black use sintaxe moderna quando formatar |

> O `line-length` do Ruff e do Black precisa ser o mesmo valor (88) para que os dois não entrem em conflito na hora de formatar e checar o código.

---

## Como rodar os testes

```bash
uv run pytest
```

## Como rodar o linter e o formatador

```bash
uv run ruff check .
uv run black .
```
