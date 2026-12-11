# Tuplas e conjuntos

> **Em uma frase:** uma **tupla** é um pequeno grupo de valores que nunca muda, e um **conjunto** é um saco de valores sem repetição e sem ordem.

**Tempo:** cerca de 45 minutos · **Você precisa de:** [Dicionários](01-dicionarios.md) · **Ao final você vai saber:** criar tuplas e separar os valores delas em variáveis, remover repetições de uma lista e comparar dois grupos de coisas

## Por que importa

Listas e dicionários cobrem quase tudo o que você precisa. Tuplas e conjuntos cobrem dois trabalhos especiais que aparecem o tempo todo. As tuplas servem para grupos pequenos e fixos, como uma data (dia, mês) ou um ponto no mapa (latitude, longitude). Os conjuntos servem para responder perguntas como "quais itens são únicos?", "o que estes dois grupos têm em comum?" e "esta coisa está no grupo?". Você já usou tuplas sem saber: o `enumerate()` e o `.items()` entregam tuplas.

## Analogia

Uma **tupla** é como o rótulo impresso num pote: "Geleia de morango, 2024". Depois de impresso, você não edita. Se algo muda, você imprime um rótulo novo.

Um **conjunto** é como a lista de convidados na porta de uma festa. Cada nome está na lista ou não está. Escrever um nome duas vezes não convida a pessoa duas vezes. E a lista não tem "primeiro" ou "segundo" convidado: ela só responde "esta pessoa foi convidada?".

## A ideia, passo a passo

### Criando uma tupla

Uma tupla usa parênteses `()` no lugar de colchetes. Você lê os itens pela posição, igualzinho a uma lista.

```python
aniversario = (14, "março")
print(aniversario)
print(aniversario[0])
print(aniversario[1])
print(len(aniversario))
```

Saída:

```text
(14, 'março')
14
março
2
```

### Tuplas não mudam

Essa é a grande diferença para a lista. Depois que uma tupla existe, você não consegue alterar, adicionar ou remover itens. O Python chama isso de **imutável** (que não muda).

<!-- error -->
```python
aniversario = (14, "março")
aniversario[0] = 15
```

```text
Traceback (most recent call last):
TypeError: 'tuple' object does not support item assignment
```

A mensagem diz "objeto 'tuple' não aceita atribuição de item". Por que você ia querer algo que não muda? Porque isso protege você. Uma data, um par de coordenadas ou o tamanho de uma folha de papel não deveriam mudar por acidente no meio do programa. Se você precisa de outro valor, crie uma tupla nova:

```python
aniversario = (14, "março")
aniversario = (15, "março")
print(aniversario)
```

Saída:

```text
(15, 'março')
```

Isso funciona porque não alteramos a tupla antiga: fizemos a variável `aniversario` apontar para uma tupla novinha.

### Desempacotando

Você pode separar uma tupla em variáveis diferentes numa linha só. Isso se chama **desempacotar**.

```python
ponto = (-27.6, -48.5)
latitude, longitude = ponto
print(f"Latitude: {latitude}")
print(f"Longitude: {longitude}")
```

Saída:

```text
Latitude: -27.6
Longitude: -48.5
```

O número de variáveis à esquerda tem que ser igual ao número de itens da tupla. Você já fez isso em laços:

```python
for numero, fruta in enumerate(["maçã", "pera"]):
    print(numero, fruta)
```

Saída:

```text
0 maçã
1 pera
```

O `enumerate()` entrega tuplas como `(0, "maçã")`, e o `for` desempacota cada uma em `numero` e `fruta`.

Uma função também pode retornar uma tupla, que é um jeito prático de devolver dois valores de uma vez:

```python
def menor_e_maior(numeros):
    return min(numeros), max(numeros)

menor, maior = menor_e_maior([12, 3, 27, 8])
print(menor, maior)
```

Saída:

```text
3 27
```

O `return min(numeros), max(numeros)` cria uma tupla. Os parênteses são opcionais quando você escreve valores separados por vírgula.

### Uma tupla com um item só precisa de vírgula

Essa surpreende todo mundo. Os parênteses sozinhos não fazem uma tupla: quem faz é a **vírgula**.

```python
nao_e_tupla = ("chá")
e_tupla = ("chá",)
print(type(nao_e_tupla))
print(type(e_tupla))
```

Saída:

```text
<class 'str'>
<class 'tuple'>
```

`("chá")` é só o texto `"chá"` com parênteses em volta, como `(2 + 3)` na matemática. Acrescente uma vírgula para fazer uma tupla de um item.

### Criando um conjunto

Um conjunto usa chaves `{}`, como o dicionário, mas com valores soltos no lugar de pares `chave: valor`.

```python
numeros = {3, 1, 2, 3, 1}
print(numeros)
print(len(numeros))
```

Saída:

```text
{1, 2, 3}
3
```

As repetições sumiram. Um conjunto guarda cada valor uma vez só.

Conjuntos **não têm ordem**. Quando você imprime um conjunto de palavras, o Python pode mostrar numa ordem diferente a cada vez que o programa roda. Para ter uma ordem estável, use `sorted()`, que entrega uma lista ordenada:

```python
frutas = {"pera", "maçã", "banana"}
print(sorted(frutas))
```

Saída:

```text
['banana', 'maçã', 'pera']
```

Como não tem ordem, você também não consegue usar posições: `frutas[0]` dá erro.

### Removendo repetições de uma lista

Esse é o uso mais comum de um conjunto. Transforme a lista num conjunto com `set()`:

```python
visitantes = ["Ana", "Bruno", "Ana", "Carla", "Bruno", "Ana"]
unicos = set(visitantes)
print(len(visitantes))
print(len(unicos))
print(sorted(unicos))
```

Saída:

```text
6
3
['Ana', 'Bruno', 'Carla']
```

### Adicionando num conjunto e conferindo com `in`

```python
etiquetas = {"python", "iniciante"}
etiquetas.add("tutorial")
etiquetas.add("python")
print(len(etiquetas))
print("python" in etiquetas)
print("java" in etiquetas)
```

Saída:

```text
3
True
False
```

Adicionar `"python"` pela segunda vez não fez nada, porque ele já estava lá.

### Comparando dois conjuntos

Conjuntos respondem perguntas sobre dois grupos de uma vez. Imagine duas amigas e as ervas que elas cultivam:

```python
ana = {"manjericão", "hortelã", "alecrim"}
bia = {"hortelã", "salsinha", "manjericão"}

print(sorted(ana & bia))
print(sorted(ana | bia))
print(sorted(ana - bia))
print(sorted(bia - ana))
```

Saída:

```text
['hortelã', 'manjericão']
['alecrim', 'hortelã', 'manjericão', 'salsinha']
['alecrim']
['salsinha']
```

- `&` (**interseção**): o que as duas têm.
- `|` (**união**): tudo, das duas, sem repetição.
- `-` (**diferença**): o que a primeira tem e a segunda não tem.

### `{}` é um dicionário, não um conjunto

Como os dois usam chaves, chaves vazias são um dicionário. Para criar um conjunto vazio, use `set()`:

```python
dicionario_vazio = {}
conjunto_vazio = set()
print(type(dicionario_vazio))
print(type(conjunto_vazio))
```

Saída:

```text
<class 'dict'>
<class 'set'>
```

### Qual eu uso?

| Eu preciso de... | Use |
|---|---|
| Muitos itens, em ordem, que podem mudar | lista `[]` |
| Um pequeno grupo fixo de valores, como uma data | tupla `()` |
| Itens únicos, ou comparar grupos | conjunto `{}` (vazio: `set()`) |
| Encontrar valores por um nome | dicionário `{chave: valor}` |

## Erros comuns

### Tentar alterar uma tupla

<!-- error -->
```python
tamanho = (20, 30)
tamanho.append(40)
```

```text
Traceback (most recent call last):
AttributeError: 'tuple' object has no attribute 'append'
```

Tuplas não têm `.append()` porque não mudam. Se você precisa adicionar itens, o que você queria era uma lista: `tamanho = [20, 30]`.

### Desempacotar o número errado de valores

<!-- error -->
```python
data = (14, "março", 2024)
dia, mes = data
```

```text
Traceback (most recent call last):
ValueError: too many values to unpack (expected 2)
```

A tupla tem três valores, mas só duas variáveis estão esperando. Use três: `dia, mes, ano = data`.

### Usar posição num conjunto

<!-- error -->
```python
cores = {"vermelho", "azul"}
print(cores[0])
```

```text
Traceback (most recent call last):
TypeError: 'set' object is not subscriptable
```

"Not subscriptable" quer dizer "não dá para usar colchetes nele". Conjuntos não têm posições. Se você precisa dos itens em ordem, use `sorted(cores)`, que devolve uma lista.

### Achar que `{}` é um conjunto vazio

<!-- error -->
```python
vistos = {}
vistos.add("chá")
```

```text
Traceback (most recent call last):
AttributeError: 'dict' object has no attribute 'add'
```

`{}` é um dicionário vazio. Escreva `vistos = set()`.

## Exercícios

### Preveja a saída

#### Exercício 1: O básico das tuplas

<!-- no-verify -->
```python
receita = ("Sopa", 30, "fácil")
nome, minutos, nivel = receita
print(nome)
print(minutos * 2)
print(len(receita))
```

<details>
<summary>Ver resposta</summary>

```python
receita = ("Sopa", 30, "fácil")
nome, minutos, nivel = receita
print(nome)
print(minutos * 2)
print(len(receita))
```

Saída:

```text
Sopa
60
3
```

</details>

#### Exercício 2: Quantos são únicos?

<!-- no-verify -->
```python
respostas = ["sim", "não", "sim", "sim", "talvez", "não"]
print(len(respostas))
print(len(set(respostas)))
```

<details>
<summary>Ver resposta</summary>

```python
respostas = ["sim", "não", "sim", "sim", "talvez", "não"]
print(len(respostas))
print(len(set(respostas)))
```

Saída:

```text
6
3
```

</details>

#### Exercício 3: Comparando grupos

<!-- no-verify -->
```python
segunda = {"Ana", "Bruno", "Carla"}
terca = {"Carla", "Davi"}
print(sorted(segunda & terca))
print(sorted(segunda | terca))
print(sorted(terca - segunda))
```

<details>
<summary>Ver resposta</summary>

```python
segunda = {"Ana", "Bruno", "Carla"}
terca = {"Carla", "Davi"}
print(sorted(segunda & terca))
print(sorted(segunda | terca))
print(sorted(terca - segunda))
```

Saída:

```text
['Carla']
['Ana', 'Bruno', 'Carla', 'Davi']
['Davi']
```

</details>

### Conserte o erro

#### Exercício 4: A tupla de um item

Isto deveria imprimir `<class 'tuple'>`, mas imprime `<class 'str'>`. Conserte.

<!-- no-verify -->
```python
cores = ("verde")
print(type(cores))
```

<details>
<summary>Ver resposta</summary>

```python
cores = ("verde",)
print(type(cores))
```

Saída:

```text
<class 'tuple'>
```

Quem faz a tupla é a vírgula.

</details>

#### Exercício 5: Juntando cidades sem repetir

Este programa deveria juntar cada cidade uma vez só, mas quebra. Conserte.

<!-- no-verify -->
```python
cidades = {}
for cidade in ["Recife", "Belém", "Recife"]:
    cidades.add(cidade)
print(sorted(cidades))
```

<details>
<summary>Ver resposta</summary>

```python
cidades = set()
for cidade in ["Recife", "Belém", "Recife"]:
    cidades.add(cidade)
print(sorted(cidades))
```

Saída:

```text
['Belém', 'Recife']
```

</details>

### Escreva você

#### Exercício 6: Palavras únicas

Com a frase abaixo, imprima quantas palavras ela tem e quantas palavras **diferentes** ela tem. Use `.split()` para transformar a frase numa lista de palavras.

<!-- no-verify -->
```python
frase = "o gato viu o cão e o cão viu o gato"
```

<details>
<summary>Ver resposta</summary>

```python
frase = "o gato viu o cão e o cão viu o gato"
palavras = frase.split()
print(len(palavras))
print(len(set(palavras)))
```

Saída:

```text
11
5
```

</details>

#### Exercício 7: Uma função que devolve dois valores

Escreva uma função `separar_nome(nome_completo)` que devolve o primeiro nome e o último sobrenome como uma tupla. Use `.split()`. Depois desempacote o resultado em duas variáveis e imprima as duas.

<details>
<summary>Dica</summary>

`"Ana Souza".split()` dá `["Ana", "Souza"]`. Devolva `partes[0], partes[-1]`.

</details>

<details>
<summary>Ver resposta</summary>

```python
def separar_nome(nome_completo):
    partes = nome_completo.split()
    return partes[0], partes[-1]

primeiro, ultimo = separar_nome("Ana Souza")
print(primeiro)
print(ultimo)
```

Saída:

```text
Ana
Souza
```

</details>

#### Exercício 8: O que faltou nas compras?

Você planejou comprar os itens de `plano`, e os itens de `carrinho` são o que você realmente pegou. Imprima, em ordem alfabética, o que você esqueceu.

<!-- no-verify -->
```python
plano = {"leite", "ovos", "pão", "café"}
carrinho = {"ovos", "café", "chocolate"}
```

<details>
<summary>Ver resposta</summary>

```python
plano = {"leite", "ovos", "pão", "café"}
carrinho = {"ovos", "café", "chocolate"}
print(sorted(plano - carrinho))
```

Saída:

```text
['leite', 'pão']
```

</details>

## Revisão

#### Revisão 1: Dicionários (lição anterior)

O que isto imprime?

<!-- no-verify -->
```python
idades = {"Ana": 30, "Bruno": 25}
idades["Ana"] = idades["Ana"] + 1
print(idades.get("Bruno", 0) + idades.get("Carla", 0))
print(idades["Ana"])
```

<details>
<summary>Ver resposta</summary>

```python
idades = {"Ana": 30, "Bruno": 25}
idades["Ana"] = idades["Ana"] + 1
print(idades.get("Bruno", 0) + idades.get("Carla", 0))
print(idades["Ana"])
```

Saída:

```text
25
31
```

</details>

#### Revisão 2: Funções com `return` (módulo 03)

Qual é a diferença entre estas duas funções? O que o programa imprime?

<!-- no-verify -->
```python
def dobro_print(n):
    print(n * 2)

def dobro_return(n):
    return n * 2

a = dobro_print(5)
b = dobro_return(5)
print(a)
print(b)
```

<details>
<summary>Ver resposta</summary>

```python
def dobro_print(n):
    print(n * 2)

def dobro_return(n):
    return n * 2

a = dobro_print(5)
b = dobro_return(5)
print(a)
print(b)
```

Saída:

```text
10
None
10
```

`dobro_print` mostra 10 na tela, mas não devolve nada, então `a` é `None`. `dobro_return` não mostra nada, mas devolve 10, que fica guardado em `b`.

</details>

## Resumo

- Uma tupla `(a, b)` é como uma lista que não muda. Boa para grupos pequenos e fixos, como uma data.
- Desempacotar: `dia, mes = (14, "março")`. O número de variáveis tem que bater.
- Uma tupla de um item precisa de vírgula: `("chá",)`.
- Um conjunto `{a, b}` não tem repetição nem ordem. Use `set(minha_lista)` para tirar repetições e `sorted()` para imprimir em ordem.
- `&` itens em comum, `|` todos os itens, `-` itens que só o primeiro tem. Conjunto vazio é `set()`, porque `{}` é um dicionário.

## Se você travar

- **`TypeError: 'tuple' object does not support item assignment`** ou **`AttributeError: 'tuple' object has no attribute 'append'`**: você tentou mudar uma tupla. Se precisa mudar, use uma lista.
- **`ValueError: too many values to unpack`** ou **`not enough values to unpack`**: o número de variáveis à esquerda do `=` não bate com o número de itens. Conte os dois lados.
- **`AttributeError: 'dict' object has no attribute 'add'`**: você criou o conjunto com `{}`. Troque por `set()`.
- O conjunto saiu numa ordem estranha? Isso é normal. Use `sorted()` para imprimir em ordem.
- Ainda com dúvida? Veja [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Pode seguir para a próxima lição se você consegue, sem olhar:

- [ ] Desempacotar `(14, "março", 2024)` em três variáveis.
- [ ] Remover as repetições de uma lista e imprimir o resultado em ordem.
- [ ] Dizer o que `a & b`, `a | b` e `a - b` devolvem para dois conjuntos.

<!-- nav:start -->

---

[← Anterior: Dicionários](01-dicionarios.md) · [Índice](../README.md) · [Próxima: JSON →](03-json.md)

<!-- nav:end -->
