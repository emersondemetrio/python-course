# Testes

> **Em uma frase:** um teste é um pedacinho de código que roda o seu código e confere se o resultado é o que você esperava, para o computador avisar você quando algo quebrar.

**Tempo:** cerca de 60 minutos · **Você precisa de:** [uv e ruff](03-uv-e-ruff.md) e [Exceções](02-excecoes.md) · **Ao final você vai saber:** usar `assert`, escrever um arquivo de testes, rodar com `uv run pytest`, ler um teste que falhou e testar que um erro acontece

## Por que importa

Como você sabe que o seu programa funciona? Até agora, você rodava, digitava algumas entradas e olhava a tela. Isso funciona uma vez. Mas cada vez que você muda alguma coisa, teria que conferir tudo de novo na mão, e você vai esquecer alguma coisa. Os testes fazem essa conferência por você, em um segundo, quantas vezes você quiser. Eles também dão coragem: você pode melhorar seu código, rodar os testes e saber na hora se quebrou alguma coisa. No projeto final deste curso, os testes vão proteger as partes que você construiu no começo enquanto você acrescenta as novas.

## Analogia

Pense numa ceramista que acabou de acertar a receita de um esmalte. Antes de usar numa fornada inteira, ela confere numa plaquinha de teste: a cor ficou certa? Escorreu? Rachou? Ela tem uma pequena lista de conferência e passa por ela toda vez que muda a receita, mesmo que só um pouquinho.

Um arquivo de testes é essa lista de conferência, escrita em Python. Cada teste é um item: "com 2 xícaras de farinha, a conversão deve dar 240 gramas". O `pytest` é o assistente que passa pela lista inteira e diz quais itens passaram e quais falharam.

## A ideia, passo a passo

### `assert`: o menor teste possível

`assert` (afirmar, em inglês) é uma palavra do Python que quer dizer "tenho certeza de que isto é verdade". Se for verdade, nada acontece. Se for falso, o Python lança um `AssertionError`.

```python
def com_imposto(preco):
    return round(preco * 1.10, 2)

assert com_imposto(10) == 11.0
assert com_imposto(0) == 0
print("Todas as conferências passaram")
```

Saída:

```text
Todas as conferências passaram
```

Agora imagine que alguém troca `1.10` por `1.01` sem querer:

<!-- error -->
```python
def com_imposto(preco):
    return round(preco * 1.01, 2)

assert com_imposto(10) == 11.0
print("Todas as conferências passaram")
```

```text
Traceback (most recent call last):
AssertionError
```

O programa parou bem na conferência quebrada. O engano foi pego pelo computador, e não por um cliente.

Você pode acrescentar uma mensagem depois de uma vírgula, para explicar o que deu errado:

<!-- error -->
```python
total = 10 + 10
assert total == 30, f"esperava 30, veio {total}"
```

```text
Traceback (most recent call last):
AssertionError: esperava 30, veio 20
```

### Por que não usar só `print`?

Com `print`, **você** tem que olhar a saída e decidir se está certa. Com `assert`, a resposta esperada está escrita no código, e quem decide é o **computador**. Você só precisa olhar quando algo falha. Esse é todo o sentido de um teste.

### pytest: uma ferramenta para rodar muitos testes

Escrever linhas de `assert` no final do arquivo funciona, mas vira bagunça. O `pytest` é uma biblioteca que organiza isso. É a ferramenta de testes mais popular do Python.

O `pytest` não vem com o Python. É uma ferramenta para você, quem desenvolve, então você adiciona no seu projeto com uv usando `--dev` (você aprendeu isso em [uv e ruff](03-uv-e-ruff.md)). No terminal, dentro da pasta do projeto:

```powershell
uv add --dev pytest
```

### Escrevendo testes para o pytest

Imagine um projeto com uv, criado com `uv init loja` como na lição anterior, com este código (os arquivos que o `uv init` fez, como o `pyproject.toml`, ficaram de fora do desenho):

<!-- no-verify -->
```text
loja/
├── precos.py
└── test_precos.py
```

<!-- no-verify -->
```python
# precos.py
def com_imposto(preco):
    return round(preco * 1.10, 2)

def aplicar_desconto(preco, porcentagem):
    if porcentagem < 0 or porcentagem > 100:
        raise ValueError("a porcentagem precisa estar entre 0 e 100")
    return preco - preco * porcentagem / 100
```

Os testes vão num arquivo separado. O pytest encontra os testes pelo **nome**, então siga estas regras à risca:

- O nome do **arquivo** de testes começa com `test_`: `test_precos.py`.
- O nome de cada **função** de teste começa com `test_`: `def test_desconto_de_metade():`.
- Dentro de cada teste, use `assert`.

<!-- no-verify -->
```python
# test_precos.py
from precos import com_imposto, aplicar_desconto

def test_com_imposto_soma_dez_por_cento():
    assert com_imposto(10) == 11.0

def test_desconto_de_metade():
    assert aplicar_desconto(80, 50) == 40

def test_desconto_zero_nao_muda_nada():
    assert aplicar_desconto(80, 0) == 80
```

Dê aos testes nomes compridos e descritivos. Quando um falhar, o nome diz o que quebrou sem você precisar ler o código.

O `test_` no começo tem que ser em inglês, porque é assim que o pytest procura. O resto do nome pode ser em português.

### Rodando os testes

No terminal, dentro da pasta `loja`, digite `uv run pytest`:

```console
PS C:\Users\voce\Projetos\loja> uv run pytest
============================= test session starts ==============================
collected 3 items

test_precos.py ...                                                       [100%]

============================== 3 passed in 0.02s ===============================
```

Cada ponto `.` é um teste que passou. O pytest achou o arquivo e as três funções sozinho, porque os nomes começam com `test_`. A última linha diz "3 passaram".

Acrescente `-v` (de *verbose*, detalhado) para ver cada teste pelo nome:

```console
PS C:\Users\voce\Projetos\loja> uv run pytest -v
test_precos.py::test_com_imposto_soma_dez_por_cento PASSED               [ 33%]
test_precos.py::test_desconto_de_metade PASSED                           [ 66%]
test_precos.py::test_desconto_zero_nao_muda_nada PASSED                  [100%]

============================== 3 passed in 0.02s ===============================
```

### Quando um teste falha

Agora quebre o `com_imposto` de propósito (troque `1.10` por `1.01`) e rode de novo:

```console
PS C:\Users\voce\Projetos\loja> uv run pytest
collected 3 items

test_precos.py F..                                                       [100%]

=================================== FAILURES ===================================
_____________________ test_com_imposto_soma_dez_por_cento ______________________

    def test_com_imposto_soma_dez_por_cento():
>       assert com_imposto(10) == 11.0
E       assert 10.1 == 11.0
E        +  where 10.1 = com_imposto(10)

test_precos.py:4: AssertionError
=========================== short test summary info ============================
FAILED test_precos.py::test_com_imposto_soma_dez_por_cento - assert 10.1 == 11.0
========================= 1 failed, 2 passed in 0.02s ==========================
```

Como ler:

- `F..`: o primeiro teste **F**alhou (*failed*), os outros dois passaram.
- A seta `>` aponta para a linha que falhou.
- `assert 10.1 == 11.0`: o pytest mostra os valores **de verdade**. O `com_imposto(10)` devolveu `10.1`, mas você esperava `11.0`.
- A última linha é o resumo: 1 falhou, 2 passaram.

Agora você sabe exatamente onde olhar. Conserte o código, rode de novo e veja tudo passar.

### Testando que um erro acontece: `pytest.raises`

Às vezes o comportamento certo **é** uma exceção. O `aplicar_desconto(80, 150)` deveria lançar `ValueError`, porque um desconto de 150% não faz sentido. Para testar isso, use o `pytest.raises` com `with`:

<!-- no-verify -->
```python
# test_precos.py
import pytest
from precos import aplicar_desconto

def test_desconto_acima_de_100_e_erro():
    with pytest.raises(ValueError):
        aplicar_desconto(80, 150)
```

Leia assim: "dentro deste bloco, eu espero um `ValueError`". Se o erro acontecer, o teste passa. Se a função devolver um valor normalmente, o teste falha, porque você esperava um erro e ele não veio.

### Vários casos de uma vez: `parametrize` (rapidinho)

Quando você quer conferir a mesma função com muitas entradas, não precisa escrever um teste por entrada. O `pytest.mark.parametrize` roda um teste várias vezes, com valores diferentes:

<!-- no-verify -->
```python
import pytest
from precos import aplicar_desconto

@pytest.mark.parametrize("preco, porcentagem, esperado", [
    (100, 10, 90),
    (100, 50, 50),
    (80, 25, 60),
    (80, 0, 80),
])
def test_aplicar_desconto(preco, porcentagem, esperado):
    assert aplicar_desconto(preco, porcentagem) == esperado
```

A linha que começa com `@` se chama **decorador**. Você ainda não precisa entender decoradores. Leia só assim: "rode este teste quatro vezes, uma para cada linha, preenchendo `preco`, `porcentagem` e `esperado` com os valores da linha". O pytest vai mostrar 4 testes.

### O que testar

Uma boa lista para começar, para cada função:

1. Um caso **normal**: `aplicar_desconto(80, 50) == 40`.
2. Um caso de **limite**, nas bordas: `aplicar_desconto(80, 0)`, `aplicar_desconto(80, 100)`, uma lista vazia, um texto vazio.
3. Uma entrada **errada**, que deveria lançar um erro: `aplicar_desconto(80, 150)`.

Teste o que a função **faz** (o resultado), e não como ela faz. Assim você pode reescrever o miolo da função, e os testes continuam dizendo se o resultado está certo.

## Erros comuns

### O arquivo ou a função de teste não começa com `test_`

```console
PS C:\Users\voce\Projetos\loja> uv run pytest
collected 0 items

============================ no tests ran in 0.01s =============================
```

"collected 0 items" (nenhum item coletado) quer dizer que o pytest não achou nenhum teste. Confira os nomes: o arquivo tem que ser `test_alguma_coisa.py` e cada função tem que ser `def test_alguma_coisa():`. Um arquivo chamado `precos_test.py` também funciona, mas `testes_precos.py` ou `conferir_precos.py` não.

### Comparar com `=` no lugar de `==`

<!-- error -->
```python
assert 1 + 1 = 2
```

```text
    assert 1 + 1 = 2
                 ^
SyntaxError: invalid syntax
```

O `=` guarda um valor, o `==` compara. Em testes você sempre compara: `assert 1 + 1 == 2`.

### Chamar a função fora do `pytest.raises`

<!-- no-verify -->
```python
def test_desconto_acima_de_100_e_erro():
    resultado = aplicar_desconto(80, 150)
    with pytest.raises(ValueError):
        print(resultado)
```

O `ValueError` é lançado na primeira linha, **antes** de chegar no `with pytest.raises`, então o teste quebra no lugar de passar. A chamada que deveria falhar tem que estar **dentro** do bloco `with`.

### `pytest` não é reconhecido

```console
PS C:\Users\voce\Projetos\loja> pytest
pytest : The term 'pytest' is not recognized as the name of a cmdlet, function, script file, or operable program.
```

O pytest está instalado dentro da `.venv` do projeto, e o terminal sozinho não olha lá. **Solução:** sempre comece com `uv run pytest`, que roda dentro do projeto. Se aí o uv disser que não acha o `pytest`, adicione antes com `uv add --dev pytest`.

## Exercícios

### Preveja a saída

#### Exercício 1: Quais asserts passam?

Quais destas linhas lançam um `AssertionError`?

<!-- no-verify -->
```python
assert 2 * 3 == 6
assert "chá".upper() == "Chá"
assert len([1, 2, 3]) == 3
assert 10 / 4 == 2
```

<details>
<summary>Ver resposta</summary>

A linha 2 e a linha 4 falham.

- `"chá".upper()` é `"CHÁ"`, e não `"Chá"`.
- `10 / 4` é `2.5`, e não `2`.

Rodando de verdade, o Python para no **primeiro** assert que falha (linha 2) e nunca confere a linha 4. É por isso que o pytest, que roda cada função de teste separada, é mais útil: ele mostra todas as falhas de uma vez.

</details>

#### Exercício 2: Leia o relatório

Você roda o pytest e vê isto. Quantos testes rodaram? Qual falhou, e o que a função devolveu de verdade?

```console
test_temperaturas.py .F.                                                 [100%]
...
FAILED test_temperaturas.py::test_ponto_de_congelamento - assert 0.0 == 32
========================= 1 failed, 2 passed in 0.01s ==========================
```

<details>
<summary>Ver resposta</summary>

Rodaram três testes (`.F.`): o segundo falhou. É o `test_ponto_de_congelamento`. A função devolveu `0.0`, mas o teste esperava `32`. Talvez a função de conversão tenha esquecido de somar 32, ou o teste chamou a função errada.

</details>

### Conserte o erro

#### Exercício 3: Testes invisíveis

O pytest diz "collected 0 items" para este arquivo, chamado `conferencias.py`. Conserte os nomes (são dois problemas).

<!-- no-verify -->
```python
# conferencias.py
from precos import com_imposto

def imposto_de_dez():
    assert com_imposto(10) == 11.0
```

<details>
<summary>Ver resposta</summary>

Renomeie o arquivo para `test_precos.py` e faça a função começar com `test_`:

<!-- no-verify -->
```python
# test_precos.py
from precos import com_imposto

def test_imposto_de_dez():
    assert com_imposto(10) == 11.0
```

</details>

### Escreva você

#### Exercício 4: Testes com `assert` simples

Aqui está uma função. Escreva três linhas de `assert` para ela: um caso normal, um com texto vazio e um com letras maiúsculas. Depois imprima `"ok"`.

<!-- no-verify -->
```python
def contar_vogais(texto):
    total = 0
    for letra in texto.lower():
        if letra in "aeiou":
            total = total + 1
    return total
```

<details>
<summary>Ver resposta</summary>

```python
def contar_vogais(texto):
    total = 0
    for letra in texto.lower():
        if letra in "aeiou":
            total = total + 1
    return total

assert contar_vogais("banana") == 3
assert contar_vogais("") == 0
assert contar_vogais("ABACATE") == 4
print("ok")
```

Saída:

```text
ok
```

(Repare que esta função não conta vogais com acento, como o "á". Um bom teste a mais seria justamente esse, e ele mostraria que a função precisa melhorar.)

</details>

#### Exercício 5: Seu primeiro arquivo para o pytest

Crie uma pasta `temperaturas` com:

1. `converter.py`, com `celsius_para_fahrenheit(c)` (fórmula: `c * 9 / 5 + 32`).
2. `test_converter.py`, com três testes: a água congela (0 dá 32), a água ferve (100 dá 212) e a temperatura do corpo (37 dá 98.6, use `round(..., 1)`).

Rode `uv run pytest -v`.

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
# converter.py
def celsius_para_fahrenheit(c):
    return c * 9 / 5 + 32
```

<!-- no-verify -->
```python
# test_converter.py
from converter import celsius_para_fahrenheit

def test_agua_congela():
    assert celsius_para_fahrenheit(0) == 32

def test_agua_ferve():
    assert celsius_para_fahrenheit(100) == 212

def test_temperatura_do_corpo():
    assert round(celsius_para_fahrenheit(37), 1) == 98.6
```

```console
PS C:\Users\voce\Projetos\temperaturas> uv run pytest -v
test_converter.py::test_agua_congela PASSED                              [ 33%]
test_converter.py::test_agua_ferve PASSED                                [ 66%]
test_converter.py::test_temperatura_do_corpo PASSED                      [100%]

============================== 3 passed in 0.01s ===============================
```

Por que o `round` no último teste? `37 * 9 / 5 + 32` dá `98.60000000000001`, por causa dos pequenos erros de arredondamento que os computadores cometem com números com vírgula. Comparar esses números exatamente é arriscado; arredonde antes.

</details>

#### Exercício 6: Testando um erro

Usando a função `dividir` da lição de exceções (a versão que lança `ValueError` quando `b` é 0), escreva um teste que confere que dividir por zero lança `ValueError`.

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
# test_dividir.py
import pytest
from calculos import dividir

def test_dividir_normal():
    assert dividir(10, 4) == 2.5

def test_dividir_por_zero_e_erro():
    with pytest.raises(ValueError):
        dividir(5, 0)
```

(Supondo que `dividir` mora num arquivo chamado `calculos.py`.)

</details>

## Revisão

#### Revisão 1: Exceções (este módulo)

O que isto imprime?

<!-- no-verify -->
```python
def conferir_idade(idade):
    if idade < 0:
        raise ValueError("a idade não pode ser negativa")
    return "ok"

for idade in [30, -2]:
    try:
        print(conferir_idade(idade))
    except ValueError as erro:
        print(f"erro: {erro}")
```

<details>
<summary>Ver resposta</summary>

```python
def conferir_idade(idade):
    if idade < 0:
        raise ValueError("a idade não pode ser negativa")
    return "ok"

for idade in [30, -2]:
    try:
        print(conferir_idade(idade))
    except ValueError as erro:
        print(f"erro: {erro}")
```

Saída:

```text
ok
erro: a idade não pode ser negativa
```

</details>

#### Revisão 2: Funções com `return` (módulo 03)

Por que é muito mais fácil testar uma função que **devolve** o resultado do que uma função que só **imprime**?

<details>
<summary>Ver resposta</summary>

Um teste precisa ter o resultado nas mãos para comparar: `assert com_imposto(10) == 11.0`. Uma função que só imprime manda o resultado para a tela e devolve `None`, então o teste não tem nada para comparar. Esse é mais um motivo para separar calcular (`return`) de mostrar (`print`).

</details>

## Resumo

- `assert condicao` não faz nada se a condição for verdadeira e lança `AssertionError` se for falsa.
- O pytest acha os testes pelo nome: arquivos `test_*.py`, funções `def test_*():`. Rode com `uv run pytest` (`-v` para detalhes).
- `.` passou, `F` falhou. Uma falha mostra a linha e os valores de verdade.
- `with pytest.raises(ValueError):` testa que um erro acontece.
- Teste um caso normal, um caso de limite e uma entrada errada. Teste resultados, e não o miolo.

## Se você travar

- **`collected 0 items`**: o pytest não achou testes. Confira se o arquivo começa com `test_` e se cada função começa com `test_`, e se você está na pasta do projeto.
- **`pytest` não é reconhecido**: use `uv run pytest`. Se o uv não achar, rode `uv add --dev pytest` antes.
- **`ModuleNotFoundError` dentro do teste**: o arquivo de teste não acha o seu código. Os dois arquivos precisam estar na mesma pasta, e você precisa rodar o pytest dessa pasta.
- Um teste com números com vírgula falha por pouquinho (`98.60000000000001`)? Use `round()` antes de comparar.
- Ainda com dúvida? Veja [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Pode seguir para o próximo módulo se você consegue, sem olhar:

- [ ] Escrever um arquivo `test_algo.py` com dois testes e rodar com `uv run pytest`.
- [ ] Ler um teste que falhou e dizer qual valor a função devolveu e qual era o esperado.
- [ ] Escrever um teste que confere que uma função lança `ValueError`.

<!-- nav:start -->

---

[← Anterior: uv e ruff](03-uv-e-ruff.md) · [Índice](../README.md) · [Próxima: 08 · Objetos →](../08-objetos/README.md)

<!-- nav:end -->
