# Listas: muitos valores num lugar só

> **Em uma frase:** uma lista guarda vários valores juntos, em ordem, com um nome só.

**Tempo:** cerca de 60 a 90 minutos · **Você precisa de:** [01 · Condições](01-condicoes.md) · **Ao final você vai saber:** criar uma lista, ler itens pela posição, adicionar e remover itens e usar `len`, `sum`, `min`, `max` e `sorted`

## Por que importa

Programas de verdade quase nunca lidam com uma coisa só. Um app de compras tem muitos produtos, um app de música tem muitas músicas, uma agenda tem muitas pessoas. Criar uma variável para cada uma (`musica1`, `musica2`, `musica3`...) não funciona: você nunca sabe quantas vão ser. A lista resolve isso: um nome só, com quantos itens você precisar.

## Analogia

Pense numa lista de compras no papel. Ela tem um título ("mercado"), itens escritos um embaixo do outro e uma ordem. Você pode ler a primeira linha, riscar um item, acrescentar um novo no fim ou contar quantas linhas tem.

Uma lista em Python é esse papel. Com uma diferença importante: o Python conta as linhas começando do **0**, e não do 1.

## A ideia, passo a passo

### Criando uma lista

Use colchetes `[ ]` e separe os itens com vírgulas:

```python
mercado = ["leite", "ovos", "pão", "café"]
print(mercado)
```

Saída:

```text
['leite', 'ovos', 'pão', 'café']
```

Uma lista pode guardar qualquer tipo de valor: textos, números ou até uma mistura.

```python
temperaturas = [22, 25, 19, 30]
vazia = []
print(temperaturas)
print(vazia)
```

Saída:

```text
[22, 25, 19, 30]
[]
```

### Quantos itens: len

O mesmo `len()` que você usou com textos também funciona com listas:

```python
mercado = ["leite", "ovos", "pão", "café"]
print(len(mercado))
```

Saída:

```text
4
```

### Lendo um item: o índice

Cada item tem uma posição, chamada de **índice**. O primeiro item fica no índice **0**.

| Índice | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Item | `"leite"` | `"ovos"` | `"pão"` | `"café"` |

```python
mercado = ["leite", "ovos", "pão", "café"]
print(mercado[0])
print(mercado[2])
```

Saída:

```text
leite
pão
```

Por que começar do 0? Pense no índice como "quantos passos desde o começo". O primeiro item está a 0 passos do começo.

Uma consequência útil: o **último** índice é sempre `len(lista) - 1`. Uma lista com 4 itens tem os índices 0, 1, 2 e 3.

### Índices negativos: contando do fim

O índice `-1` quer dizer o último item, `-2` o penúltimo, e assim por diante:

```python
mercado = ["leite", "ovos", "pão", "café"]
print(mercado[-1])
print(mercado[-2])
```

Saída:

```text
café
pão
```

### Trocando um item

Você pode substituir um item atribuindo um valor ao índice dele:

```python
mercado = ["leite", "ovos", "pão", "café"]
mercado[1] = "queijo"
print(mercado)
```

Saída:

```text
['leite', 'queijo', 'pão', 'café']
```

### Adicionando itens: append

`append` ("acrescentar") adiciona um item no **fim** da lista:

```python
mercado = ["leite", "ovos"]
mercado.append("maçãs")
mercado.append("arroz")
print(mercado)
print(len(mercado))
```

Saída:

```text
['leite', 'ovos', 'maçãs', 'arroz']
4
```

Repare no ponto: `mercado.append(...)`. Funções que pertencem a um valor se chamam **métodos**, e você chama com um ponto. Você já usou um com texto: `"oi".upper()`.

### Removendo itens: remove e pop

`remove` apaga um item pelo seu **valor**:

```python
mercado = ["leite", "ovos", "pão"]
mercado.remove("ovos")
print(mercado)
```

Saída:

```text
['leite', 'pão']
```

`pop` tira um item pela sua **posição** e devolve esse item para você. Sem número, ele tira o último:

```python
mercado = ["leite", "ovos", "pão"]
ultimo = mercado.pop()
print(ultimo)
print(mercado)

primeiro = mercado.pop(0)
print(primeiro)
print(mercado)
```

Saída:

```text
pão
['leite', 'ovos']
leite
['ovos']
```

### Está na lista? in

O mesmo `in` que você usou com texto funciona com listas:

```python
mercado = ["leite", "ovos", "pão"]

print("ovos" in mercado)
print("manteiga" in mercado)

if "café" not in mercado:
    mercado.append("café")

print(mercado)
```

Saída:

```text
True
False
['leite', 'ovos', 'pão', 'café']
```

### Fatias: um pedaço da lista

Uma **fatia** dá uma lista nova com parte dos itens. Você escreve `[inicio:fim]`. O item no `inicio` entra; o item no `fim` **não** entra.

```python
letras = ["a", "b", "c", "d", "e"]

print(letras[1:3])
print(letras[:2])
print(letras[2:])
```

Saída:

```text
['b', 'c']
['a', 'b']
['c', 'd', 'e']
```

- `[1:3]`: do índice 1 até o índice 3, sem incluir o 3.
- `[:2]`: sem o início quer dizer "desde o começo".
- `[2:]`: sem o fim quer dizer "até o final".

Um jeito de lembrar: `[:2]` dá os **2** primeiros itens.

### Listas de números: sum, min, max

O Python tem funções prontas que trabalham com listas de números: `sum` (soma), `min` (menor) e `max` (maior).

```python
temperaturas = [22, 25, 19, 30]

print(sum(temperaturas))
print(min(temperaturas))
print(max(temperaturas))
print(sum(temperaturas) / len(temperaturas))
```

Saída:

```text
96
19
30
24.0
```

A última linha é a **média**: o total dividido pela quantidade.

### Colocando em ordem: sorted

`sorted()` ("ordenado") dá uma lista **nova** em ordem. A lista original não muda.

```python
temperaturas = [22, 25, 19, 30]
em_ordem = sorted(temperaturas)

print(em_ordem)
print(temperaturas)

nomes = ["Paula", "ana", "Bruno"]
print(sorted(nomes))
```

Saída:

```text
[19, 22, 25, 30]
[22, 25, 19, 30]
['Bruno', 'Paula', 'ana']
```

Reparou no `'ana'` no fim? Ao ordenar texto, o Python coloca todas as letras maiúsculas antes das minúsculas. Mais um motivo para manter os seus dados padronizados.

## Erros comuns

### Pedir um índice que não existe

<!-- error -->
```python
mercado = ["leite", "ovos", "pão"]
print(mercado[3])
```

```text
    print(mercado[3])
          ~~~~~~~^^^
IndexError: list index out of range
```

"Índice da lista fora do intervalo". A lista tem 3 itens, então os índices são 0, 1 e 2. Não existe índice 3. Para pegar o último item com segurança, use `mercado[-1]` ou `mercado[len(mercado) - 1]`.

### Remover algo que não está lá

<!-- error -->
```python
mercado = ["leite", "ovos", "pão"]
mercado.remove("manteiga")
```

```text
    mercado.remove("manteiga")
    ~~~~~~~~~~~~~~^^^^^^^^^^^^
ValueError: list.remove(x): x not in list
```

"x não está na lista". `remove` só funciona se o item existir. Confira antes:

```python
mercado = ["leite", "ovos", "pão"]

if "manteiga" in mercado:
    mercado.remove("manteiga")
else:
    print("manteiga não está na lista")
```

Saída:

```text
manteiga não está na lista
```

### Esquecer as aspas

<!-- error -->
```python
mercado = ["leite", ovos, "pão"]
```

```text
    mercado = ["leite", ovos, "pão"]
                        ^^^^
NameError: name 'ovos' is not defined
```

"O nome 'ovos' não está definido". Sem aspas, o Python acha que `ovos` é o nome de uma variável, e não existe variável com esse nome. Textos sempre precisam de aspas: `"ovos"`.

### Imprimir o resultado de `.sort()`

Listas também têm um método `.sort()`, que coloca a própria lista em ordem. Mas ele muda a lista e não devolve **nada**:

```python
numeros = [3, 1, 2]
print(numeros.sort())
print(numeros)
```

Saída:

```text
None
[1, 2, 3]
```

`None` é o jeito do Python dizer "nada". Se você quer uma cópia ordenada para imprimir ou guardar, use `sorted(numeros)`.

## Exercícios

### Preveja a saída

#### Exercício 1: Índices

```python
filmes = ["Up", "Coco", "Soul", "Luca", "Elio"]
print(filmes[1])
print(filmes[-1])
print(filmes[1:3])
print(len(filmes))
```

<details>
<summary>Ver resposta</summary>

```text
Coco
Elio
['Coco', 'Soul']
5
```

O índice 1 é o **segundo** item. `-1` é o último. `[1:3]` inclui os índices 1 e 2, mas não o 3.

</details>

#### Exercício 2: Mudando a lista

```python
plantas = ["samambaia", "cacto"]
plantas.append("manjericão")
plantas[0] = "orquídea"
removida = plantas.pop()
print(plantas)
print(removida)
```

<details>
<summary>Ver resposta</summary>

```text
['orquídea', 'cacto']
manjericão
```

Passo a passo: `["samambaia", "cacto"]`, depois `["samambaia", "cacto", "manjericão"]`, depois `["orquídea", "cacto", "manjericão"]`. No fim, `pop()` tira o último item (`"manjericão"`) e guarda em `removida`.

</details>

#### Exercício 3: Números

```python
precos = [10, 4, 25, 1]
print(sorted(precos))
print(max(precos) - min(precos))
print(precos[0] + precos[-1])
```

<details>
<summary>Ver resposta</summary>

```text
[1, 4, 10, 25]
24
11
```

O `max` é 25 e o `min` é 1, então a diferença é 24. O primeiro item é 10 e o último é 1, então a soma é 11. `sorted` não muda `precos`, então `precos[0]` continua sendo 10.

</details>

### Conserte o bug

#### Exercício 4: O último convidado

Este programa deveria imprimir o último convidado, mas ele quebra. Corrija de dois jeitos diferentes.

<!-- no-verify -->
```python
convidados = ["Ana", "Bia", "Caio"]
print(convidados[3])
```

<details>
<summary>Ver resposta</summary>

```python
convidados = ["Ana", "Bia", "Caio"]
print(convidados[2])
print(convidados[-1])
```

Saída:

```text
Caio
Caio
```

Três itens quer dizer índices 0, 1 e 2. `convidados[-1]` é a correção melhor: continua funcionando mesmo se mais convidados forem adicionados depois.

</details>

#### Exercício 5: Lista ordenada

Este programa deveria imprimir as notas da menor para a maior, mas imprime `None`. Corrija.

<!-- no-verify -->
```python
notas = [8, 3, 10, 6]
print(notas.sort())
```

<details>
<summary>Ver resposta</summary>

```python
notas = [8, 3, 10, 6]
print(sorted(notas))
```

Saída:

```text
[3, 6, 8, 10]
```

`.sort()` ordena a lista mas não devolve nada (`None`). `sorted()` devolve uma lista nova, ordenada, que você pode imprimir.

</details>

### Escreva você

#### Exercício 6: Lista de tarefas

1. Crie uma lista vazia chamada `tarefas`.
2. Adicione três tarefas com `append`.
3. Imprima quantas tarefas há, usando uma f-string: `Você tem 3 tarefas.`
4. Imprima a primeira tarefa.

<details>
<summary>Ver resposta</summary>

```python
tarefas = []
tarefas.append("comprar café")
tarefas.append("regar as plantas")
tarefas.append("ligar para o banco")

print(f"Você tem {len(tarefas)} tarefas.")
print(tarefas[0])
```

Saída:

```text
Você tem 3 tarefas.
comprar café
```

</details>

#### Exercício 7: Evitar repetidos

Dado `carrinho = ["maçã", "banana"]` e `novo_item = "maçã"`, adicione `novo_item` ao carrinho **só** se ele ainda não estiver lá. Caso contrário, imprima `"maçã já está no carrinho"`. No fim, imprima o carrinho.

<details>
<summary>Ver resposta</summary>

```python
carrinho = ["maçã", "banana"]
novo_item = "maçã"

if novo_item not in carrinho:
    carrinho.append(novo_item)
else:
    print(f"{novo_item} já está no carrinho")

print(carrinho)
```

Saída:

```text
maçã já está no carrinho
['maçã', 'banana']
```

</details>

#### Exercício 8: Resumo da semana

Dada a contagem de passos de cada dia, `passos = [4200, 8000, 6500, 10200, 3000, 12000, 7500]`, imprima:

- o total de passos da semana
- o melhor dia (o máximo)
- a média por dia

<details>
<summary>Ver resposta</summary>

```python
passos = [4200, 8000, 6500, 10200, 3000, 12000, 7500]

total = sum(passos)
print(f"Total: {total}")
print(f"Melhor dia: {max(passos)}")
print(f"Média: {total / len(passos)}")
```

Saída:

```text
Total: 51400
Melhor dia: 12000
Média: 7342.857142857143
```

A média tem muitas casas decimais. Você pode arredondar com `round(total / len(passos))`, que dá `7343`. Repare também que o Python usa **ponto** para separar as casas decimais, e não vírgula.

</details>

## Revisão

#### Revisão 1: Texto também é uma sequência

O que isto imprime? (Dica: textos também têm índices.)

```python
palavra = "Python"
print(palavra[0])
print(palavra[-1])
print(len(palavra))
```

<details>
<summary>Ver resposta</summary>

```text
P
n
6
```

Textos funcionam como listas de caracteres: o índice 0 é a primeira letra, `-1` a última.

</details>

#### Revisão 2: Decidindo com uma lista

Crie uma lista `vip = ["Ana", "Leo"]` e uma variável `nome`. Imprima `"Bem-vindo, <nome>! Sua mesa está pronta."` se o nome estiver na lista VIP, senão `"Bem-vindo, <nome>! Aguarde para ser acomodado."`.

<details>
<summary>Ver resposta</summary>

```python
vip = ["Ana", "Leo"]
nome = "Leo"

if nome in vip:
    print(f"Bem-vindo, {nome}! Sua mesa está pronta.")
else:
    print(f"Bem-vindo, {nome}! Aguarde para ser acomodado.")
```

Saída:

```text
Bem-vindo, Leo! Sua mesa está pronta.
```

</details>

## Resumo

- Uma lista se escreve com `[ ]` e guarda os itens em ordem. `len()` diz quantos são.
- Os índices começam no **0**. `-1` é o último item. Pedir um índice que não existe dá `IndexError`.
- `append` adiciona no fim, `remove` apaga pelo valor, `pop` apaga pela posição e devolve o item.
- `in` confere se um item está na lista. Fatias como `[1:3]` dão um pedaço da lista (o fim não entra).
- `sum`, `min`, `max` e `sorted` funcionam com listas. `sorted` dá uma lista nova; `.sort()` muda a própria lista e devolve `None`.

## Se você travar

- **`IndexError: list index out of range`**: você pediu uma posição que não existe. Uma lista com 3 itens tem as posições 0, 1 e 2, nunca 3.
- **`ValueError: list.remove(x): x not in list`**: o item não está na lista, ou está escrito diferente (letras maiúsculas, espaços sobrando). Confira com `in` antes.
- **Aparece `None` onde você esperava uma lista**: você escreveu `minha_lista = minha_lista.sort()`. `.sort()` muda a lista e devolve `None`; use `sorted(minha_lista)` se quiser uma lista nova.
- **`SyntaxError` numa lista**: procure uma vírgula faltando entre os itens ou um `]` faltando.
- Ainda não deu certo? Siga os passos de [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Você pode seguir para a próxima aula se consegue, sem olhar:

- [ ] Pegar o primeiro e o último item de uma lista
- [ ] Adicionar um item e conferir se um item está numa lista
- [ ] Explicar por que pedir a posição 3 numa lista de 3 itens dá erro

<!-- nav:start -->

---

[← Anterior: Condições: tomando decisões](01-condicoes.md) · [Índice](../README.md) · [Próxima: Repetições: fazendo de novo e de novo →](03-repeticoes.md)

<!-- nav:end -->
