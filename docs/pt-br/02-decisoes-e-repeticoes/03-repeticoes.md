# Repetições: fazendo de novo e de novo

> **Em uma frase:** uma repetição (ou laço, *loop* em inglês) executa o mesmo bloco de código várias vezes, por exemplo uma vez para cada item de uma lista.

**Tempo:** cerca de 90 a 120 minutos · **Você precisa de:** [02 · Listas](02-listas.md) · **Ao final você vai saber:** repetir código com `for` e `while`, numerar itens com `enumerate`, contar e somar coisas e parar uma repetição com `break`

## Por que importa

Imagine imprimir uma lista de 500 contatos com um `print` para cada contato. Você precisaria de 500 linhas, e o programa quebraria no dia em que você adicionasse o contato número 501. Um laço diz: "para **cada** contato, imprima". Três linhas, e funciona para qualquer quantidade de contatos.

Computadores são ótimos em repetir. Laços são o jeito de pedir que eles repitam.

## Analogia

Pense em lavar a louça depois do jantar. Você não tem um plano diferente para cada prato. Você tem **uma** rotina (esfregar, enxaguar, pôr no escorredor) e repete essa rotina **para cada** peça da pia. Quando a pia esvazia, você para.

- A pia é a **lista**.
- A rotina é o **bloco** do laço.
- "A peça que está na minha mão agora" é a **variável do laço**.

## A ideia, passo a passo

### for: uma vez para cada item

```python
mercado = ["leite", "ovos", "pão"]

for item in mercado:
    print(item)

print("Pronto!")
```

Saída:

```text
leite
ovos
pão
Pronto!
```

Como ler: "**para** cada `item` **em** `mercado`, imprima o item."

O que acontece por trás:

1. O Python pega o primeiro item (`"leite"`), coloca na variável `item` e executa o bloco.
2. Pega o segundo item (`"ovos"`), coloca em `item` e executa o bloco de novo.
3. O mesmo com `"pão"`.
4. Não há mais itens, então o laço termina e o Python continua com `print("Pronto!")`.

Como no `if`, a linha do `for` termina com `:` e o bloco é indentado. `print("Pronto!")` não está indentado, então executa uma vez só, depois do laço.

Quem escolhe o nome da variável do laço é você. Escolha um nome que descreva **um** item: `for item in mercado`, `for nome in nomes`, `for preco in precos`.

### Fazendo mais coisas dentro do laço

O bloco pode ter várias linhas e pode usar f-strings, `if`, tudo o que você já sabe:

```python
precos = [12, 45, 8, 60]

for preco in precos:
    if preco > 40:
        print(f"{preco} reais: caro")
    else:
        print(f"{preco} reais: ok")
```

Saída:

```text
12 reais: ok
45 reais: caro
8 reais: ok
60 reais: caro
```

Repare na indentação: o `if` está dentro do `for` (4 espaços), e o `print` está dentro do `if` (8 espaços).

### Percorrendo um texto

Um texto é uma sequência de caracteres, então você também pode percorrê-lo:

```python
for letra in "olá":
    print(letra)
```

Saída:

```text
o
l
á
```

### range: repetir um número de vezes

Às vezes você não tem uma lista, só quer repetir algo algumas vezes. `range` ("intervalo") cria uma sequência de números:

```python
for numero in range(5):
    print(numero)
```

Saída:

```text
0
1
2
3
4
```

`range(5)` dá **5 números**, começando no 0 e parando **antes** do 5. É a mesma regra dos índices e das fatias.

Você pode escolher onde começar:

```python
for numero in range(1, 6):
    print(numero)
```

Saída:

```text
1
2
3
4
5
```

`range(1, 6)` quer dizer "do 1 até o 6, sem incluir o 6". Você também pode passar um terceiro número, o **passo**:

```python
for numero in range(0, 21, 5):
    print(numero)
```

Saída:

```text
0
5
10
15
20
```

### enumerate: o item e a posição dele

Quando você precisa numerar itens, use `enumerate` ("enumerar"). Ele dá duas coisas a cada volta: a posição **e** o item.

```python
mercado = ["leite", "ovos", "pão"]

for indice, item in enumerate(mercado):
    print(indice, item)
```

Saída:

```text
0 leite
1 ovos
2 pão
```

Repare nas duas variáveis, separadas por vírgula: `indice, item`. A primeira recebe a posição, a segunda recebe o item.

As pessoas costumam contar a partir do 1, não do 0. `enumerate` aceita `start=1` ("começar em 1"):

```python
mercado = ["leite", "ovos", "pão"]

for numero, item in enumerate(mercado, start=1):
    print(f"{numero}. {item}")
```

Saída:

```text
1. leite
2. ovos
3. pão
```

### Contando: o padrão do contador

Um **contador** é uma variável que começa em 0 e sobe de 1 em 1 toda vez que algo acontece.

```python
notas = [7, 4, 9, 5, 10, 3]
aprovados = 0

for nota in notas:
    if nota >= 6:
        aprovados = aprovados + 1

print(f"{aprovados} alunos foram aprovados.")
```

Saída:

```text
3 alunos foram aprovados.
```

O contador é criado **antes** do laço (para começar em 0 uma vez só) e impresso **depois** do laço (quando toda a contagem já terminou).

`aprovados = aprovados + 1` também pode ser escrito `aprovados += 1`. Os dois querem dizer a mesma coisa: "pegue o valor atual, some 1 e guarde de volta".

### Somando: o padrão do acumulador

Um **acumulador** é como um contador, mas em vez de somar 1, ele soma cada valor:

```python
carrinho = [12.50, 3.00, 8.25]
total = 0

for preco in carrinho:
    total += preco

print(f"Total: {total}")
```

Saída:

```text
Total: 23.75
```

É isso que o `sum()` faz por você. Vale a pena escrever à mão porque o mesmo padrão funciona para coisas que o `sum()` não faz, como somar só alguns itens.

### Montando uma lista nova

Comece com uma lista vazia e use `append` dentro do laço:

```python
nomes = ["ana", "bruno", "carla"]
com_maiuscula = []

for nome in nomes:
    com_maiuscula.append(nome.capitalize())

print(com_maiuscula)
```

Saída:

```text
['Ana', 'Bruno', 'Carla']
```

Você também pode montar uma lista só com **alguns** dos itens (isso se chama **filtrar**). Num ateliê de cerâmica, por exemplo, para separar as queimas que passaram de 1000 graus:

```python
queimas = [950, 1040, 980, 1220, 1000]
queimas_altas = []

for temperatura in queimas:
    if temperatura > 1000:
        queimas_altas.append(temperatura)

print(queimas_altas)
```

Saída:

```text
[1040, 1220]
```

### while: repetir enquanto uma condição for verdadeira

O `for` repete uma vez por item. O `while` ("enquanto") repete **enquanto uma condição for verdadeira**. É como um `if` que continua perguntando de novo.

```python
contagem = 3

while contagem > 0:
    print(contagem)
    contagem = contagem - 1

print("Já!")
```

Saída:

```text
3
2
1
Já!
```

A cada vez que o bloco executa, `contagem` diminui 1. Quando chega a 0, a condição `contagem > 0` fica falsa e o laço termina.

A linha `contagem = contagem - 1` é essencial. Sem ela, `contagem` ficaria em 3 para sempre.

### break: sair do laço antes

`break` ("quebrar") para o laço na hora, mesmo que ainda haja itens.

```python
emails = ["ana@mail.com", "bruno.mail.com", "carla@mail.com"]

for email in emails:
    if "@" not in email:
        print(f"E-mail inválido encontrado: {email}")
        break
    print(f"{email} está ok")
```

Saída:

```text
ana@mail.com está ok
E-mail inválido encontrado: bruno.mail.com
```

`"carla@mail.com"` nunca foi conferido, porque o `break` encerrou o laço.

### O laço infinito, e como parar

Se a condição de um `while` nunca fica falsa, o laço nunca termina. Isso se chama **laço infinito**:

<!-- no-verify -->
```python
contador = 1

while contador > 0:
    print(contador)
    contador = contador + 1   # contador só cresce, então é sempre > 0
```

O terminal vai se encher de números e nunca parar. **Não entre em pânico.** Clique no terminal e aperte **Ctrl+C**. Isso para o programa que está rodando. Vai aparecer uma mensagem `KeyboardInterrupt`, que só quer dizer "a pessoa usuária me interrompeu".

Às vezes um laço infinito é de propósito, com um `break` dentro. Isso é comum em menus:

<!-- no-verify -->
```python
while True:
    resposta = input("Digite 'sair' para terminar: ")
    if resposta == "sair":
        break
    print(f"Você digitou: {resposta}")

print("Tchau!")
```

```console
PS C:\Users\voce\Projetos> python menu.py
Digite 'sair' para terminar: oi
Você digitou: oi
Digite 'sair' para terminar: sair
Tchau!
```

### for ou while?

| Use `for` quando... | Use `while` quando... |
|---|---|
| você tem uma lista (ou texto, ou range) para percorrer | você não sabe quantas vezes vai repetir |
| "faça isto para cada item" | "continue fazendo isto até algo acontecer" |
| exemplo: imprimir cada contato | exemplo: continuar perguntando até a senha estar certa |

Na dúvida, comece pelo `for`. Ele não vira um laço infinito sem querer.

## Erros comuns

### Esquecer de indentar o bloco

<!-- error -->
```python
for item in ["a", "b"]:
print(item)
```

```text
    print(item)
    ^^^^^
IndentationError: expected an indented block after 'for' statement on line 1
```

"Esperava um bloco indentado depois do `for` da linha 1". Igual ao `if`, as linhas de dentro de um `for` precisam estar indentadas.

### Zerar o total dentro do laço

```python
carrinho = [10, 20, 30]

for preco in carrinho:
    total = 0
    total += preco

print(total)
```

Saída:

```text
30
```

O total deveria ser 60. O problema: `total = 0` está **dentro** do laço, então volta a 0 a cada item. Só o último preço sobrevive. Mova para antes do laço:

```python
carrinho = [10, 20, 30]
total = 0

for preco in carrinho:
    total += preco

print(total)
```

Saída:

```text
60
```

### Imprimir dentro do laço quando você queria depois

```python
carrinho = [10, 20, 30]
total = 0

for preco in carrinho:
    total += preco
    print(total)
```

Saída:

```text
10
30
60
```

Como o `print` está indentado, ele executa a cada volta. Se você só quer o resultado final, tire a indentação para o `print` executar uma vez, depois do laço.

### Um a menos com range

```python
for dia in range(1, 7):
    print(f"Dia {dia}")
```

Saída:

```text
Dia 1
Dia 2
Dia 3
Dia 4
Dia 5
Dia 6
```

Se você queria 7 dias, precisa de `range(1, 8)`. O número de parada nunca entra.

### Esquecer de mudar a condição do while

Se a variável da condição nunca muda, o laço nunca termina. Todo `while` deveria ter uma linha dentro que o aproxima do fim (como `contagem = contagem - 1`). Se travar, aperte **Ctrl+C**.

## Exercícios

### Preveja a saída

#### Exercício 1: for simples

```python
cores = ["vermelho", "verde", "azul"]

for cor in cores:
    print(f"Eu gosto de {cor}")
print("É isso")
```

<details>
<summary>Ver resposta</summary>

```text
Eu gosto de vermelho
Eu gosto de verde
Eu gosto de azul
É isso
```

O laço executa uma vez por cor. O último `print` não está indentado, então executa uma vez, depois do laço.

</details>

#### Exercício 2: Contador

```python
palavras = ["sol", "lua", "céu", "estrela", "mar"]
contagem = 0

for palavra in palavras:
    if len(palavra) == 3:
        contagem += 1

print(contagem)
```

<details>
<summary>Ver resposta</summary>

```text
4
```

`"sol"`, `"lua"`, `"céu"` e `"mar"` têm 3 letras. `"estrela"` tem 7.

</details>

#### Exercício 3: range e while

```python
for i in range(2, 5):
    print(i)

n = 10
while n > 4:
    n = n - 3
print(n)
```

<details>
<summary>Ver resposta</summary>

```text
2
3
4
4
```

`range(2, 5)` dá 2, 3, 4. Depois `n` vai de 10 para 7 e depois para 4. Quando `n` é 4, `4 > 4` é falso, então o laço para e imprime 4.

</details>

### Conserte o bug

#### Exercício 4: O cardápio numerado

Isto deveria imprimir um cardápio numerado a partir do 1, mas começa no 0. Corrija.

<!-- no-verify -->
```python
cardapio = ["Expresso", "Cappuccino", "Chá"]

for numero, bebida in enumerate(cardapio):
    print(f"{numero}. {bebida}")
```

<details>
<summary>Ver resposta</summary>

```python
cardapio = ["Expresso", "Cappuccino", "Chá"]

for numero, bebida in enumerate(cardapio, start=1):
    print(f"{numero}. {bebida}")
```

Saída:

```text
1. Expresso
2. Cappuccino
3. Chá
```

</details>

#### Exercício 5: Contando itens caros

Este programa deveria contar quantos preços passam de 20, mas sempre imprime 1 ou 0. Corrija.

<!-- no-verify -->
```python
precos = [25, 10, 30, 40, 5]

for preco in precos:
    caros = 0
    if preco > 20:
        caros += 1

print(caros)
```

<details>
<summary>Ver resposta</summary>

```python
precos = [25, 10, 30, 40, 5]
caros = 0

for preco in precos:
    if preco > 20:
        caros += 1

print(caros)
```

Saída:

```text
3
```

O contador precisa começar **antes** do laço. Dentro do laço, ele voltava a 0 a cada item.

</details>

### Escreva você

#### Exercício 6: Lista de compras

Dada `mercado = ["arroz", "feijão", "tomate", "cebola"]`, imprima cada item numerado a partir do 1 e, depois, a linha `4 itens no total`, usando `len()`.

<details>
<summary>Ver resposta</summary>

```python
mercado = ["arroz", "feijão", "tomate", "cebola"]

for numero, item in enumerate(mercado, start=1):
    print(f"{numero}. {item}")

print(f"{len(mercado)} itens no total")
```

Saída:

```text
1. arroz
2. feijão
3. tomate
4. cebola
4 itens no total
```

</details>

#### Exercício 7: Total sem sum

Dado `gastos = [35.0, 12.5, 80.0, 7.5]`, calcule o total **usando um laço** (sem `sum`) e imprima `Total gasto: 135.0`.

<details>
<summary>Ver resposta</summary>

```python
gastos = [35.0, 12.5, 80.0, 7.5]
total = 0

for gasto in gastos:
    total += gasto

print(f"Total gasto: {total}")
```

Saída:

```text
Total gasto: 135.0
```

</details>

#### Exercício 8: Palavras curtas

Dada `palavras = ["chá", "café", "leite", "água", "gelo"]`, monte uma lista nova chamada `curtas` só com as palavras de **4 letras ou menos** e imprima.

<details>
<summary>Ver resposta</summary>

```python
palavras = ["chá", "café", "leite", "água", "gelo"]
curtas = []

for palavra in palavras:
    if len(palavra) <= 4:
        curtas.append(palavra)

print(curtas)
```

Saída:

```text
['chá', 'café', 'água', 'gelo']
```

</details>

#### Exercício 9: Tabuada

Usando `range`, imprima a tabuada do 7, de `7 x 1 = 7` até `7 x 10 = 70`.

<details>
<summary>Ver resposta</summary>

```python
for i in range(1, 11):
    print(f"7 x {i} = {7 * i}")
```

Saída:

```text
7 x 1 = 7
7 x 2 = 14
7 x 3 = 21
7 x 4 = 28
7 x 5 = 35
7 x 6 = 42
7 x 7 = 49
7 x 8 = 56
7 x 9 = 63
7 x 10 = 70
```

`range(1, 11)` porque o número de parada não entra.

</details>

## Revisão

#### Revisão 1: Vogais

Conte quantas vogais há no texto `"programar faz bem"`. (Isso mistura laços, `in` e um contador.)

<details>
<summary>Dica</summary>

Percorra cada letra. Para cada letra, confira se ela está `in "aeiou"`.

</details>

<details>
<summary>Ver resposta</summary>

```python
texto = "programar faz bem"
vogais = 0

for letra in texto:
    if letra in "aeiou":
        vogais += 1

print(vogais)
```

Saída:

```text
5
```

o, a, a, a, e. Atenção: letras com acento, como `"é"`, não estão em `"aeiou"`. Para contá-las, você precisaria incluí-las no texto: `"aeiouáéíóúâêôãõ"`.

</details>

#### Revisão 2: Boletim

Dada `notas = [9, 4, 7, 10, 5]`, imprima cada nota com uma etiqueta, como `9: aprovado` ou `4: reprovado` (6 ou mais aprova). No fim, imprima a média.

<details>
<summary>Ver resposta</summary>

```python
notas = [9, 4, 7, 10, 5]

for nota in notas:
    if nota >= 6:
        print(f"{nota}: aprovado")
    else:
        print(f"{nota}: reprovado")

print(f"Média: {sum(notas) / len(notas)}")
```

Saída:

```text
9: aprovado
4: reprovado
7: aprovado
10: aprovado
5: reprovado
Média: 7.0
```

</details>

## Resumo

- `for item in minha_lista:` executa o bloco indentado uma vez para cada item. A variável do laço guarda o item da vez.
- `range(inicio, fim)` gera números para percorrer; o fim não entra. `enumerate(minha_lista, start=1)` dá a posição e o item.
- Contador: começa em 0 antes do laço, `+= 1` dentro. Acumulador: começa em 0 antes, `+= valor` dentro. Imprima depois do laço.
- Para montar uma lista, comece com `[]` antes do laço e use `append` dentro.
- `while` repete enquanto uma condição for verdadeira; algo dentro precisa mudá-la. `break` sai do laço antes. **Ctrl+C** para um programa travado.

## Se você travar

- **O programa nunca termina**: você está num laço infinito. Aperte **Ctrl+C** no terminal. Depois confira se algo dentro do seu `while` muda a condição.
- **Só o último item aparece, ou o total está errado**: confira a indentação. O `print` que deve executar para cada item precisa estar dentro do laço; o resultado final é impresso depois dele, sem indentação.
- **O total recomeça toda vez**: você colocou `total = 0` dentro do laço. Ele precisa vir **antes** do laço.
- **O `range` para um número antes**: o número de parada nunca entra. `range(1, 4)` dá 1, 2, 3.
- Ainda não deu certo? Siga os passos de [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Você pode seguir para a próxima aula se consegue, sem olhar:

- [ ] Escrever um `for` que imprime cada item de uma lista, numerado a partir do 1
- [ ] Somar os números de uma lista com um laço, sem `sum`
- [ ] Explicar quando você usaria `while` em vez de `for`

<!-- nav:start -->

---

[← Anterior: Listas: muitos valores num lugar só](02-listas.md) · [Índice](../README.md) · [Próxima: 03 · Funções →](../03-funcoes/README.md)

<!-- nav:end -->
