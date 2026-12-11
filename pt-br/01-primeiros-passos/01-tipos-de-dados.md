# Tipos de dados e variáveis

> **Em uma frase:** uma variável é um nome que aponta para um valor, e todo valor tem um tipo que decide o que você pode fazer com ele.

**Tempo:** cerca de 45 minutos · **Você precisa de:** [Seu primeiro programa](../00-conheca-seu-computador/04-seu-primeiro-programa.md) · **Ao final você vai saber:** criar variáveis, prever o valor delas, diferenciar os quatro tipos básicos e converter de um para outro

## Por que importa

Quase toda linha de um programa cria um valor, dá um nome a ele ou usa esse valor. Se você sabe o que um nome guarda e de que tipo ele é, consegue prever o que o seu código vai fazer. A maioria dos erros de iniciante acontece quando um nome guarda algo diferente do que a gente esperava.

## Analogia

Pense numa **etiqueta** colada num pote da sua cozinha. O pote guarda alguma coisa (açúcar, arroz, café). A etiqueta é só um nome para você achar o pote depois. Você pode descolar a etiqueta e colar em outro pote: o nome continua o mesmo, mas agora aponta para outra coisa.

O **tipo** é o que tem dentro do pote. Dá para adoçar o café com açúcar, mas não dá para colocar arroz na cafeteira. Do mesmo jeito, o Python deixa você somar dois números, mas reclama se você tentar somar um número com um texto.

## A ideia, passo a passo

### Criando uma variável

Você cria uma variável com o sinal `=`. Isso se chama **atribuição**. Leia da direita para a esquerda: "pegue o valor da direita e dê a ele o nome da esquerda".

```python
xicaras = 3
print(xicaras)
```

Saída:

```text
3
```

O `=` no Python **não** quer dizer "é igual a", como na matemática. Ele quer dizer "guarde este valor com este nome". (Para comparar valores existe o `==`, que você vai ver no módulo 02.)

### Usando variáveis em contas

Depois que um valor tem nome, você pode usar o nome em qualquer lugar onde usaria o valor.

```python
argila_por_tigela = 400
tigelas = 3
argila_necessaria = argila_por_tigela * tigelas
print(argila_necessaria)
```

Saída:

```text
1200
```

Uma ceramista precisa de 400 gramas de argila para cada tigela. O Python primeiro calcula `argila_por_tigela * tigelas`, que dá `1200`, e depois guarda esse resultado com o nome `argila_necessaria`.

### Reatribuição: vale o valor mais recente

Você pode dar um valor novo a um nome a qualquer momento. O Python executa o arquivo **de cima para baixo**, uma linha depois da outra, e um nome sempre guarda o valor **mais recente** que recebeu.

```python
a = 2
a = 0
b = 5
c = a + b
print(c)
```

Saída:

```text
5
```

Quando o Python chega em `c = a + b`, o `a` já vale `0`, então `c` é `0 + 5`.

Uma variável pode até usar o próprio valor antigo para calcular um novo:

```python
passos = 10
passos = passos + 5
print(passos)
```

Saída:

```text
15
```

Leia a segunda linha pela direita: "pegue o `passos` atual (10), some 5 e guarde o resultado de volta em `passos`".

### Nomes: regras e bons hábitos

- Nomes podem ter letras, números e `_`, mas não podem começar com número: `total2` pode, `2total` não.
- Sem espaços: use `_` no lugar, como em `primeiro_nome`.
- Evite acentos e `ç` nos nomes (`preco`, não `preço`). O Python até aceita, mas eles complicam a vida quando você troca de computador ou de teclado.
- **Maiúsculas e minúsculas fazem diferença.** `Nome` e `nome` são duas variáveis diferentes.

```python
nome = "Ana"
Nome = "Bia"
print(nome)
print(Nome)
```

Saída:

```text
Ana
Bia
```

Um bom nome diz o que o valor significa: `preco` é melhor que `p`, e `total_xicaras` é melhor que `x`.

### Os tipos básicos

| Tipo | O que é | Exemplos |
|---|---|---|
| `int` | número inteiro | `10`, `0`, `-3` |
| `float` | número com ponto decimal | `3.14`, `0.5`, `10.0` |
| `str` | texto (string), sempre entre aspas | `"olá"`, `'10'`, `""` |
| `bool` | verdadeiro ou falso (booleano) | `True`, `False` |

Atenção: no Python, a casa decimal é marcada com **ponto**, não com vírgula. Escreva `3.14`, nunca `3,14`.

Você pode perguntar ao Python o tipo de qualquer valor com `type()`:

```python
print(type(10))
print(type(10.0))
print(type("10"))
print(type(True))
```

Saída:

```text
<class 'int'>
<class 'float'>
<class 'str'>
<class 'bool'>
```

Olhe com calma: `10`, `10.0` e `"10"` parecem parecidos para uma pessoa, mas para o Python são três tipos diferentes. São as aspas que fazem de `"10"` um texto.

`True` e `False` são escritos com a primeira letra maiúscula e sem aspas.

### Contas

| Operador | Significado | Exemplo | Resultado |
|---|---|---|---|
| `+` | somar | `7 + 2` | `9` |
| `-` | subtrair | `7 - 2` | `5` |
| `*` | multiplicar | `7 * 2` | `14` |
| `/` | dividir | `7 / 2` | `3.5` |

```python
print(7 + 2)
print(7 * 2)
print(7 / 2)
print(6 / 2)
```

Saída:

```text
9
14
3.5
3.0
```

Repare que `/` sempre dá um `float`, mesmo quando a divisão é exata: `6 / 2` é `3.0`, não `3`.

### Dicas de tipo não obrigam nada

Às vezes você vai ver uma variável escrita assim:

```python
a: int = 10
print(a)
```

Saída:

```text
10
```

O pedaço `: int` é uma **dica de tipo** (em inglês, *type hint*): um recado para as pessoas (e para o seu editor) dizendo "isto deveria ser um número inteiro". O Python em si **não** obriga ninguém a seguir. Isto aqui roda normalmente:

```python
a: int = 10
a = "dez"
print(a)
```

Saída:

```text
dez
```

Dicas de tipo são úteis como documentação, mas não são um cadeado.

### Convertendo entre tipos

Você pode transformar um valor em outro tipo com `int()`, `float()` e `str()`:

```python
print(int("42") + 1)
print(float("2.5") * 2)
print(str(7) + "7")
```

Saída:

```text
43
5.0
77
```

- `int("42")` transforma o texto `"42"` no número `42`, então somar 1 dá `43`.
- `str(7)` transforma o número `7` no texto `"7"`, então o `+` junta os textos e dá `"77"`.

`int()` aplicado a um float corta a parte decimal (ele não arredonda):

```python
print(int(3.9))
```

Saída:

```text
3
```

## Erros comuns

### Usar uma variável antes de criar

O Python lê de cima para baixo. Se você usa um nome antes de dar um valor a ele, o Python não sabe do que você está falando.

<!-- error -->
```python
print(total)
total = 10
```

```text
NameError: name 'total' is not defined
```

A mensagem diz: "o nome `total` não está definido". **Como resolver:** crie a variável primeiro e use depois.

```python
total = 10
print(total)
```

```text
10
```

### Maiúscula ou minúscula trocada

<!-- error -->
```python
cidade = "Lisboa"
print(Cidade)
```

```text
NameError: name 'Cidade' is not defined. Did you mean: 'cidade'?
```

`Cidade` e `cidade` são nomes diferentes. O Python até sugere o nome que você provavelmente quis dizer ("Did you mean", ou seja, "você quis dizer"). **Como resolver:** use exatamente a mesma grafia: `print(cidade)`.

### Transformar em número um texto que não é número

<!-- error -->
```python
idade = int("trinta")
```

```text
ValueError: invalid literal for int() with base 10: 'trinta'
```

`int()` só funciona com textos que parecem um número inteiro, como `"30"`. Um **ValueError** quer dizer "o tipo está certo, mas o conteúdo não".

### Esquecer que aspas fazem um texto

```python
a = "5"
b = "3"
print(a + b)
```

```text
53
```

Isso não dá erro, e é por isso que engana. Os dois valores são texto, então o `+` cola um no outro em vez de somar. **Como resolver:** tire as aspas (`a = 5`), ou converta com `int(a) + int(b)`.

## Exercícios

### Preveja a saída

Leia o código, anote o que ele imprime e só então abra a resposta.

#### Exercício 1: Vale o último

```python
cafe = 1
cafe = 2
cafe = 3
print(cafe)
```

<details>
<summary>Ver resposta</summary>

```text
3
```

Cada linha substitui o valor anterior. Quando o `print` roda, `cafe` vale `3`.

</details>

#### Exercício 2: A ordem importa

```python
x = 4
y = x + 1
x = 10
print(y)
```

<details>
<summary>Ver resposta</summary>

```text
5
```

O `y` foi calculado quando `x` ainda valia `4`, então `y` é `5`. Mudar o `x` depois **não** volta lá e muda o `y`.

</details>

#### Exercício 3: Qual é o tipo?

```python
print(type(3))
print(type("3"))
print(type(3.0))
print(type(False))
```

<details>
<summary>Ver resposta</summary>

```text
<class 'int'>
<class 'str'>
<class 'float'>
<class 'bool'>
```

As aspas fazem de `"3"` um `str`. O ponto decimal faz de `3.0` um `float`.

</details>

#### Exercício 4: Divisão

```python
print(10 / 2)
print(10 / 4)
```

<details>
<summary>Ver resposta</summary>

```text
5.0
2.5
```

`/` sempre produz um `float`, então até `10 / 2` aparece como `5.0`.

</details>

### Conserte o erro

#### Exercício 5: A variável que falta

Este programa deveria imprimir `25`, mas dá erro. Conserte.

<!-- no-verify -->
```python
largura = 5
area = largura * altura
altura = 5
print(area)
```

<details>
<summary>Dica</summary>

O Python executa linha por linha, de cima para baixo. Qual linha usa `altura`, e quando `altura` é criada?

</details>

<details>
<summary>Ver resposta</summary>

```python
largura = 5
altura = 5
area = largura * altura
print(area)
```

```text
25
```

`altura` precisa existir antes da linha que usa ela.

</details>

#### Exercício 6: Texto que deveria ser número

Isto deveria imprimir `15`, mas imprime `105`. Conserte.

<!-- no-verify -->
```python
sacos = "10"
extra = "5"
print(sacos + extra)
```

<details>
<summary>Ver resposta</summary>

```python
sacos = 10
extra = 5
print(sacos + extra)
```

```text
15
```

Com aspas, os dois valores eram texto e o `+` juntou um com o outro. Sem aspas, são números e o `+` soma. Outra correção possível: `print(int(sacos) + int(extra))`.

</details>

### Escreva você

#### Exercício 7: Pizza para todo mundo

Crie uma variável `fatias_por_pizza` com `8` e uma variável `pizzas` com `3`. Calcule o total de fatias numa variável `total_fatias` e imprima.

<details>
<summary>Ver resposta</summary>

```python
fatias_por_pizza = 8
pizzas = 3
total_fatias = fatias_por_pizza * pizzas
print(total_fatias)
```

```text
24
```

</details>

#### Exercício 8: Juntando dinheiro

Você tem `100` guardados. Todo mês você guarda mais `25`. Usando **uma variável só**, chamada `poupanca`, some 25 três vezes (uma linha por mês) e imprima o valor final.

<details>
<summary>Dica</summary>

Use o padrão `poupanca = poupanca + 25`.

</details>

<details>
<summary>Ver resposta</summary>

```python
poupanca = 100
poupanca = poupanca + 25
poupanca = poupanca + 25
poupanca = poupanca + 25
print(poupanca)
```

```text
175
```

</details>

#### Exercício 9: De texto para número

A variável `digitado = "1990"` guarda um ano como texto. Converta para número, calcule quantos anos tem em 2026 quem nasceu naquele ano e imprima o resultado.

<details>
<summary>Ver resposta</summary>

```python
digitado = "1990"
ano = int(digitado)
idade = 2026 - ano
print(idade)
```

```text
36
```

</details>

## Resumo

- `=` guarda um valor com um nome. Leia da direita para a esquerda.
- O Python executa de cima para baixo, e um nome sempre guarda o valor mais recente.
- Nomes diferenciam maiúsculas de minúsculas: `total` e `Total` são diferentes.
- Os quatro tipos básicos são `int`, `float`, `str` e `bool`. Use `type()` para conferir.
- Converta com `int()`, `float()` e `str()`. Aspas sempre querem dizer texto.

## Se você travar

- **`NameError: name '...' is not defined`** ("o nome ... não está definido"): você usou um nome antes de criar, ou escreveu de outro jeito (lembre: `Total` e `total` são diferentes). Veja o número da linha na mensagem e confira a grafia e a ordem das linhas.
- **`ValueError: invalid literal for int()`**: você usou `int()` num texto que não é um número inteiro, como `"trinta"` ou `"2.5"`. Para decimais, use `float()`.
- **Um número que parece colado, como `53` em vez de `8`**: os dois valores são texto. Procure aspas em volta deles.
- Ainda sem sair do lugar? Releia [A ideia, passo a passo](#a-ideia-passo-a-passo) e siga o roteiro de [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Você pode seguir para a próxima aula se consegue, sem olhar:

- [ ] Dizer o que uma variável guarda depois de ser reatribuída duas ou três vezes.
- [ ] Dizer o tipo de `10`, `10.0`, `"10"` e `True`.
- [ ] Transformar o texto `"42"` em número e somar 1.

<!-- nav:start -->

---

[← Anterior: 01 · Primeiros passos](README.md) · [Índice](../README.md) · [Próxima: Textos: trabalhando com strings →](02-textos.md)

<!-- nav:end -->
