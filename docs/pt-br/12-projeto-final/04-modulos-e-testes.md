# Marco 4: Módulos e testes

> **Em uma frase:** o Atanor amadurece: o código é dividido num pacote, os erros viram exceções de verdade e testes automáticos conferem as regras para você.

**Tempo:** cerca de 2 a 3 horas · **Você precisa de:** [Marco 3](03-registros-em-json.md) e [07 · Organizando o código](../07-organizando-o-codigo/README.md) · **Ao final você vai saber:** organizar um projeto em módulos, criar e tratar as suas próprias exceções, cuidar do projeto com o uv e testar com o pytest

## Objetivo

Dividir o `atanor.py` num **pacote**, com um arquivo para cada responsabilidade, trocar o `True`/`False` de `avancar` por um erro de verdade (uma exceção) e escrever testes automáticos que conferem as regras por você.

## Pré-requisitos

Módulo 07: [módulos e pacotes](../07-organizando-o-codigo/01-modulos.md), [exceções](../07-organizando-o-codigo/02-excecoes.md), [uv e ruff](../07-organizando-o-codigo/03-uv-e-ruff.md) e [testes com pytest](../07-organizando-o-codigo/04-testes.md).

## O que você vai construir

```text
atanor/
├── main.py              # só o menu: pergunta, mostra, chama
├── pyproject.toml       # criado pelo uv: dados do projeto e bibliotecas
├── uv.lock              # criado pelo uv: versões exatas das bibliotecas
├── atanor/
│   ├── __init__.py      # vazio: marca a pasta como pacote
│   ├── pecas.py         # as regras: ETAPAS, criar_peca, buscar_peca, avancar...
│   └── armazenamento.py # guardar e carregar o pecas.json
└── tests/
    └── test_pecas.py
```

Sim, tem uma pasta `atanor` dentro da pasta `atanor`. A de fora é o **projeto**, a de dentro é o **pacote** (o código que você importa).

Por que dividir? O `pecas.py` tem regras que nunca mexem no teclado nem no disco. Isso deixa essas regras fáceis de testar. O `main.py` conversa com a pessoa. O `armazenamento.py` conversa com o disco. Cada arquivo tem um trabalho só.

## Passo a passo

### Passo 1: Transforme a pasta num projeto uv

A sua pasta `atanor` já tem código e um histórico no Git. Transforme essa pasta num projeto uv **sem** criar arquivos a mais, e depois adicione o `pytest` e o `ruff` como ferramentas de desenvolvimento.

<details>
<summary>Dica</summary>

`uv init --bare` cria só o `pyproject.toml`, então não mexe nos arquivos que você já tem. Ferramentas de desenvolvimento entram com `--dev`.

</details>

<details>
<summary>Ver resposta</summary>

```powershell
cd ~\Projetos\atanor
uv init --bare
uv add --dev pytest ruff
```

Agora a pasta tem o `pyproject.toml` (o projeto e as bibliotecas dele) e o `uv.lock` (as versões exatas). Os dois vão para o Git. A `.venv/` já está no seu `.gitignore`; quem clonar o projeto recria a pasta com `uv sync`.

Confira se está tudo arrumado:

```powershell
uv run ruff check
uv run ruff format
```

</details>

### Passo 2: Uma exceção só nossa

Em `atanor/pecas.py`, crie uma exceção chamada `ErroDeEtapa`. Depois mude `avancar(peca)` para que ela **levante** um `ErroDeEtapa` quando a peça já estiver pronta, em vez de devolver `False`.

Por quê? É fácil ignorar um `False` sem querer. Uma exceção não dá para ignorar: se ninguém tratar, o programa para e diz exatamente o que aconteceu.

<details>
<summary>Ver resposta</summary>

```python
ETAPAS = ["modelada", "secando", "biscoito", "esmaltada", "queima final"]


class ErroDeEtapa(Exception):
    pass


def avancar(peca):
    posicao = ETAPAS.index(peca["etapa"])
    if posicao == len(ETAPAS) - 1:
        raise ErroDeEtapa(f"{peca['nome']} já está pronta.")
    peca["etapa"] = ETAPAS[posicao + 1]


tigela = {"nome": "Tigela azul", "etapa": "esmaltada"}
avancar(tigela)
print(tigela["etapa"])
try:
    avancar(tigela)
except ErroDeEtapa as erro:
    print("Erro:", erro)
```

Saída:

```text
queima final
Erro: Tigela azul já está pronta.
```

`class ErroDeEtapa(Exception): pass` cria um tipo novo de erro, que funciona igualzinho a qualquer erro do Python, mas com um nome nosso. Você vai entender classes direito no [módulo 08](../08-objetos/01-classes.md). Por enquanto, essa linha é uma receita.

</details>

### Passo 3: Leve as regras para o `pecas.py`

Leve `ETAPAS`, `ErroDeEtapa`, `criar_peca`, `descrever`, `buscar_peca` e `avancar` para `atanor/pecas.py`. Nenhuma delas usa `input`, `print` ou arquivos.

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
# atanor/pecas.py
ETAPAS = ["modelada", "secando", "biscoito", "esmaltada", "queima final"]


class ErroDeEtapa(Exception):
    pass


def criar_peca(nome, argila, tecnica, esmalte, temperatura, notas, criada):
    return {
        "nome": nome,
        "argila": argila,
        "tecnica": tecnica,
        "esmalte": esmalte,
        "temperatura": temperatura,
        "notas": notas,
        "criada": criada,
        "etapa": "modelada",
    }


def descrever(peca):
    return f"{peca['nome']} ({peca['argila']}, {peca['tecnica']}) - {peca['etapa']}"


def buscar_peca(pecas, nome):
    for peca in pecas:
        if peca["nome"].lower() == nome.lower():
            return peca
    return None


def avancar(peca):
    posicao = ETAPAS.index(peca["etapa"])
    if posicao == len(ETAPAS) - 1:
        raise ErroDeEtapa(f"{peca['nome']} já está pronta.")
    peca["etapa"] = ETAPAS[posicao + 1]
```

Crie também um arquivo **vazio** `atanor/__init__.py`.

</details>

### Passo 4: Leve o guardar e o carregar para o `armazenamento.py`

Leve `salvar_pecas` e `carregar_pecas` para `atanor/armazenamento.py`. Faça `carregar_pecas` aguentar também um arquivo JSON quebrado: se o arquivo existe mas não dá para ler, levante um erro claro.

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
# atanor/armazenamento.py
import json
from pathlib import Path

ARQUIVO = Path("pecas.json")


def salvar_pecas(pecas, arquivo=ARQUIVO):
    with open(arquivo, "w", encoding="utf-8") as f:
        json.dump(pecas, f, ensure_ascii=False, indent=2)


def carregar_pecas(arquivo=ARQUIVO):
    if not Path(arquivo).exists():
        return []
    try:
        with open(arquivo, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        raise ValueError(f"{arquivo} está danificado. Conserte ou apague para começar de novo.")
```

O parâmetro `arquivo=ARQUIVO` tem um **valor padrão**: o programa chama `carregar_pecas()` como antes, mas os testes podem passar outro arquivo.

</details>

### Passo 5: O menu no `main.py`

Leve o menu para o `main.py`, na raiz do projeto. Ele importa do pacote o que precisa. Agora `avancar_peca` usa `try`/`except`.

Use `if __name__ == "__main__":` antes de chamar a `main()`.

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
# main.py
from datetime import date

from atanor.armazenamento import carregar_pecas, salvar_pecas
from atanor.pecas import ErroDeEtapa, avancar, buscar_peca, criar_peca, descrever


def adicionar_peca(pecas):
    nome = input("Nome: ")
    argila = input("Argila: ")
    tecnica = input("Técnica: ")
    esmalte = input("Esmalte: ")
    try:
        temperatura = int(input("Temperatura de queima (°C): "))
    except ValueError:
        print("A temperatura tem que ser um número. A peça não foi salva.")
        return
    notas = input("Notas: ")
    pecas.append(criar_peca(nome, argila, tecnica, esmalte, temperatura, notas, date.today().isoformat()))
    salvar_pecas(pecas)
    print("Salva!")


def listar_pecas(pecas):
    if not pecas:
        print("Nenhuma peça ainda.")
    for numero, peca in enumerate(pecas, start=1):
        print(f"{numero}. {descrever(peca)}")


def avancar_peca(pecas):
    peca = buscar_peca(pecas, input("Qual peça? "))
    if peca is None:
        print("Peça não encontrada.")
        return
    try:
        avancar(peca)
    except ErroDeEtapa as erro:
        print(erro)
        return
    salvar_pecas(pecas)
    print(f"{peca['nome']} agora está em: {peca['etapa']}.")


def main():
    pecas = carregar_pecas()
    acoes = {"1": adicionar_peca, "2": listar_pecas, "3": avancar_peca}
    while True:
        print()
        print("1. Adicionar uma peça")
        print("2. Listar as peças")
        print("3. Avançar uma peça")
        print("0. Sair")
        escolha = input("> ")
        if escolha == "0":
            break
        acao = acoes.get(escolha)
        if acao is None:
            print("Opção inválida.")
        else:
            acao(pecas)


if __name__ == "__main__":
    main()
```

O dicionário `acoes` liga cada opção a uma **função** (sem parênteses: a gente guarda a função, não chama). Ele substitui aquela fila comprida de `if`/`elif`.

Rode com `python main.py` de dentro da pasta do projeto. Quando tudo funcionar, apague o `atanor.py` antigo.

</details>

### Passo 6: Os primeiros testes

Crie `tests/test_pecas.py` com testes para:

1. Uma peça nova começa como `modelada`.
2. `avancar` leva de `secando` para `biscoito`.
3. `avancar` numa peça pronta levanta `ErroDeEtapa`.
4. `buscar_peca` não diferencia maiúsculas de minúsculas.

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
# tests/test_pecas.py
import pytest

from atanor.pecas import ErroDeEtapa, avancar, buscar_peca, criar_peca


def test_peca_nova_comeca_modelada():
    peca = criar_peca("Tigela", "grés", "torno", "", 1240, "", "2026-11-08")
    assert peca["etapa"] == "modelada"


def test_avancar_vai_para_a_proxima_etapa():
    peca = {"nome": "Tigela", "etapa": "secando"}
    avancar(peca)
    assert peca["etapa"] == "biscoito"


def test_nao_avanca_peca_pronta():
    peca = {"nome": "Tigela", "etapa": "queima final"}
    with pytest.raises(ErroDeEtapa):
        avancar(peca)


def test_buscar_peca_ignora_maiusculas():
    pecas = [{"nome": "Tigela Azul"}]
    assert buscar_peca(pecas, "tigela azul") is pecas[0]
```

Os nomes dos arquivos e das funções de teste começam com `test_` porque é assim que o pytest acha os testes. O resto do nome pode ser em português.

Rode de dentro da pasta do projeto:

```powershell
uv run pytest
```

```console
tests/test_pecas.py ....                                    [100%]
4 passed in 0.02s
```

Cada ponto é um teste que passou. `uv run pytest` (em vez de só `pytest`) garante que o Python encontre o pacote `atanor` a partir da pasta do projeto.

</details>

### Passo 7: Teste o armazenamento com um arquivo temporário

Escreva um teste que guarda uma lista e carrega de volta, usando `tmp_path`, uma pasta temporária que o pytest cria e apaga para você. O seu `pecas.json` de verdade nunca é tocado.

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
# tests/test_armazenamento.py
from atanor.armazenamento import carregar_pecas, salvar_pecas


def test_salvar_e_carregar(tmp_path):
    arquivo = tmp_path / "pecas.json"
    pecas = [{"nome": "Cerâmica azul", "etapa": "secando"}]
    salvar_pecas(pecas, arquivo)
    assert carregar_pecas(arquivo) == pecas


def test_arquivo_que_nao_existe_da_lista_vazia(tmp_path):
    assert carregar_pecas(tmp_path / "nada.json") == []
```

</details>

## Confira se funciona

```console
PS C:\Users\voce\Projetos\atanor> uv run pytest
tests/test_armazenamento.py ..                              [ 33%]
tests/test_pecas.py ....                                    [100%]
6 passed in 0.03s
PS C:\Users\voce\Projetos\atanor> uv run main.py

1. Adicionar uma peça
2. Listar as peças
3. Avançar uma peça
0. Sair
> 2
1. Tigela azul (grés, torno) - secando
```

Quebre alguma coisa de propósito (por exemplo, troque `posicao + 1` por `posicao + 2` em `avancar`) e rode os testes de novo. Um deles falha. Desfaça a mudança. Esse é todo o sentido dos testes: eles avisam você antes que a pessoa usando o programa descubra o problema.

## Commit

```powershell
git add .
git status
git commit -m "Divide em pacote, cria ErroDeEtapa e testes"
git push
```

Leia a saída do `git status` antes do commit: a `.venv/` e o `pecas.json` **não** podem estar na lista.

## Desafios extras

#### Extra 1: Avançar uma etapa desconhecida

O que acontece se uma peça tiver `"etapa": "quebrada"` e você chamar `avancar`? Escreva um teste que mostre isso, e depois faça `avancar` levantar `ErroDeEtapa` com uma mensagem clara nesse caso.

<details>
<summary>Ver resposta</summary>

```python
ETAPAS = ["modelada", "secando", "biscoito", "esmaltada", "queima final"]


class ErroDeEtapa(Exception):
    pass


def avancar(peca):
    if peca["etapa"] not in ETAPAS:
        raise ErroDeEtapa(f"Etapa desconhecida: {peca['etapa']}")
    posicao = ETAPAS.index(peca["etapa"])
    if posicao == len(ETAPAS) - 1:
        raise ErroDeEtapa(f"{peca['nome']} já está pronta.")
    peca["etapa"] = ETAPAS[posicao + 1]


try:
    avancar({"nome": "Caneca", "etapa": "quebrada"})
except ErroDeEtapa as erro:
    print(erro)
```

Saída:

```text
Etapa desconhecida: quebrada
```

Sem essa conferência, `ETAPAS.index("quebrada")` levanta um `ValueError` com uma mensagem que só programador entende.

</details>

#### Extra 2: Um teste, vários casos

Use `@pytest.mark.parametrize` para testar cada par de etapa atual e próxima etapa numa função de teste só.

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
import pytest

from atanor.pecas import avancar


@pytest.mark.parametrize("atual, esperada", [
    ("modelada", "secando"),
    ("secando", "biscoito"),
    ("biscoito", "esmaltada"),
    ("esmaltada", "queima final"),
])
def test_cada_passo(atual, esperada):
    peca = {"nome": "Tigela", "etapa": atual}
    avancar(peca)
    assert peca["etapa"] == esperada
```

O pytest roda essa função quatro vezes, uma para cada par, e mostra o resultado de cada uma separado.

</details>

## Se você travar

- `ModuleNotFoundError: No module named 'atanor'`: você está rodando da pasta errada, ou a pasta de dentro está sem o `__init__.py`. Rode `uv run main.py` e `uv run pytest` a partir da pasta `atanor` **de fora** (a que tem o `pyproject.toml`).
- `ImportError: cannot import name 'avancar' from 'atanor.pecas'`: a função não está no `pecas.py`, ou o nome está escrito diferente. Abra o arquivo e compare.
- `'uv' is not recognized` ou `uv: command not found`: o uv não está instalado, ou o terminal foi aberto antes da instalação. Feche o terminal, abra de novo e siga [uv e ruff](../07-organizando-o-codigo/03-uv-e-ruff.md).
- Um teste falha: leia a linha que começa com `E` na saída do pytest. Ela mostra o que era esperado e o que veio no lugar.
- Continua sem saída? Siga os passos de [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Você pode seguir para o próximo marco se consegue:

- [ ] Explicar por que existe uma pasta `atanor` dentro da pasta `atanor`.
- [ ] Explicar por que `avancar` levanta `ErroDeEtapa` em vez de devolver `False`.
- [ ] Rodar `uv run pytest`, quebrar uma regra de propósito, ver um teste falhar e consertar.

<!-- nav:start -->

---

[← Anterior: Marco 3: Registros em JSON](03-registros-em-json.md) · [Índice](../README.md) · [Próxima: Marco 5: A classe Peca →](05-classe-peca.md)

<!-- nav:end -->
