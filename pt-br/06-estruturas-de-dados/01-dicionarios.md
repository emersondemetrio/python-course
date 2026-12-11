# Dicionários

> **Em uma frase:** um dicionário guarda pares de **chaves** e **valores**, para você encontrar um valor pelo nome dele, e não pela posição.

**Tempo:** cerca de 60 minutos · **Você precisa de:** [Listas](../02-decisoes-e-repeticoes/02-listas.md) e [Repetições](../02-decisoes-e-repeticoes/03-repeticoes.md) · **Ao final você vai saber:** criar e alterar um dicionário, ler valores com segurança, percorrer chaves e valores, contar coisas e guardar uma lista de registros

## Por que importa

Com uma lista, você encontra as coisas pela posição: "me dá o item número 2". Isso funciona quando a ordem é o que importa, mas na maior parte do tempo você quer encontrar as coisas pelo nome: "qual é o telefone da Ana?", "quanto custa um latte?". Os dicionários fazem exatamente isso, e estão por toda parte no Python. Quase todo programa que você escrever daqui para a frente vai usar um.

## Analogia

Pense num dicionário de verdade, o livro. Você não lê da primeira página até achar a palavra "café". Você vai direto à palavra e, ao lado dela, encontra o significado. A palavra é a **chave**, o significado é o **valor**.

Outra imagem: o cardápio de uma cafeteria. À esquerda, o nome da bebida. À direita, o preço. Você procura "latte" e lê o preço ao lado. Um dicionário do Python é esse cardápio.

E mais uma, de ateliê: o caderno de uma ceramista, onde cada esmalte tem anotada ao lado a temperatura de queima. Nome do esmalte é a chave, temperatura é o valor.

## A ideia, passo a passo

### Criando um dicionário

Um dicionário usa chaves `{}`. Dentro, cada par é escrito como `chave: valor`, e os pares são separados por vírgulas.

```python
precos = {"expresso": 5.0, "latte": 8.5, "chá": 4.0}
print(precos)
```

Saída:

```text
{'expresso': 5.0, 'latte': 8.5, 'chá': 4.0}
```

Aqui as chaves são textos (`"expresso"`) e os valores são números com vírgula, os `float` (`5.0`). Repare que no Python a vírgula decimal é um ponto. As chaves costumam ser textos, mas os valores podem ser qualquer coisa: números, textos, listas, até outros dicionários.

Quando o dicionário fica comprido, escreva um par por linha. É o mesmo dicionário, só que mais fácil de ler:

```python
contato = {
    "nome": "Ana",
    "telefone": "555-0101",
    "cidade": "Lisboa",
}
print(contato)
```

Saída:

```text
{'nome': 'Ana', 'telefone': '555-0101', 'cidade': 'Lisboa'}
```

A vírgula depois do último par é opcional. Muita gente deixa ela lá para facilitar quando for acrescentar uma linha nova depois.

### Lendo um valor

Para ler um valor, escreva o nome do dicionário e a chave entre colchetes. Parece com ler uma lista, mas no lugar da posição você dá a chave.

```python
precos = {"expresso": 5.0, "latte": 8.5, "chá": 4.0}
print(precos["latte"])
print(f"Um chá custa {precos['chá']}")
```

Saída:

```text
8.5
Um chá custa 4.0
```

Repare nas aspas dentro da f-string: a f-string usa aspas duplas, então a chave usa aspas simples. Se você usar aspas duplas nos dois lugares, o Python se confunde sobre onde o texto termina (em versões mais antigas do Python isso é um erro).

### Adicionando e alterando valores

Você usa os mesmos colchetes para adicionar um par novo ou alterar um que já existe. Se a chave já existe, o valor é trocado. Se não existe, um par novo é criado.

```python
precos = {"expresso": 5.0, "latte": 8.5}
precos["latte"] = 9.0       # a chave existe: troca o valor
precos["cappuccino"] = 8.0  # a chave é nova: adiciona um par
print(precos)
```

Saída:

```text
{'expresso': 5.0, 'latte': 9.0, 'cappuccino': 8.0}
```

As chaves são únicas. Um dicionário nunca pode ter duas chaves `"latte"`. Escrever numa chave que já existe sempre troca o valor dela.

Para remover um par, use `del`:

```python
precos = {"expresso": 5.0, "latte": 8.5, "chá": 4.0}
del precos["chá"]
print(precos)
```

Saída:

```text
{'expresso': 5.0, 'latte': 8.5}
```

### Conferindo se uma chave existe com `in`

O operador `in`, que você já usou com listas, confere se uma **chave** está no dicionário. Ele responde `True` (verdadeiro) ou `False` (falso).

```python
precos = {"expresso": 5.0, "latte": 8.5}
print("latte" in precos)
print("mocha" in precos)
print(8.5 in precos)
```

Saída:

```text
True
False
False
```

A última linha dá `False` porque o `in` olha só as chaves, nunca os valores.

### Lendo com segurança com `.get()`

Se você pede com colchetes uma chave que não existe, o programa quebra (você vai ver isso em Erros comuns). O método `.get()` pede com educação: se a chave existe, você recebe o valor; se não existe, recebe `None` (que quer dizer "nada"), ou um valor padrão que você escolhe.

```python
precos = {"expresso": 5.0, "latte": 8.5}
print(precos.get("latte"))
print(precos.get("mocha"))
print(precos.get("mocha", 0))
print(precos.get("mocha", "não tem no cardápio"))
```

Saída:

```text
8.5
None
0
não tem no cardápio
```

Uma boa regra: use `precos["latte"]` quando tiver certeza de que a chave existe, e `precos.get("latte", alguma_coisa)` quando ela pode não existir.

### Percorrendo um dicionário

Um `for` sobre um dicionário passa pelas **chaves**:

```python
precos = {"expresso": 5.0, "latte": 8.5, "chá": 4.0}
for bebida in precos:
    print(bebida)
```

Saída:

```text
expresso
latte
chá
```

Na maioria das vezes você quer a chave e o valor. Use `.items()`, que entrega pares, e separe cada par em duas variáveis, do mesmo jeito que você fez com `enumerate()`:

```python
precos = {"expresso": 5.0, "latte": 8.5, "chá": 4.0}
for bebida, preco in precos.items():
    print(f"{bebida}: {preco}")
```

Saída:

```text
expresso: 5.0
latte: 8.5
chá: 4.0
```

Se você quiser só as chaves ou só os valores, existem `.keys()` e `.values()`. Colocando dentro de `list()`, fica fácil de imprimir:

```python
precos = {"expresso": 5.0, "latte": 8.5, "chá": 4.0}
print(list(precos.keys()))
print(list(precos.values()))
print(sum(precos.values()))
print(len(precos))
```

Saída:

```text
['expresso', 'latte', 'chá']
[5.0, 8.5, 4.0]
17.5
3
```

O `len()` diz quantos **pares** o dicionário tem.

### O padrão de contagem

Uma tarefa muito comum: contar quantas vezes cada coisa aparece. O dicionário é perfeito para isso. A chave é a coisa, o valor é a contagem.

```python
pedidos = ["latte", "chá", "latte", "expresso", "latte", "chá"]
contagem = {}
for bebida in pedidos:
    contagem[bebida] = contagem.get(bebida, 0) + 1
print(contagem)
```

Saída:

```text
{'latte': 3, 'chá': 2, 'expresso': 1}
```

Leia a linha de dentro do laço devagar: "a contagem desta bebida é o que ela era antes (ou 0, se é a primeira vez), mais 1". O `.get(bebida, 0)` é o que evita o erro na primeira vez que uma bebida aparece.

### Uma lista de dicionários: registros

Um dicionário descreve **uma** coisa, como um contato. Quando você tem muitos contatos, coloque os dicionários dentro de uma lista. Cada dicionário é chamado de **registro**. É assim que a maioria dos dados reais se parece, e é bem parecido com uma tabela: cada dicionário é uma linha, cada chave é uma coluna.

```python
livros = [
    {"titulo": "Dom Casmurro", "autor": "Machado de Assis", "paginas": 256},
    {"titulo": "Emma", "autor": "Jane Austen", "paginas": 474},
    {"titulo": "Ubik", "autor": "Philip K. Dick", "paginas": 202},
]

for livro in livros:
    print(f"{livro['titulo']}, de {livro['autor']}, {livro['paginas']} páginas")
```

Saída:

```text
Dom Casmurro, de Machado de Assis, 256 páginas
Emma, de Jane Austen, 474 páginas
Ubik, de Philip K. Dick, 202 páginas
```

Para encontrar um registro, percorra a lista e confira uma chave:

```python
livros = [
    {"titulo": "Dom Casmurro", "paginas": 256},
    {"titulo": "Emma", "paginas": 474},
    {"titulo": "Ubik", "paginas": 202},
]

for livro in livros:
    if livro["paginas"] < 250:
        print(f"Leitura curta: {livro['titulo']}")
```

Saída:

```text
Leitura curta: Ubik
```

Para adicionar um registro novo, use `.append()`, igual a qualquer lista:

```python
livros = [{"titulo": "Dom Casmurro", "paginas": 256}]
livros.append({"titulo": "Emma", "paginas": 474})
print(len(livros))
```

Saída:

```text
2
```

### Dicionários dentro de dicionários

Um valor pode ser outro dicionário. Isso é útil quando uma coisa tem um grupo de detalhes dentro dela.

```python
receita = {
    "nome": "Panquecas",
    "minutos": 20,
    "ingredientes": {"farinha": "200 g", "leite": "300 ml", "ovos": "2"},
}
print(receita["ingredientes"]["leite"])
print(len(receita["ingredientes"]))
```

Saída:

```text
300 ml
3
```

Leia `receita["ingredientes"]["leite"]` da esquerda para a direita: primeiro pegue o dicionário `"ingredientes"`, depois, dentro dele, pegue `"leite"`.

### Quando usar dicionário, quando usar lista

- Use uma **lista** quando você tem muitas coisas do mesmo tipo e a ordem importa, ou quando só vai passar por elas uma a uma: uma lista de compras, os passos de uma receita.
- Use um **dicionário** quando quer encontrar algo pelo nome, ou quando uma coisa tem várias propriedades com nome: o preço de cada bebida, os dados de um contato.
- Use uma **lista de dicionários** quando você tem muitas coisas, cada uma com várias propriedades: todos os seus contatos, todos os seus livros.

## Erros comuns

### Pedir uma chave que não existe

<!-- error -->
```python
precos = {"expresso": 5.0, "latte": 8.5}
print(precos["mocha"])
```

```text
Traceback (most recent call last):
KeyError: 'mocha'
```

`KeyError` quer dizer "não existe essa chave neste dicionário". Primeiro confira a grafia: chaves diferenciam maiúsculas de minúsculas, então `"Latte"` e `"latte"` são chaves diferentes. Se a chave pode mesmo não existir, use `.get()` ou confira com `in` antes de ler:

```python
precos = {"expresso": 5.0, "latte": 8.5}
print(precos.get("mocha", "não tem no cardápio"))
```

Saída:

```text
não tem no cardápio
```

### Usar uma posição no lugar da chave

<!-- error -->
```python
precos = {"expresso": 5.0, "latte": 8.5}
print(precos[0])
```

```text
Traceback (most recent call last):
KeyError: 0
```

Dicionários não têm posições como as listas. `precos[0]` quer dizer "o valor da chave `0`", e essa chave não existe. Use o nome da chave: `precos["expresso"]`.

### Esquecer o `.items()` no laço

<!-- error -->
```python
precos = {"expresso": 5.0, "latte": 8.5}
for bebida, preco in precos:
    print(bebida, preco)
```

```text
Traceback (most recent call last):
ValueError: too many values to unpack (expected 2)
```

Percorrer o dicionário direto entrega só as chaves, um texto de cada vez. O Python então tenta dividir o texto `"expresso"` em duas variáveis e não consegue. A mensagem diz "valores demais para desempacotar (esperava 2)". Acrescente `.items()` para receber chave e valor juntos:

```python
precos = {"expresso": 5.0, "latte": 8.5}
for bebida, preco in precos.items():
    print(bebida, preco)
```

Saída:

```text
expresso 5.0
latte 8.5
```

### Esquecer as aspas em volta da chave

<!-- error -->
```python
contato = {"nome": "Ana", "telefone": "555-0101"}
print(contato[nome])
```

```text
Traceback (most recent call last):
NameError: name 'nome' is not defined. Did you mean: 'None'?
```

Sem aspas, `nome` é uma variável, e não existe nenhuma variável chamada `nome`. (O palpite do Python no final, `Did you mean: 'None'?`, quer dizer "você quis dizer `None`?". Aqui ele errou o palpite: ignore.) A chave é o texto `"nome"`, então ela precisa de aspas: `contato["nome"]`.

## Exercícios

### Preveja a saída

#### Exercício 1: Lendo valores

O que isto imprime? Escreva sua resposta antes de abrir.

<!-- no-verify -->
```python
planta = {"nome": "Samambaia", "rega_dias": 3, "sol": "sombra"}
print(planta["nome"])
print(planta["rega_dias"] + 1)
print("sol" in planta)
print("Samambaia" in planta)
```

<details>
<summary>Ver resposta</summary>

```python
planta = {"nome": "Samambaia", "rega_dias": 3, "sol": "sombra"}
print(planta["nome"])
print(planta["rega_dias"] + 1)
print("sol" in planta)
print("Samambaia" in planta)
```

Saída:

```text
Samambaia
4
True
False
```

`"Samambaia"` é um valor, não uma chave, e o `in` só confere chaves.

</details>

#### Exercício 2: Trocar ou adicionar?

<!-- no-verify -->
```python
estoque = {"argila": 4, "esmalte": 2}
estoque["argila"] = 10
estoque["pincel"] = 5
estoque["esmalte"] = estoque["esmalte"] + 1
print(estoque)
print(len(estoque))
```

<details>
<summary>Ver resposta</summary>

```python
estoque = {"argila": 4, "esmalte": 2}
estoque["argila"] = 10
estoque["pincel"] = 5
estoque["esmalte"] = estoque["esmalte"] + 1
print(estoque)
print(len(estoque))
```

Saída:

```text
{'argila': 10, 'esmalte': 3, 'pincel': 5}
3
```

`"argila"` já existia, então o valor foi trocado. `"pincel"` era novo, então foi adicionado no final.

</details>

#### Exercício 3: `.get()` com e sem valor padrão

<!-- no-verify -->
```python
notas = {"Ana": 9, "Bruno": 7}
print(notas.get("Ana"))
print(notas.get("Carla"))
print(notas.get("Carla", 0))
```

<details>
<summary>Ver resposta</summary>

```python
notas = {"Ana": 9, "Bruno": 7}
print(notas.get("Ana"))
print(notas.get("Carla"))
print(notas.get("Carla", 0))
```

Saída:

```text
9
None
0
```

</details>

### Conserte o erro

#### Exercício 4: O cardápio quebrado

Este programa deveria imprimir cada bebida com o preço, mas quebra. Conserte.

<!-- no-verify -->
```python
cardapio = {"suco": 6.0, "água": 3.0}
for item, preco in cardapio:
    print(f"{item} custa {preco}")
```

<details>
<summary>Dica</summary>

Percorrer um dicionário entrega só as chaves. Qual método entrega chave e valor juntos?

</details>

<details>
<summary>Ver resposta</summary>

```python
cardapio = {"suco": 6.0, "água": 3.0}
for item, preco in cardapio.items():
    print(f"{item} custa {preco}")
```

Saída:

```text
suco custa 6.0
água custa 3.0
```

</details>

#### Exercício 5: A cidade que falta

Este programa quebra com um `KeyError`. Mude uma linha para ele imprimir `desconhecida` quando a cidade não estiver lá.

<!-- no-verify -->
```python
contato = {"nome": "Bruno", "telefone": "555-0199"}
print(contato["cidade"])
```

<details>
<summary>Ver resposta</summary>

```python
contato = {"nome": "Bruno", "telefone": "555-0199"}
print(contato.get("cidade", "desconhecida"))
```

Saída:

```text
desconhecida
```

</details>

### Escreva você

#### Exercício 6: Seus filmes favoritos

Crie um dicionário em que cada chave é o título de um filme e cada valor é o ano em que ele saiu (use pelo menos três filmes). Depois percorra o dicionário e imprima uma linha por filme, assim: `Up (2009)`.

<details>
<summary>Ver resposta</summary>

```python
filmes = {"Up": 2009, "Coco": 2017, "Central do Brasil": 1998}
for titulo, ano in filmes.items():
    print(f"{titulo} ({ano})")
```

Saída:

```text
Up (2009)
Coco (2017)
Central do Brasil (1998)
```

</details>

#### Exercício 7: Contando cores

Com a lista abaixo, use um dicionário para contar quantas vezes cada cor aparece e depois imprima o dicionário.

<!-- no-verify -->
```python
cores = ["azul", "vermelho", "azul", "verde", "azul", "vermelho"]
```

<details>
<summary>Dica</summary>

Comece com um dicionário vazio `contagem = {}`. Dentro do laço, use `contagem.get(cor, 0) + 1`.

</details>

<details>
<summary>Ver resposta</summary>

```python
cores = ["azul", "vermelho", "azul", "verde", "azul", "vermelho"]
contagem = {}
for cor in cores:
    contagem[cor] = contagem.get(cor, 0) + 1
print(contagem)
```

Saída:

```text
{'azul': 3, 'vermelho': 2, 'verde': 1}
```

</details>

#### Exercício 8: Os produtos mais baratos

Abaixo há uma lista de produtos. Escreva um laço que imprime só o nome dos produtos que custam menos de 10.

<!-- no-verify -->
```python
produtos = [
    {"nome": "Caderno", "preco": 12.5},
    {"nome": "Lápis", "preco": 1.5},
    {"nome": "Caneca", "preco": 9.0},
]
```

<details>
<summary>Ver resposta</summary>

```python
produtos = [
    {"nome": "Caderno", "preco": 12.5},
    {"nome": "Lápis", "preco": 1.5},
    {"nome": "Caneca", "preco": 9.0},
]
for produto in produtos:
    if produto["preco"] < 10:
        print(produto["nome"])
```

Saída:

```text
Lápis
Caneca
```

</details>

#### Exercício 9: Total de um pedido

Escreva uma função `total_do_pedido(precos, pedido)` que recebe um dicionário de preços e uma lista de itens, e **retorna** o total. Teste com os dados abaixo.

<!-- no-verify -->
```python
precos = {"expresso": 5.0, "latte": 8.5, "chá": 4.0}
pedido = ["latte", "chá", "latte"]
```

<details>
<summary>Ver resposta</summary>

```python
def total_do_pedido(precos, pedido):
    total = 0
    for item in pedido:
        total = total + precos[item]
    return total

precos = {"expresso": 5.0, "latte": 8.5, "chá": 4.0}
pedido = ["latte", "chá", "latte"]
print(total_do_pedido(precos, pedido))
```

Saída:

```text
21.0
```

A função usa `return`, então quem chama decide o que fazer com o resultado. Aqui, imprimimos.

</details>

## Revisão

#### Revisão 1: Listas e `enumerate` (módulo 02)

O que isto imprime?

<!-- no-verify -->
```python
tarefas = ["lavar a louça", "comprar pão", "ligar para a mãe"]
for numero, tarefa in enumerate(tarefas, start=1):
    print(f"{numero}. {tarefa}")
```

<details>
<summary>Ver resposta</summary>

```python
tarefas = ["lavar a louça", "comprar pão", "ligar para a mãe"]
for numero, tarefa in enumerate(tarefas, start=1):
    print(f"{numero}. {tarefa}")
```

Saída:

```text
1. lavar a louça
2. comprar pão
3. ligar para a mãe
```

</details>

#### Revisão 2: Lendo um arquivo para uma lista (módulo 04)

Você tem um arquivo `compras.txt` com um item por linha. Escreva algumas linhas que abrem o arquivo, leem e transformam o conteúdo numa lista usando `.splitlines()`. Depois imprima quantos itens existem.

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
with open("compras.txt", "r", encoding="utf-8") as arquivo:
    conteudo = arquivo.read()

itens = conteudo.splitlines()
print(f"Existem {len(itens)} itens.")
```

O `.read()` entrega um texto comprido, e o `.splitlines()` corta esse texto em cada quebra de linha, entregando uma lista.

</details>

## Resumo

- Um dicionário guarda pares `chave: valor` dentro de `{}`. Você encontra os valores pela chave, não pela posição.
- `d[chave]` lê (e quebra com `KeyError` se a chave não existe). `d.get(chave, padrao)` lê com segurança.
- `d[chave] = valor` adiciona um par novo ou troca um valor que já existe. O `in` confere só as chaves.
- Percorra com `for chave, valor in d.items():`.
- Uma lista de dicionários é como você guarda muitos registros, como linhas de uma tabela.

## Se você travar

- **`KeyError: 'alguma_coisa'`**: a chave não está no dicionário. Imprima o dicionário com `print(d)` e compare a grafia, inclusive maiúsculas e acentos. Se a chave pode faltar mesmo, use `.get()`.
- **`ValueError: too many values to unpack`**: você percorreu um dicionário com duas variáveis e esqueceu o `.items()`.
- **`NameError` dentro dos colchetes**: faltaram as aspas em volta de uma chave de texto.
- Ainda com dúvida? Releia "O padrão de contagem" com calma, escrevendo num papel o valor de `contagem` a cada volta do laço. Depois veja [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Pode seguir para a próxima lição se você consegue, sem olhar:

- [ ] Criar um dicionário, adicionar uma chave e trocar um valor.
- [ ] Explicar o que `d.get("x", 0)` devolve quando `"x"` não existe.
- [ ] Contar quantas vezes cada palavra aparece numa lista.

<!-- nav:start -->

---

[← Anterior: 06 · Estruturas de dados](README.md) · [Índice](../README.md) · [Próxima: Tuplas e conjuntos →](02-tuplas-e-conjuntos.md)

<!-- nav:end -->
