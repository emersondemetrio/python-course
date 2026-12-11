# Compreensões

> **Em uma frase:** uma compreensão constrói uma lista nova (ou um conjunto, ou um dicionário) a partir de outra numa linha só, no lugar de um `for` com `.append()`.

**Tempo:** cerca de 40 minutos · **Você precisa de:** [JSON](03-json.md) e [Repetições](../02-decisoes-e-repeticoes/03-repeticoes.md) · **Ao final você vai saber:** ler uma compreensão em voz alta, transformar um `for` com `.append()` numa compreensão e de volta, e filtrar itens com `if`

## Por que importa

Você já escreveu muitas vezes este formato de código: criar uma lista vazia, percorrer alguma coisa e dar `.append()` num resultado. É tão comum que o Python tem um jeito mais curto de escrever isso, chamado em inglês de *list comprehension* (compreensão de lista). Você vai ver compreensões em todo lugar: no código de outras pessoas, em respostas na internet, na documentação e no código escrito por ferramentas de IA. Por isso você precisa saber ler. Saber escrever é um bônus.

Importante: uma compreensão **não faz nada de novo**. Tudo o que uma compreensão faz, um `for` também faz. Ela é só um jeito mais curto de escrever um padrão que você já conhece.

## Analogia

Imagine que você pede ajuda a uma amiga na cozinha. O jeito comprido: "Pega uma tigela vazia. Agora pega o primeiro tomate. Corta. Coloca na tigela. Agora pega o segundo tomate. Corta. Coloca na tigela..."

O jeito curto: "Uma tigela com todos os tomates, cortados." Mesmo resultado, uma frase só. Uma compreensão é essa frase.

## A ideia, passo a passo

### De um laço para uma compreensão

Aqui está o laço que você já conhece. Ele faz uma lista nova com todos os preços dobrados:

```python
precos = [10, 25, 4]
dobrados = []
for preco in precos:
    dobrados.append(preco * 2)
print(dobrados)
```

Saída:

```text
[20, 50, 8]
```

E aqui está a mesma coisa como compreensão de lista:

```python
precos = [10, 25, 4]
dobrados = [preco * 2 for preco in precos]
print(dobrados)
```

Saída:

```text
[20, 50, 8]
```

Veja como as peças mudam de lugar:

<!-- no-verify -->
```python
dobrados = []                    # 1. a lista vazia...
for preco in precos:             # 2. ...o laço...
    dobrados.append(preco * 2)   # 3. ...e o que é adicionado

dobrados = [preco * 2 for preco in precos]
#           ^ 3.       ^ 2.               os [] são o 1.
```

Leia uma compreensão em voz alta começando pelo meio: "**para** cada preço **em** precos, pegue **preço vezes 2**, e coloque tudo numa lista".

### Mais exemplos

Qualquer expressão pode ir na frente, desde que use a variável do laço:

```python
nomes = ["ana", "bruno", "carla"]
print([nome.upper() for nome in nomes])
print([len(nome) for nome in nomes])
print([f"Olá, {nome}!" for nome in nomes])
```

Saída:

```text
['ANA', 'BRUNO', 'CARLA']
[3, 5, 5]
['Olá, ana!', 'Olá, bruno!', 'Olá, carla!']
```

Também funciona com `range()`:

```python
quadrados = [n * n for n in range(1, 6)]
print(quadrados)
```

Saída:

```text
[1, 4, 9, 16, 25]
```

### Filtrando com `if`

Você pode acrescentar um `if` no **final** para ficar só com alguns itens. Aqui está a versão com laço:

```python
temperaturas = [18, 25, 31, 22, 29]
quentes = []
for t in temperaturas:
    if t > 24:
        quentes.append(t)
print(quentes)
```

Saída:

```text
[25, 31, 29]
```

E a compreensão:

```python
temperaturas = [18, 25, 31, 22, 29]
quentes = [t for t in temperaturas if t > 24]
print(quentes)
```

Saída:

```text
[25, 31, 29]
```

Leia assim: "para cada t em temperaturas, **se** t for maior que 24, fique com t".

Você pode transformar e filtrar ao mesmo tempo. Um exemplo do ateliê de cerâmica: de uma lista de esmaltes, pegar só o nome dos que queimam em alta temperatura.

```python
esmaltes = [
    {"nome": "Celadon", "queima": 1260},
    {"nome": "Mate branco", "queima": 1050},
    {"nome": "Tenmoku", "queima": 1280},
]
alta = [e["nome"] for e in esmaltes if e["queima"] > 1200]
print(alta)
```

Saída:

```text
['Celadon', 'Tenmoku']
```

Esse é um uso real muito comum: tirar um campo de uma lista de registros, ficando só com alguns deles.

### Compreensões de conjunto e de dicionário (rapidinho)

A mesma ideia funciona com chaves `{}`. Com valores soltos, você ganha um **conjunto** (sem repetição):

```python
palavras = ["Maçã", "maçã", "MAÇÃ", "pera"]
unicas = {p.lower() for p in palavras}
print(sorted(unicas))
```

Saída:

```text
['maçã', 'pera']
```

Com `chave: valor`, você ganha um **dicionário**:

```python
nomes = ["ana", "bruno", "carla"]
tamanhos = {nome: len(nome) for nome in nomes}
print(tamanhos)
```

Saída:

```text
{'ana': 3, 'bruno': 5, 'carla': 5}
```

Um útil: aplicar um reajuste em todos os preços de um cardápio.

```python
cardapio = {"expresso": 5.0, "latte": 8.0}
novo_cardapio = {bebida: preco * 1.1 for bebida, preco in cardapio.items()}
print(novo_cardapio)
```

Saída:

```text
{'expresso': 5.5, 'latte': 8.8}
```

(Se em outros exemplos você vir algo como `8.800000000000001`, é normal: os computadores guardam números com vírgula com pequenos erros de arredondamento. Use `round(preco * 1.1, 2)` quando isso importar.)

### Quando NÃO usar uma compreensão

Compreensões são ótimas quando são curtas e fáceis de ler. Use um `for` normal quando:

- **A linha fica comprida ou confusa.** Se você precisa ler três vezes, escreva o laço.
- **Você precisa de mais de um passo por item**, como calcular uma coisa, conferir e depois imprimir.
- **Você só quer fazer alguma coisa, não construir uma lista.** Imprimir é o exemplo clássico:

<!-- no-verify -->
```python
# Não faça isto: constrói uma lista inútil de None só para imprimir.
[print(nome) for nome in nomes]

# Faça isto:
for nome in nomes:
    print(nome)
```

Uma boa regra: uma compreensão deve **construir** alguma coisa. Se você não vai usar a lista nova, use um laço.

## Erros comuns

### Colocar o `if` no lugar errado

<!-- error -->
```python
temperaturas = [18, 25, 31]
quentes = [if t > 24 t for t in temperaturas]
```

```text
    quentes = [if t > 24 t for t in temperaturas]
               ^^
SyntaxError: invalid syntax
```

"Invalid syntax" quer dizer "escrita inválida". O `if` de filtro vai no **final**: `[t for t in temperaturas if t > 24]`.

### Usar uma variável que não é a do laço

<!-- error -->
```python
precos = [10, 25, 4]
dobrados = [p * 2 for preco in precos]
```

```text
Traceback (most recent call last):
NameError: name 'p' is not defined
```

A variável do laço se chama `preco`, mas a parte da frente usa `p`. Os nomes têm que ser iguais: `[preco * 2 for preco in precos]`.

### Esquecer o `.items()` numa compreensão de dicionário

<!-- error -->
```python
cardapio = {"expresso": 5.0, "latte": 8.0}
baratos = {b: p for b, p in cardapio if p < 6}
```

```text
Traceback (most recent call last):
ValueError: too many values to unpack (expected 2)
```

O mesmo erro de um laço normal: percorrer um dicionário entrega só as chaves. Use `cardapio.items()`.

## Exercícios

### Preveja a saída

#### Exercício 1: Leia a compreensão

<!-- no-verify -->
```python
numeros = [1, 2, 3, 4, 5, 6]
print([n * 10 for n in numeros])
print([n for n in numeros if n % 2 == 0])
print([n + 1 for n in numeros if n > 4])
```

<details>
<summary>Dica</summary>

`n % 2 == 0` é `True` quando `n` é par (o resto da divisão por 2 é zero).

</details>

<details>
<summary>Ver resposta</summary>

```python
numeros = [1, 2, 3, 4, 5, 6]
print([n * 10 for n in numeros])
print([n for n in numeros if n % 2 == 0])
print([n + 1 for n in numeros if n > 4])
```

Saída:

```text
[10, 20, 30, 40, 50, 60]
[2, 4, 6]
[6, 7]
```

Na última, o filtro acontece primeiro (só 5 e 6 passam), depois cada um ganha `+ 1`.

</details>

#### Exercício 2: Compreensão de dicionário

<!-- no-verify -->
```python
estoque = {"maçãs": 0, "peras": 4, "ameixas": 0, "figos": 2}
disponivel = {fruta: qtd for fruta, qtd in estoque.items() if qtd > 0}
print(disponivel)
```

<details>
<summary>Ver resposta</summary>

```python
estoque = {"maçãs": 0, "peras": 4, "ameixas": 0, "figos": 2}
disponivel = {fruta: qtd for fruta, qtd in estoque.items() if qtd > 0}
print(disponivel)
```

Saída:

```text
{'peras': 4, 'figos': 2}
```

</details>

### Conserte o erro

#### Exercício 3: Ordem errada

Isto deveria dar `['PÃO', 'LEITE']` (só os itens com 5 letras ou menos, em maiúsculas), mas dá erro de escrita (`SyntaxError`). Conserte.

<!-- no-verify -->
```python
itens = ["pão", "chocolate", "leite"]
curtos = [for item in itens item.upper() if len(item) <= 5]
print(curtos)
```

<details>
<summary>Ver resposta</summary>

```python
itens = ["pão", "chocolate", "leite"]
curtos = [item.upper() for item in itens if len(item) <= 5]
print(curtos)
```

Saída:

```text
['PÃO', 'LEITE']
```

A ordem é sempre: o que guardar, depois o `for`, depois o `if` opcional.

</details>

### Escreva você

#### Exercício 4: Do laço para a compreensão

Reescreva este laço como uma compreensão de lista. A saída tem que ser a mesma.

<!-- no-verify -->
```python
cidades = ["recife", "natal", "belém"]
titulos = []
for cidade in cidades:
    titulos.append(cidade.title())
print(titulos)
```

<details>
<summary>Ver resposta</summary>

```python
cidades = ["recife", "natal", "belém"]
titulos = [cidade.title() for cidade in cidades]
print(titulos)
```

Saída:

```text
['Recife', 'Natal', 'Belém']
```

</details>

#### Exercício 5: Da compreensão para o laço

Agora o contrário: reescreva esta compreensão como um `for` normal com `.append()`.

<!-- no-verify -->
```python
palavras = ["sol", "luar", "céu", "arco-íris"]
longas = [p for p in palavras if len(p) > 3]
print(longas)
```

<details>
<summary>Ver resposta</summary>

```python
palavras = ["sol", "luar", "céu", "arco-íris"]
longas = []
for p in palavras:
    if len(p) > 3:
        longas.append(p)
print(longas)
```

Saída:

```text
['luar', 'arco-íris']
```

Saber ir e voltar é a habilidade de verdade. Se uma compreensão um dia confundir você, reescreva como laço.

</details>

#### Exercício 6: Títulos dos livros não lidos

Usando uma compreensão de lista, crie uma lista só com os títulos dos livros que ainda não foram lidos.

<!-- no-verify -->
```python
livros = [
    {"titulo": "Dom Casmurro", "lido": True},
    {"titulo": "Emma", "lido": False},
    {"titulo": "Ubik", "lido": False},
]
```

<details>
<summary>Dica</summary>

`not livro["lido"]` é `True` quando o livro não foi lido.

</details>

<details>
<summary>Ver resposta</summary>

```python
livros = [
    {"titulo": "Dom Casmurro", "lido": True},
    {"titulo": "Emma", "lido": False},
    {"titulo": "Ubik", "lido": False},
]
para_ler = [livro["titulo"] for livro in livros if not livro["lido"]]
print(para_ler)
```

Saída:

```text
['Emma', 'Ubik']
```

</details>

## Revisão

#### Revisão 1: JSON (lição anterior)

Qual função você usaria em cada caso: `json.dump`, `json.dumps`, `json.load` ou `json.loads`?

1. Ler um arquivo `.json` para uma lista.
2. Transformar um dicionário num texto para imprimir.
3. Salvar uma lista num arquivo `.json`.
4. Transformar o texto `'{"a": 1}'` num dicionário.

<details>
<summary>Ver resposta</summary>

1. `json.load(arquivo)`
2. `json.dumps(dados)`
3. `json.dump(dados, arquivo)`
4. `json.loads(texto)`

O **s** é de **string** (texto). Sem **s**, é arquivo.

</details>

#### Revisão 2: Conjuntos (tuplas e conjuntos)

O que isto imprime?

<!-- no-verify -->
```python
a = {1, 2, 3, 4}
b = {3, 4, 5}
print(sorted(a & b))
print(sorted(a - b))
print(len(a | b))
```

<details>
<summary>Ver resposta</summary>

```python
a = {1, 2, 3, 4}
b = {3, 4, 5}
print(sorted(a & b))
print(sorted(a - b))
print(len(a | b))
```

Saída:

```text
[3, 4]
[1, 2]
5
```

</details>

## Resumo

- `[expressao for item in itens]` constrói uma lista nova. É a versão curta de um `for` com `.append()`.
- Acrescente um filtro no final: `[x for x in itens if condicao]`.
- Com chaves você ganha um conjunto `{x for x in itens}` ou um dicionário `{c: v for c, v in d.items()}`.
- Leia pelo meio: "para cada item em itens, guarde isto".
- Se fica comprida, confusa ou só imprime coisas, use um laço normal.

## Se você travar

- **`SyntaxError: invalid syntax`** numa compreensão: confira a ordem. Primeiro o que guardar, depois `for ... in ...`, e o `if` por último.
- **`NameError`**: a variável usada na frente não é a mesma do `for`. Os nomes têm que bater.
- Não está entendendo uma compreensão que encontrou por aí? Reescreva como um `for` com `.append()`, linha por linha, e imprima a lista dentro do laço para ver ela crescer.
- Ainda com dúvida? Veja [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Pode seguir para o próximo módulo se você consegue, sem olhar:

- [ ] Transformar um `for` com `.append()` numa compreensão.
- [ ] Transformar uma compreensão com `if` de volta num `for`.
- [ ] Pegar uma lista de dicionários e fazer uma lista só com um campo deles, filtrando por uma condição.

<!-- nav:start -->

---

[← Anterior: JSON](03-json.md) · [Índice](../README.md) · [Próxima: 07 · Organizando o código →](../07-organizando-o-codigo/README.md)

<!-- nav:end -->
