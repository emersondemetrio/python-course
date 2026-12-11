# Marco 5: A classe Peca

> **Em uma frase:** a peça deixa de ser um dicionário solto e vira um objeto que lembra quando entrou em cada etapa e protege as suas próprias regras.

**Tempo:** cerca de 2 horas · **Você precisa de:** [Marco 4](04-modulos-e-testes.md) e [08 · Objetos](../08-objetos/README.md) · **Ao final você vai saber:** desenhar uma classe com atributos e métodos, converter objetos em dicionários e de volta, e manter os testes passando enquanto muda o desenho do código

## Objetivo

Transformar o dicionário da peça numa **classe** `Peca`. Agora a peça lembra **quando** entrou em cada etapa, e protege as próprias regras: ninguém consegue pular uma etapa sem querer.

## Pré-requisitos

Módulo 08: [classes](../08-objetos/01-classes.md), `__init__`, `self`, métodos, `__str__`.

## O que você vai construir

<!-- no-verify -->
```python
tigela = Peca("Tigela azul", "grés", "torno", criada="2026-11-01")
tigela.avancar("2026-11-02")
print(tigela)
print(tigela.historico)
```

```text
Tigela azul (grés, torno) - secando
{'modelada': '2026-11-01', 'secando': '2026-11-02'}
```

Com um dicionário, qualquer parte do código podia escrever `peca["etapa"] = "queima final"` e pular três etapas. Com uma classe, o jeito de mudar a etapa é o método `avancar`, e as regras moram dentro dele.

É o `historico` que torna possíveis as sugestões do marco 8: para dizer "secando há 8 dias", a gente precisa saber o dia em que a secagem começou.

## Passo a passo

### Passo 1: A classe e os seus atributos

Em `atanor/peca.py`, crie a classe `Peca`. O `__init__` dela recebe `nome`, `argila`, `tecnica` e, opcionalmente, `esmalte=""`, `temperatura=0`, `notas=""` e `criada` (uma data em texto). Ele coloca `etapa` como `"modelada"` e começa o `historico` como `{"modelada": criada}`.

<details>
<summary>Ver resposta</summary>

```python
class Peca:
    def __init__(self, nome, argila, tecnica, esmalte="", temperatura=0, notas="", criada="2026-11-08"):
        self.nome = nome
        self.argila = argila
        self.tecnica = tecnica
        self.esmalte = esmalte
        self.temperatura = temperatura
        self.notas = notas
        self.criada = criada
        self.etapa = "modelada"
        self.historico = {"modelada": criada}


tigela = Peca("Tigela azul", "grés", "torno", criada="2026-11-01")
print(tigela.nome, tigela.etapa, tigela.historico)
```

Saída:

```text
Tigela azul modelada {'modelada': '2026-11-01'}
```

`self` é a peça que está sendo criada. `self.nome = nome` quer dizer "o nome desta peça é o nome que eu recebi".

No programa de verdade, você vai querer a data de hoje como padrão. Um valor padrão é calculado uma vez só, quando o Python lê o `def`, então usamos `None` e preenchemos lá dentro:

<!-- no-verify -->
```python
from datetime import date


class Peca:
    def __init__(self, nome, argila, tecnica, esmalte="", temperatura=0, notas="", criada=None):
        if criada is None:
            criada = date.today().isoformat()
        ...
```

</details>

### Passo 2: Como uma peça aparece no print

Acrescente o `__str__` para que `print(tigela)` mostre `Tigela azul (grés, torno) - modelada`.

<details>
<summary>Ver resposta</summary>

```python
class Peca:
    def __init__(self, nome, argila, tecnica, criada="2026-11-08"):
        self.nome = nome
        self.argila = argila
        self.tecnica = tecnica
        self.criada = criada
        self.etapa = "modelada"
        self.historico = {"modelada": criada}

    def __str__(self):
        return f"{self.nome} ({self.argila}, {self.tecnica}) - {self.etapa}"


print(Peca("Tigela azul", "grés", "torno"))
```

Saída:

```text
Tigela azul (grés, torno) - modelada
```

Isso substitui a antiga função `descrever(peca)`: agora a peça sabe se descrever sozinha.

</details>

### Passo 3: Avançar, com a data

Acrescente o método `avancar(self, na_data)`. Ele passa para a próxima etapa, anota `na_data` no `historico` para a etapa nova e levanta `ErroDeEtapa` se a peça já estiver pronta.

Por que receber a data em vez de usar a data de hoje lá dentro? Porque assim você consegue testar com qualquer data, e também registrar uma etapa que esqueceu de anotar ontem.

<details>
<summary>Ver resposta</summary>

```python
ETAPAS = ["modelada", "secando", "biscoito", "esmaltada", "queima final"]


class ErroDeEtapa(Exception):
    pass


class Peca:
    def __init__(self, nome, argila, tecnica, criada="2026-11-08"):
        self.nome = nome
        self.argila = argila
        self.tecnica = tecnica
        self.criada = criada
        self.etapa = "modelada"
        self.historico = {"modelada": criada}

    def __str__(self):
        return f"{self.nome} ({self.argila}, {self.tecnica}) - {self.etapa}"

    def avancar(self, na_data):
        posicao = ETAPAS.index(self.etapa)
        if posicao == len(ETAPAS) - 1:
            raise ErroDeEtapa(f"{self.nome} já está pronta.")
        self.etapa = ETAPAS[posicao + 1]
        self.historico[self.etapa] = na_data


tigela = Peca("Tigela azul", "grés", "torno", criada="2026-11-01")
tigela.avancar("2026-11-02")
tigela.avancar("2026-11-10")
print(tigela)
print(tigela.historico)
```

Saída:

```text
Tigela azul (grés, torno) - biscoito
{'modelada': '2026-11-01', 'secando': '2026-11-02', 'biscoito': '2026-11-10'}
```

</details>

### Passo 4: Está pronta?

Acrescente um método `esta_pronta(self)`, que devolve `True` quando a etapa é `queima final`.

<details>
<summary>Ver resposta</summary>

```python
ETAPAS = ["modelada", "secando", "biscoito", "esmaltada", "queima final"]


class Peca:
    def __init__(self, nome):
        self.nome = nome
        self.etapa = "modelada"

    def esta_pronta(self):
        return self.etapa == ETAPAS[-1]


caneca = Peca("Caneca")
print(caneca.esta_pronta())
caneca.etapa = "queima final"
print(caneca.esta_pronta())
```

Saída:

```text
False
True
```

`ETAPAS[-1]` é o último item da lista. Se um dia você acrescentar uma etapa depois de `queima final`, esse método continua funcionando sem mudar nada.

</details>

### Passo 5: De objeto para dicionário, e de volta

O JSON não sabe o que é uma `Peca`. Ele só conhece dicionários, listas, textos e números. Acrescente:

- `para_dict(self)`: devolve um dicionário com todos os atributos.
- `de_dict(dados)`: um **método de classe** que monta uma `Peca` a partir de um dicionário desses.

<details>
<summary>Dica</summary>

Um método de classe é escrito com `@classmethod` em cima e recebe `cls` (a própria classe) em vez de `self`. Lá dentro, `cls(...)` cria uma peça nova, igualzinho a `Peca(...)`.

</details>

<details>
<summary>Ver resposta</summary>

```python
class Peca:
    def __init__(self, nome, argila, tecnica, esmalte="", temperatura=0, notas="", criada="2026-11-08"):
        self.nome = nome
        self.argila = argila
        self.tecnica = tecnica
        self.esmalte = esmalte
        self.temperatura = temperatura
        self.notas = notas
        self.criada = criada
        self.etapa = "modelada"
        self.historico = {"modelada": criada}

    def para_dict(self):
        return {
            "nome": self.nome,
            "argila": self.argila,
            "tecnica": self.tecnica,
            "esmalte": self.esmalte,
            "temperatura": self.temperatura,
            "notas": self.notas,
            "criada": self.criada,
            "etapa": self.etapa,
            "historico": self.historico,
        }

    @classmethod
    def de_dict(cls, dados):
        peca = cls(dados["nome"], dados["argila"], dados["tecnica"], dados["esmalte"],
                   dados["temperatura"], dados["notas"], dados["criada"])
        peca.etapa = dados["etapa"]
        peca.historico = dados.get("historico", {dados["etapa"]: dados["criada"]})
        return peca


tigela = Peca("Tigela azul", "grés", "torno", "celadon", 1240, "paredes finas", "2026-11-01")
dados = tigela.para_dict()
copia = Peca.de_dict(dados)
print(copia.nome, copia.temperatura, copia.historico)
print(copia.para_dict() == dados)
```

Saída:

```text
Tigela azul 1240 {'modelada': '2026-11-01'}
True
```

`dados.get("historico", ...)` cuida das peças que você guardou nos marcos 3 e 4, que ainda não tinham histórico: para elas, a gente cria um histórico só com a etapa atual.

</details>

### Passo 6: Ligue a classe ao programa

Atualize o `armazenamento.py` para que `carregar_pecas()` devolva uma lista de objetos `Peca` e `salvar_pecas()` guarde `[peca.para_dict() for peca in pecas]`. Atualize o `main.py` para usar `peca.avancar(date.today().isoformat())`, `print(peca)` e `peca.nome`. Atualize os testes.

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
# atanor/armazenamento.py
import json
from pathlib import Path

from atanor.peca import Peca

ARQUIVO = Path("pecas.json")


def salvar_pecas(pecas, arquivo=ARQUIVO):
    with open(arquivo, "w", encoding="utf-8") as f:
        json.dump([peca.para_dict() for peca in pecas], f, ensure_ascii=False, indent=2)


def carregar_pecas(arquivo=ARQUIVO):
    if not Path(arquivo).exists():
        return []
    with open(arquivo, "r", encoding="utf-8") as f:
        return [Peca.de_dict(dados) for dados in json.load(f)]
```

<!-- no-verify -->
```python
# tests/test_peca.py
import pytest

from atanor.peca import ErroDeEtapa, Peca


def test_avancar_anota_a_data():
    peca = Peca("Tigela", "grés", "torno", criada="2026-11-01")
    peca.avancar("2026-11-02")
    assert peca.etapa == "secando"
    assert peca.historico["secando"] == "2026-11-02"


def test_nao_avanca_peca_pronta():
    peca = Peca("Tigela", "grés", "torno")
    peca.etapa = "queima final"
    with pytest.raises(ErroDeEtapa):
        peca.avancar("2026-11-02")


def test_ida_e_volta():
    peca = Peca("Tigela", "grés", "torno", "celadon", 1240, "", "2026-11-01")
    assert Peca.de_dict(peca.para_dict()).para_dict() == peca.para_dict()
```

Leve também `ETAPAS` e `ErroDeEtapa` para `atanor/peca.py`, e apague o `atanor/pecas.py` quando nada mais importar dele.

</details>

## Confira se funciona

```console
PS C:\Users\voce\Projetos\atanor> uv run pytest
tests/test_armazenamento.py ..                              [ 40%]
tests/test_peca.py ...                                      [100%]
5 passed in 0.03s
PS C:\Users\voce\Projetos\atanor> uv run main.py
...
> 3
Qual peça? tigela azul
Tigela azul agora está em: biscoito.
```

Abra o `pecas.json`: cada peça agora tem um `"historico"` com a data de cada etapa por onde passou.

## Commit

```powershell
git add .
git commit -m "Representa as peças com a classe Peca, que guarda o histórico de etapas"
git push
```

## Desafios extras

#### Extra 1: Quantos dias na etapa atual

Acrescente `dias_na_etapa(self, hoje)`, que devolve há quantos dias a peça está na etapa atual. `hoje` é uma data em texto, como `"2026-11-10"`.

<details>
<summary>Dica</summary>

`date.fromisoformat("2026-11-10")` transforma o texto numa data. Subtrair duas datas dá um `timedelta`, e `.days` dá o número de dias.

</details>

<details>
<summary>Ver resposta</summary>

```python
from datetime import date


class Peca:
    def __init__(self, nome):
        self.nome = nome
        self.etapa = "secando"
        self.historico = {"modelada": "2026-11-01", "secando": "2026-11-02"}

    def dias_na_etapa(self, hoje):
        inicio = date.fromisoformat(self.historico[self.etapa])
        return (date.fromisoformat(hoje) - inicio).days


tigela = Peca("Tigela azul")
print(tigela.dias_na_etapa("2026-11-10"))
```

Saída:

```text
8
```

Você vai usar exatamente esse método no marco 8.

</details>

#### Extra 2: `__repr__`

No terminal, uma lista de peças aparece como `[<__main__.Peca object at 0x...>]`. Acrescente o `__repr__` para que apareça `[Peca('Tigela azul', 'secando')]`.

<details>
<summary>Ver resposta</summary>

```python
class Peca:
    def __init__(self, nome, etapa):
        self.nome = nome
        self.etapa = etapa

    def __repr__(self):
        return f"Peca({self.nome!r}, {self.etapa!r})"


print([Peca("Tigela azul", "secando"), Peca("Caneca", "esmaltada")])
```

Saída:

```text
[Peca('Tigela azul', 'secando'), Peca('Caneca', 'esmaltada')]
```

O `__str__` é para quem usa o programa. O `__repr__` é para você, programadora ou programador, na hora de caçar erros. O `!r` coloca as aspas em volta do texto.

</details>

## Se você travar

- `TypeError: Peca.__init__() missing 1 required positional argument`: você criou uma `Peca` sem algum dos valores obrigatórios (`nome`, `argila`, `tecnica`). Compare a chamada com a linha do `def __init__`.
- `TypeError: ... takes 1 positional argument but 2 were given`: falta `self` como primeiro parâmetro de algum método.
- `AttributeError: 'Peca' object has no attribute 'etapa'`: dentro do `__init__`, você escreveu `etapa = "modelada"` em vez de `self.etapa = "modelada"`. Sem o `self.`, o valor some quando o `__init__` termina.
- `AttributeError: 'dict' object has no attribute 'nome'`: alguma parte do código ainda recebe dicionários. Confira se `carregar_pecas` usa `Peca.de_dict`.
- Continua sem saída? Siga os passos de [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Você pode seguir para o próximo marco se consegue:

- [ ] Explicar a diferença entre a classe `Peca` e um objeto como `tigela`.
- [ ] Explicar por que `avancar` recebe a data em vez de ler a data de hoje lá dentro.
- [ ] Explicar por que `para_dict` e `de_dict` são necessários para guardar as peças em JSON.

<!-- nav:start -->

---

[← Anterior: Marco 4: Módulos e testes](04-modulos-e-testes.md) · [Índice](../README.md) · [Próxima: Marco 6: SQLite →](06-sqlite.md)

<!-- nav:end -->
