# Textos: trabalhando com strings

> **Em uma frase:** uma string (`str`) é um pedaço de texto entre aspas, e você pode juntar strings com `+` ou encaixar valores nelas com f-strings.

**Tempo:** cerca de 45 minutos · **Você precisa de:** [Tipos de dados e variáveis](01-tipos-de-dados.md) · **Ao final você vai saber:** escrever textos com aspas e quebras de linha, juntar textos com `+`, encaixar valores com f-strings e controlar o `print` com `sep` e `end`

## Por que importa

Quase todo programa conversa com uma pessoa: mostra uma mensagem, um total, uma lista, um cumprimento. Tudo isso é texto. Saber montar textos a partir de variáveis é uma das coisas que você vai usar todos os dias.

## Analogia

Pense numa **carta modelo** com espaços em branco: "Prezada ____, seu pedido de ____ xícaras chega no dia ____." A carta é a mesma para todo mundo; só os espaços mudam.

- **Concatenar** (`+`) é como recortar pedaços de papel e colar com fita. Funciona, mas todo pedaço precisa já ser papel (texto). Não dá para colar uma moeda ali.
- Uma **f-string** é a própria carta modelo: você escreve a frase inteira e marca os espaços com `{}`. O Python preenche para você, seja lá o que estiver dentro.

## A ideia, passo a passo

### Aspas

Uma string é um texto entre aspas. Aspas simples e duplas funcionam do mesmo jeito:

```python
print("Olá")
print('Olá')
```

Saída:

```text
Olá
Olá
```

Escolha um estilo e mantenha. Aspas duplas são práticas quando o texto tem um apóstrofo: `"Pingo d'água"`.

### Quebra de linha com `\n`

`\n` dentro de uma string quer dizer "comece uma linha nova aqui". Ele é escrito com dois caracteres, mas conta como um só caractere invisível.

```python
print("Primeira linha\nSegunda linha")
```

Saída:

```text
Primeira linha
Segunda linha
```

### Juntando strings com `+` (concatenação)

```python
nome = "Maria"
sobrenome = "Silva"
print(nome + " " + sobrenome)
```

Saída:

```text
Maria Silva
```

O `+` não coloca espaços por você. O `" "` no meio é uma string com um espaço só.

### O `+` só junta texto com texto

Se você tenta juntar uma string com um número, o Python para:

<!-- error -->
```python
xicaras = 2
print("Xícaras: " + xicaras)
```

```text
TypeError: can only concatenate str (not "int") to str
```

A mensagem diz: "só dá para concatenar str (não "int") com str". O Python se recusa a adivinhar se você queria somar números ou juntar textos. Você precisa transformar o número em texto antes, com `str()`:

```python
xicaras = 2
print("Xícaras: " + str(xicaras))
```

Saída:

```text
Xícaras: 2
```

### f-strings: preenchendo os espaços

Coloque um `f` logo antes das aspas de abertura e escreva qualquer valor ou variável dentro de `{}`:

```python
nome = "Maria"
xicaras = 2
print(f"{nome} pediu {xicaras} xícaras.")
```

Saída:

```text
Maria pediu 2 xícaras.
```

Isso se chama **interpolação**. Repare que você **não** precisou de `str(xicaras)`: a f-string transforma o valor em texto para você. É por isso que f-strings costumam ser a escolha mais fácil.

### Contas e chamadas de função dentro das `{}`

As `{}` aceitam qualquer expressão, não só uma variável. O Python calcula primeiro e depois coloca o resultado no texto.

```python
preco = 4.5
xicaras = 2
print(f"Total: {preco * xicaras}")
print(f"Um mais um é {1 + 1}")
print(f"A palavra 'café' tem {len('café')} letras")
```

Saída:

```text
Total: 9.0
Um mais um é 2
A palavra 'café' tem 4 letras
```

### O que acontece sem o `f`

Se você esquece o `f`, as chaves viram caracteres comuns:

```python
nome = "Maria"
print("Olá, {nome}")
print(f"Olá, {nome}")
```

Saída:

```text
Olá, {nome}
Olá, Maria
```

### `print` com vários valores, `sep` e `end`

O `print` pode receber vários valores separados por vírgula. Ele coloca um espaço entre eles sozinho:

```python
print("Total:", 9, "reais")
```

Saída:

```text
Total: 9 reais
```

Esse espaço vem de uma configuração chamada `sep` (de *separator*, separador). Você pode mudar:

```python
print("maçã", "banana", "pera", sep=", ")
print("maçã", "banana", "pera", sep="\n")
```

Saída:

```text
maçã, banana, pera
maçã
banana
pera
```

O `print` também coloca uma quebra de linha no **final** de tudo que imprime. Você muda isso com `end` (fim):

```python
print("Carregando", end="...")
print("pronto")
```

Saída:

```text
Carregando...pronto
```

### Qual o tamanho de uma string?

`len()` conta os caracteres, incluindo os espaços:

```python
print(len("chá"))
print(len("chá verde"))
```

Saída:

```text
3
9
```

### Passando por cada caractere

Uma string é uma sequência de caracteres, então um laço `for` consegue visitar um por um:

```python
for letra in "chá":
    print(letra)
```

Saída:

```text
c
h
á
```

Você vai estudar laços com calma no módulo 02.

## Erros comuns

### Juntar texto e número com `+`

<!-- error -->
```python
idade = 30
print("Eu tenho " + idade + " anos")
```

```text
TypeError: can only concatenate str (not "int") to str
```

**Correção 1:** converta com `str()`: `print("Eu tenho " + str(idade) + " anos")`.
**Correção 2 (geralmente mais bonita):** use uma f-string: `print(f"Eu tenho {idade} anos")`.

### Esquecer o `f`

```python
cidade = "Porto"
print("Eu moro no {cidade}")
```

```text
Eu moro no {cidade}
```

Não dá erro, só sai o texto errado. **Correção:** `print(f"Eu moro no {cidade}")`.

### Aspas que não combinam

<!-- error -->
```python
print("Olá')
```

```text
SyntaxError: unterminated string literal (detected at line 1)
```

A mensagem diz: "string não terminada (detectado na linha 1)". A string abriu com `"` e tentou fechar com `'`. O Python continua procurando a `"` de fechamento até o fim da linha. **Correção:** abra e feche com o mesmo tipo de aspas.

### Faltam espaços ao juntar

```python
nome = "Ana"
sobrenome = "Costa"
print(nome + sobrenome)
```

```text
AnaCosta
```

**Correção:** coloque o espaço por conta própria: `nome + " " + sobrenome`, ou use `f"{nome} {sobrenome}"`.

## Exercícios

### Preveja a saída

#### Exercício 1: Com e sem f

```python
comida = "sopa"
print("Eu gosto de {comida}")
print(f"Eu gosto de {comida}")
```

<details>
<summary>Ver resposta</summary>

```text
Eu gosto de {comida}
Eu gosto de sopa
```

Só a string com `f` na frente preenche o espaço.

</details>

#### Exercício 2: Juntando texto

```python
a = "5"
b = "5"
print(a + b)
print(f"{a}{b}")
```

<details>
<summary>Ver resposta</summary>

```text
55
55
```

Os dois são texto, então o `+` junta um com o outro. A f-string coloca um logo depois do outro, então o resultado é o mesmo.

</details>

#### Exercício 3: Separadores

```python
print("a", "b", "c")
print("a", "b", "c", sep="-")
print("a", "b", "c", sep="")
```

<details>
<summary>Ver resposta</summary>

```text
a b c
a-b-c
abc
```

O `sep` é o que vai **entre** os valores. Um `sep` vazio quer dizer nada no meio.

</details>

#### Exercício 4: Conta dentro das chaves

```python
macas = 3
print(f"{macas} maçãs")
print(f"{macas * 2} maçãs")
print(f"{macas} * 2 maçãs")
```

<details>
<summary>Ver resposta</summary>

```text
3 maçãs
6 maçãs
3 * 2 maçãs
```

Só o que está **dentro** das `{}` é calculado. Na terceira linha, o `* 2` está fora das chaves, então é só texto.

</details>

### Conserte o erro

#### Exercício 5: O cupom quebrado

Isto deveria imprimir `Total: 18 reais`, mas dá erro. Conserte de dois jeitos diferentes: um com `str()` e outro com f-string.

<!-- no-verify -->
```python
total = 18
print("Total: " + total + " reais")
```

<details>
<summary>Ver resposta</summary>

```python
total = 18
print("Total: " + str(total) + " reais")
print(f"Total: {total} reais")
```

```text
Total: 18 reais
Total: 18 reais
```

</details>

#### Exercício 6: Palavras grudadas

Isto imprime `Bomdia,Ana` em vez de `Bom dia, Ana`. Conserte.

<!-- no-verify -->
```python
saudacao = "Bom"
periodo = "dia,"
nome = "Ana"
print(saudacao + periodo + nome)
```

<details>
<summary>Ver resposta</summary>

```python
saudacao = "Bom"
periodo = "dia,"
nome = "Ana"
print(saudacao + " " + periodo + " " + nome)
```

```text
Bom dia, Ana
```

Ou com f-string: `print(f"{saudacao} {periodo} {nome}")`.

</details>

### Escreva você

#### Exercício 7: Pedido no café

Crie as variáveis `cliente = "Lucas"`, `bebida = "cappuccino"` e `preco = 9.5`. Imprima, usando uma f-string só:

```text
Lucas pediu um cappuccino por 9.5 reais.
```

<details>
<summary>Ver resposta</summary>

```python
cliente = "Lucas"
bebida = "cappuccino"
preco = 9.5
print(f"{cliente} pediu um {bebida} por {preco} reais.")
```

```text
Lucas pediu um cappuccino por 9.5 reais.
```

</details>

#### Exercício 8: Três linhas, um print

Usando um único `print` e `\n`, imprima:

```text
Leite
Ovos
Pão
```

<details>
<summary>Ver resposta</summary>

```python
print("Leite\nOvos\nPão")
```

```text
Leite
Ovos
Pão
```

Outro jeito: `print("Leite", "Ovos", "Pão", sep="\n")`.

</details>

#### Exercício 9: Tamanho da palavra

Crie `palavra = "abacaxi"` e imprima a frase abaixo, usando `len()` dentro de uma f-string:

```text
abacaxi tem 7 letras
```

<details>
<summary>Ver resposta</summary>

```python
palavra = "abacaxi"
print(f"{palavra} tem {len(palavra)} letras")
```

```text
abacaxi tem 7 letras
```

</details>

## Revisão

Estes retomam [Tipos de dados e variáveis](01-tipos-de-dados.md).

#### Revisão 1: Qual tipo?

O que isto imprime?

```python
valor = "12"
print(type(valor))
valor = 12
print(type(valor))
```

<details>
<summary>Ver resposta</summary>

```text
<class 'str'>
<class 'int'>
```

O mesmo nome primeiro guarda um texto, depois um número. O tipo pertence ao valor, não ao nome.

</details>

#### Revisão 2: Preço total

Crie `preco = 3` e `quantidade = 4`, calcule o total e imprima `Total: 12` usando uma f-string.

<details>
<summary>Ver resposta</summary>

```python
preco = 3
quantidade = 4
total = preco * quantidade
print(f"Total: {total}")
```

```text
Total: 12
```

</details>

## Resumo

- Uma string é um texto entre aspas. `\n` faz uma linha nova.
- O `+` junta strings, mas só strings: use `str()` para converter números.
- f-strings (`f"... {valor} ..."`) encaixam valores no texto e convertem por você.
- Tudo que está dentro das `{}` é calculado antes: variáveis, contas, até `len(...)`.
- O `print` coloca o `sep` entre os valores (um espaço, por padrão) e o `end` depois deles (uma quebra de linha, por padrão).

## Se você travar

- **`TypeError: can only concatenate str (not "int") to str`**: você usou `+` entre texto e número. Use uma f-string, ou envolva o número com `str()`.
- **Aparece `{nome}` na tela em vez do valor**: está faltando o `f` antes das aspas.
- **`SyntaxError: unterminated string literal`**: uma aspa foi aberta e nunca fechada, ou abriu com `"` e fechou com `'`. Confira o número da linha na mensagem.
- Ainda sem sair do lugar? Releia [f-strings: preenchendo os espaços](#f-strings-preenchendo-os-espaços) e siga o roteiro de [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Você pode seguir para a próxima aula se consegue, sem olhar:

- [ ] Explicar por que `"Total: " + 5` dá erro, e consertar de dois jeitos diferentes.
- [ ] Escrever uma f-string com uma variável e uma conta dentro das chaves.
- [ ] Imprimir três palavras na mesma linha separadas por `-`, usando `sep`.

<!-- nav:start -->

---

[← Anterior: Tipos de dados e variáveis](01-tipos-de-dados.md) · [Índice](../README.md) · [Próxima: Funções prontas do Python →](03-funcoes-prontas.md)

<!-- nav:end -->
