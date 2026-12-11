# Marco 3: Registros em JSON

> **Em uma frase:** cada peça vira um dicionário com todos os seus detalhes e uma etapa do ciclo de vida, guardado num arquivo JSON, e o programa ganha um menu.

**Tempo:** cerca de 2 horas · **Você precisa de:** [Marco 2](02-repositorio.md) e [06 · Estruturas de dados](../06-estruturas-de-dados/README.md) · **Ao final você vai saber:** representar coisas reais como dicionários, guardar e carregar esses dicionários em JSON e comandar um programa com um menu

## Objetivo

Trocar as linhas de texto por **dicionários**. Cada peça ganha todos os seus campos e uma `etapa`, a lista inteira fica guardada em `pecas.json`, e o programa ganha um menu para listar, buscar e passar uma peça para a próxima etapa.

## Pré-requisitos

Módulo 06: dicionários, listas de dicionários, JSON e o operador `in`, além do menu com `while` de [Repetições](../02-decisoes-e-repeticoes/03-repeticoes.md). Se precisar, releia [Dicionários](../06-estruturas-de-dados/01-dicionarios.md) e [JSON](../06-estruturas-de-dados/03-json.md).

## O que você vai construir

Agora uma peça fica assim:

```python
peca = {
    "nome": "Tigela azul",
    "argila": "grés",
    "tecnica": "torno",
    "esmalte": "celadon",
    "temperatura": 1240,
    "notas": "paredes finas",
    "criada": "2026-11-08",
    "etapa": "modelada",
}
```

A linha de texto `Tigela azul;grés` só conseguia guardar o que a gente decidiu separar com `;`. Um dicionário tem um **nome para cada valor**, então dá para acrescentar campos sem quebrar nada.

As chaves ficam sem acento (`tecnica`, não `técnica`). Python aceita acento em nomes, mas é costume evitar, porque muitas ferramentas e teclados tropeçam neles. Nos valores (o texto entre aspas), use acento à vontade.

## Passo a passo

### Passo 1: As etapas

No começo do `atanor.py`, crie uma lista com as cinco etapas, em ordem:

```python
ETAPAS = ["modelada", "secando", "biscoito", "esmaltada", "queima final"]
```

O nome está em MAIÚSCULAS porque é uma **constante**: um valor que o programa lê mas nunca muda. É uma convenção, o Python não obriga.

| Etapa | O que quer dizer |
|---|---|
| `modelada` | A peça acabou de ser modelada na argila molhada. |
| `secando` | Ela está secando devagar, em temperatura ambiente. |
| `biscoito` | Passou pela primeira queima, a "queima de biscoito". Está dura, mas ainda porosa. |
| `esmaltada` | Recebeu esmalte e espera a segunda queima. |
| `queima final` | A última queima terminou. A peça está pronta. |

Depois, imprima a posição de `"secando"` e a etapa que vem depois dela.

<details>
<summary>Dica</summary>

`ETAPAS.index("secando")` diz a posição. A próxima etapa está na posição + 1.

</details>

<details>
<summary>Ver resposta</summary>

```python
ETAPAS = ["modelada", "secando", "biscoito", "esmaltada", "queima final"]

posicao = ETAPAS.index("secando")
print(posicao)
print(ETAPAS[posicao + 1])
```

Saída:

```text
1
biscoito
```

</details>

### Passo 2: Crie uma peça

Escreva `criar_peca(nome, argila, tecnica, esmalte, temperatura, notas, criada)`, que devolve um dicionário com todos esses campos e `"etapa": "modelada"`. Toda peça nova começa como `modelada`.

<details>
<summary>Ver resposta</summary>

```python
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


tigela = criar_peca("Tigela azul", "grés", "torno", "celadon", 1240, "paredes finas", "2026-11-08")
print(tigela["nome"], "-", tigela["etapa"])
```

Saída:

```text
Tigela azul - modelada
```

Para pegar a data de hoje como texto no programa de verdade, use:

<!-- no-verify -->
```python
from datetime import date

criada = date.today().isoformat()
```

</details>

### Passo 3: Descreva uma peça

Escreva `descrever(peca)`, que devolve uma linha como `Tigela azul (grés, torno) - modelada`.

<details>
<summary>Ver resposta</summary>

```python
def descrever(peca):
    return f"{peca['nome']} ({peca['argila']}, {peca['tecnica']}) - {peca['etapa']}"


tigela = {"nome": "Tigela azul", "argila": "grés", "tecnica": "torno", "etapa": "modelada"}
print(descrever(tigela))
```

Saída:

```text
Tigela azul (grés, torno) - modelada
```

Repare nas aspas: a f-string usa aspas duplas, então dentro das chaves usamos aspas simples, `peca['nome']`. Usar o mesmo tipo de aspas nos dois lugares confunde versões mais antigas do Python.

</details>

### Passo 4: Guarde e carregue a lista

Escreva `salvar_pecas(pecas)` e `carregar_pecas()` usando `json`. Se o `pecas.json` ainda não existir, `carregar_pecas()` tem que devolver uma lista vazia em vez de dar erro.

<details>
<summary>Dica</summary>

`json.dump(dados, arquivo)` escreve, `json.load(arquivo)` lê. Para saber se um arquivo existe, use `from pathlib import Path` e `Path("pecas.json").exists()`.

</details>

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
import json
from pathlib import Path

ARQUIVO = Path("pecas.json")


def salvar_pecas(pecas):
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(pecas, arquivo, ensure_ascii=False, indent=2)


def carregar_pecas():
    if not ARQUIVO.exists():
        return []
    with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)
```

- Aqui o `"w"` é de propósito: a gente sempre escreve a **lista inteira**, então o conteúdo antigo tem que ser substituído.
- `ensure_ascii=False` deixa os acentos legíveis dentro do arquivo.
- `indent=2` deixa o arquivo bonito, para você abrir no Cursor e conseguir ler.

</details>

### Passo 5: Busque pelo nome

Escreva `buscar_peca(pecas, nome)`, que devolve a primeira peça com aquele nome, **sem diferenciar maiúsculas de minúsculas**. Se nenhuma combinar, devolva `None`.

<details>
<summary>Ver resposta</summary>

```python
def buscar_peca(pecas, nome):
    for peca in pecas:
        if peca["nome"].lower() == nome.lower():
            return peca
    return None


pecas = [
    {"nome": "Tigela azul", "etapa": "secando"},
    {"nome": "Vaso pequeno", "etapa": "modelada"},
]
print(buscar_peca(pecas, "vaso PEQUENO"))
print(buscar_peca(pecas, "Bule"))
```

Saída:

```text
{'nome': 'Vaso pequeno', 'etapa': 'modelada'}
None
```

O `return` dentro do `for` termina a função assim que acha a peça. O `return None` só roda se o laço terminou sem achar nada.

</details>

### Passo 6: Passe para a próxima etapa

Escreva `avancar(peca)`, que muda a `etapa` da peça para a próxima da lista `ETAPAS`. Se a peça já estiver em `queima final`, não mude nada e devolva `False`. Nos outros casos, devolva `True`.

<details>
<summary>Ver resposta</summary>

```python
ETAPAS = ["modelada", "secando", "biscoito", "esmaltada", "queima final"]


def avancar(peca):
    posicao = ETAPAS.index(peca["etapa"])
    if posicao == len(ETAPAS) - 1:
        return False
    peca["etapa"] = ETAPAS[posicao + 1]
    return True


tigela = {"nome": "Tigela azul", "etapa": "esmaltada"}
print(avancar(tigela), tigela["etapa"])
print(avancar(tigela), tigela["etapa"])
```

Saída:

```text
True queima final
False queima final
```

`len(ETAPAS) - 1` é a posição da última etapa. Como as posições começam no 0, uma lista com 5 itens termina na posição 4.

</details>

### Passo 7: O menu

Escreva a `main()` com um menu que se repete até a pessoa digitar `0`:

```text
1. Adicionar uma peça
2. Listar as peças
3. Avançar uma peça
0. Sair
```

Depois de adicionar ou avançar, guarde a lista.

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
from datetime import date


def adicionar_peca(pecas):
    nome = input("Nome: ")
    argila = input("Argila: ")
    tecnica = input("Técnica: ")
    esmalte = input("Esmalte: ")
    temperatura = int(input("Temperatura de queima (°C): "))
    notas = input("Notas: ")
    peca = criar_peca(nome, argila, tecnica, esmalte, temperatura, notas, date.today().isoformat())
    pecas.append(peca)
    salvar_pecas(pecas)
    print("Salva!")


def listar_pecas(pecas):
    if not pecas:
        print("Nenhuma peça ainda.")
    for numero, peca in enumerate(pecas, start=1):
        print(f"{numero}. {descrever(peca)}")


def avancar_peca(pecas):
    nome = input("Qual peça? ")
    peca = buscar_peca(pecas, nome)
    if peca is None:
        print("Peça não encontrada.")
    elif avancar(peca):
        salvar_pecas(pecas)
        print(f"{peca['nome']} agora está em: {peca['etapa']}.")
    else:
        print(f"{peca['nome']} já está pronta.")


def main():
    pecas = carregar_pecas()
    while True:
        print()
        print("1. Adicionar uma peça")
        print("2. Listar as peças")
        print("3. Avançar uma peça")
        print("0. Sair")
        escolha = input("> ")
        if escolha == "1":
            adicionar_peca(pecas)
        elif escolha == "2":
            listar_pecas(pecas)
        elif escolha == "3":
            avancar_peca(pecas)
        elif escolha == "0":
            break
        else:
            print("Opção inválida.")


main()
```

A `main()` carrega a lista **uma vez só**, e todas as funções recebem a mesma lista. Quando `adicionar_peca` faz `pecas.append(...)`, a lista da `main()` muda também, porque é a mesma lista.

</details>

## Confira se funciona

```console
PS C:\Users\voce\Projetos\atanor> python atanor.py

1. Adicionar uma peça
2. Listar as peças
3. Avançar uma peça
0. Sair
> 1
Nome: Tigela azul
Argila: grés
Técnica: torno
Esmalte: celadon
Temperatura de queima (°C): 1240
Notas: paredes finas
Salva!

1. Adicionar uma peça
2. Listar as peças
3. Avançar uma peça
0. Sair
> 3
Qual peça? tigela azul
Tigela azul agora está em: secando.

1. Adicionar uma peça
2. Listar as peças
3. Avançar uma peça
0. Sair
> 0
```

Abra o `pecas.json` no Cursor: a peça está lá, com `"etapa": "secando"`. Feche e rode de novo: a opção 2 continua mostrando a peça.

## Commit

```powershell
git add atanor.py
git commit -m "Guarda as peças como registros JSON com etapa do ciclo de vida"
git push
```

O `pecas.json` já está no `.gitignore`, então ele fica fora do repositório.

## Desafios extras

#### Extra 1: Filtre pela etapa

Escreva `por_etapa(pecas, etapa)`, que devolve só as peças naquela etapa. Use uma compreensão de lista.

<details>
<summary>Ver resposta</summary>

```python
def por_etapa(pecas, etapa):
    return [peca for peca in pecas if peca["etapa"] == etapa]


pecas = [
    {"nome": "Tigela azul", "etapa": "secando"},
    {"nome": "Vaso pequeno", "etapa": "modelada"},
    {"nome": "Caneca", "etapa": "secando"},
]
for peca in por_etapa(pecas, "secando"):
    print(peca["nome"])
```

Saída:

```text
Tigela azul
Caneca
```

</details>

#### Extra 2: Conte por etapa

Imprima quantas peças estão em cada etapa, na ordem de `ETAPAS`.

<details>
<summary>Ver resposta</summary>

```python
ETAPAS = ["modelada", "secando", "biscoito", "esmaltada", "queima final"]
pecas = [{"etapa": "secando"}, {"etapa": "modelada"}, {"etapa": "secando"}]

contagem = {etapa: 0 for etapa in ETAPAS}
for peca in pecas:
    contagem[peca["etapa"]] += 1

for etapa, total in contagem.items():
    print(f"{etapa}: {total}")
```

Saída:

```text
modelada: 1
secando: 2
biscoito: 0
esmaltada: 0
queima final: 0
```

Começar todas as etapas com 0 garante que as etapas vazias também apareçam.

</details>

#### Extra 3: Importe o arquivo de texto antigo

Leia o seu `pecas.txt` antigo e transforme cada linha num dicionário com `criar_peca`, preenchendo os campos que faltam com texto vazio.

<details>
<summary>Ver resposta</summary>

```python
def criar_peca(nome, argila, tecnica, esmalte, temperatura, notas, criada):
    return {"nome": nome, "argila": argila, "tecnica": tecnica, "esmalte": esmalte,
            "temperatura": temperatura, "notas": notas, "criada": criada, "etapa": "modelada"}


linhas = ["Tigela azul;grés", "Vaso pequeno;porcelana"]
pecas = []
for linha in linhas:
    nome, argila = linha.split(";")
    pecas.append(criar_peca(nome, argila, "", "", 0, "", "2026-11-08"))

print(len(pecas), pecas[1]["nome"], pecas[1]["argila"])
```

Saída:

```text
2 Vaso pequeno porcelana
```

No programa de verdade, `linhas` vem da leitura do `pecas.txt`, como no marco 1, e no fim você chama `salvar_pecas(pecas)`.

</details>

## Se você travar

- `KeyError: 'etapa'` (ou outro campo): aquele dicionário não tem essa chave. Imprima a peça com `print(peca)` para ver quais chaves ela tem de verdade e confira a grafia (sem acento: `tecnica`, não `técnica`).
- `json.decoder.JSONDecodeError`: o `pecas.json` quebrou, normalmente porque foi editado à mão. Apague o arquivo e cadastre as peças de novo.
- `ValueError: invalid literal for int()` ao adicionar uma peça: você digitou algo que não é um número inteiro na temperatura. Digite só algarismos, como `1240`.
- O menu nunca para: confira se a opção `0` tem um `break` e se ela está dentro do `while`.
- Continua sem saída? Siga os passos de [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Você pode seguir para o próximo marco se consegue:

- [ ] Explicar por que um dicionário é melhor que a linha `nome;argila` para guardar uma peça.
- [ ] Explicar por que `salvar_pecas` usa `"w"` aqui, enquanto o marco 1 usava `"a"`.
- [ ] Adicionar uma peça, avançar duas vezes, fechar o programa, abrir de novo e continuar vendo a peça na etapa certa.

<!-- nav:start -->

---

[← Anterior: Marco 2: Um repositório](02-repositorio.md) · [Índice](../README.md) · [Próxima: Marco 4: Módulos e testes →](04-modulos-e-testes.md)

<!-- nav:end -->
