# Prática

> **Em uma frase:** exercícios pequenos, passo a passo, para fixar o módulo 01, com uma primeira prova de listas, laços e funções.

**Tempo:** cerca de 90 minutos, em uma ou duas sentadas · **Você precisa de:** [Funções prontas do Python](03-funcoes-prontas.md) · **Ao final você vai saber:** usar f-strings sem pensar duas vezes e ler programas curtos com funções, listas e laços `for`

## Como usar este arquivo

As partes 1 e 2 praticam o que você aprendeu neste módulo. As partes 3 a 5 dão uma **primeira prova** de três coisas que ganham aulas completas mais adiante: funções (módulo 03), listas e laços `for` (módulo 02). Não se preocupe se isso parecer novo: cada exercício mostra o que você precisa, e você vai rever tudo com calma depois.

- Siga a ordem. Os exercícios ficam um pouquinho mais difíceis a cada vez.
- Nos de **Preveja a saída**, anote a sua resposta no papel (ou nas suas anotações) **antes** de rodar qualquer coisa. É o melhor teste para saber se você entendeu de verdade.
- Nos outros, escreva o código num arquivo dentro da sua pasta `Projetos`, salve com `Ctrl+S` e rode com `python arquivo.py`.
- Abra a **Dica** só se não sair do lugar por mais de alguns minutos. Abra a **Resposta** só depois de tentar.
- Se uma resposta surpreender você, não só leia: digite, rode e mude alguma coisa para ver o que acontece.

Quer mais? Tem exercícios avulsos, sem resposta, em [Desafios](../desafios/README.md).

---

## Parte 1: Interpolação (f-strings)

#### Exercício 1: Preencha o espaço (preveja a saída)

```python
planta = "manjericão"
print(f"Eu rego o {planta} todo dia.")
```

<details>
<summary>Ver resposta</summary>

```text
Eu rego o manjericão todo dia.
```

</details>

#### Exercício 2: Cadê o f? (preveja a saída)

```python
livro = "Dom Casmurro"
print("Lendo {livro}")
print(f"Lendo {livro}")
```

<details>
<summary>Ver resposta</summary>

```text
Lendo {livro}
Lendo Dom Casmurro
```

Sem o `f`, `{livro}` são só caracteres, não a variável.

</details>

#### Exercício 3: Conta nas chaves (preveja a saída)

```python
preco = 5
print(f"Dois cafés custam {preco * 2} reais")
print(f"Dois cafés custam {preco} * 2 reais")
```

<details>
<summary>Ver resposta</summary>

```text
Dois cafés custam 10 reais
Dois cafés custam 5 * 2 reais
```

Só o que está dentro das `{}` é calculado.

</details>

#### Exercício 4: Do + para a f-string (escreva você)

Reescreva esta linha usando uma f-string, para não precisar de `str()`:

<!-- no-verify -->
```python
print("Você tem " + str(3) + " mensagens novas")
```

<details>
<summary>Ver resposta</summary>

```python
mensagens = 3
print(f"Você tem {mensagens} mensagens novas")
```

```text
Você tem 3 mensagens novas
```

</details>

#### Exercício 5: Uma apresentação curta (escreva você)

Crie três variáveis: `nome`, `cidade` e `idade` (use os seus dados). Imprima uma frase com as três, usando uma f-string só. Exemplo:

```text
Meu nome é Ana, moro em Lisboa e tenho 39 anos.
```

<details>
<summary>Ver resposta</summary>

```python
nome = "Ana"
cidade = "Lisboa"
idade = 39
print(f"Meu nome é {nome}, moro em {cidade} e tenho {idade} anos.")
```

```text
Meu nome é Ana, moro em Lisboa e tenho 39 anos.
```

</details>

---

## Parte 2: Funções (uma primeira prova)

Uma **função** é uma receita com nome: algumas linhas que você escreve uma vez e usa várias vezes. Funções ganham uma aula completa no módulo 03; aqui você só precisa de duas ideias.

Uma função tem dois momentos:

- **Definir** (`def nome(parametro):`) escreve a receita. Nada roda ainda.
- **Chamar** (`nome(argumento)`) executa a receita.

O nome que aparece na definição é um **parâmetro**. O valor que você passa na chamada é um **argumento**.

#### Exercício 6: Definida, mas nunca chamada (preveja a saída)

```python
def dizer_oi():
    print("Oi!")

print("Início")
print("Fim")
```

<details>
<summary>Ver resposta</summary>

```text
Início
Fim
```

`dizer_oi` foi definida, mas ninguém chamou, então `Oi!` nunca aparece.

</details>

#### Exercício 7: Chamada duas vezes (preveja a saída)

```python
def dizer_oi():
    print("Oi!")

print("Início")
dizer_oi()
dizer_oi()
print("Fim")
```

<details>
<summary>Ver resposta</summary>

```text
Início
Oi!
Oi!
Fim
```

Cada chamada executa o código da função uma vez, no momento da chamada.

</details>

#### Exercício 8: Parâmetro e argumento (preveja a saída)

```python
def cumprimentar(pessoa):
    print(f"Boa noite, {pessoa}")

cumprimentar("Marta")
cumprimentar("Joel")
```

<details>
<summary>Ver resposta</summary>

```text
Boa noite, Marta
Boa noite, Joel
```

`pessoa` é o parâmetro. Na primeira chamada ele recebe o argumento `"Marta"`; na segunda, `"Joel"`.

</details>

#### Exercício 9: Nome de fora, nome de dentro (preveja a saída)

```python
def mostrar_nome_do_arquivo(nome):
    print(f"Arquivo: {nome}")

nome_do_arquivo = "anotacoes.txt"
mostrar_nome_do_arquivo(nome_do_arquivo)
```

<details>
<summary>Dica</summary>

Quando a função é chamada, o parâmetro `nome` recebe o valor que `nome_do_arquivo` guarda.

</details>

<details>
<summary>Ver resposta</summary>

```text
Arquivo: anotacoes.txt
```

`nome_do_arquivo` (fora) e `nome` (dentro) são dois nomes diferentes, mas no momento da chamada guardam o mesmo valor. Repare também: `"anotacoes.txt"` é só **um texto com o nome de um arquivo**. Nenhum arquivo foi aberto.

</details>

#### Exercício 10: return ou print? (preveja a saída)

```python
def dobro_print(n):
    print(n * 2)

def dobro_return(n):
    return n * 2

dobro_print(4)
dobro_return(4)
resultado = dobro_return(4)
print(resultado)
```

<details>
<summary>Ver resposta</summary>

```text
8
8
```

- `dobro_print(4)` mostra o `8` por conta própria.
- `dobro_return(4)` devolve o `8`, mas ninguém usa, então nada aparece.
- `resultado = dobro_return(4)` guarda o `8`, e `print(resultado)` mostra.

O `print` **mostra**, o `return` **devolve**.

</details>

#### Exercício 11: Sua primeira função (escreva você)

Escreva uma função `boas_vindas(nome)` que **imprime** `Bem-vinda, <nome>!`. Chame três vezes, com três nomes diferentes.

<details>
<summary>Ver resposta</summary>

```python
def boas_vindas(nome):
    print(f"Bem-vinda, {nome}!")

boas_vindas("Ana")
boas_vindas("Rita")
boas_vindas("Lia")
```

```text
Bem-vinda, Ana!
Bem-vinda, Rita!
Bem-vinda, Lia!
```

</details>

#### Exercício 12: Uma função que devolve (escreva você)

Escreva uma função `preco_total(preco, quantidade)` que **devolve** o preço vezes a quantidade. Depois, use a função para imprimir:

```text
Total: 15
```

<details>
<summary>Dica</summary>

Dentro da função, use `return`, não `print`. Depois chame a função e coloque o resultado dentro de uma f-string.

</details>

<details>
<summary>Ver resposta</summary>

```python
def preco_total(preco, quantidade):
    return preco * quantidade

total = preco_total(5, 3)
print(f"Total: {total}")
```

```text
Total: 15
```

Você também poderia chamar direto dentro das chaves: `print(f"Total: {preco_total(5, 3)}")`.

</details>

#### Exercício 13: Do print para o return (conserte)

Esta função imprime o cumprimento, mas a gente quer **guardar** o texto numa variável e usar depois. Mude a função para devolver o texto, e imprima a variável no final.

<!-- no-verify -->
```python
def montar_cumprimento(nome):
    print(f"Oi, {nome}!")

mensagem = montar_cumprimento("Bia")
print(mensagem)
```

Do jeito que está, ela imprime `Oi, Bia!` e depois `None`. Por que `None`?

<details>
<summary>Ver resposta</summary>

Uma função sem `return` devolve `None` ("nada"). Então `mensagem` recebeu `None`.

```python
def montar_cumprimento(nome):
    return f"Oi, {nome}!"

mensagem = montar_cumprimento("Bia")
print(mensagem)
```

```text
Oi, Bia!
```

</details>

---

## Parte 3: Listas (uma primeira prova)

Uma **lista** guarda vários valores em ordem, entre `[` e `]`. Cada item tem uma posição, começando em `0`. Aula completa: módulo 02.

#### Exercício 14: A contagem começa em 0 (preveja a saída)

```python
frutas = ["maçã", "banana", "uva"]
print(frutas[0])
print(frutas[2])
```

<details>
<summary>Ver resposta</summary>

```text
maçã
uva
```

As posições (os índices) começam em `0`. O terceiro item está na posição `2`.

</details>

#### Exercício 15: Quantos? (preveja a saída)

```python
frutas = ["maçã", "banana", "uva"]
frutas.append("manga")
print(len(frutas))
print(frutas)
```

<details>
<summary>Ver resposta</summary>

```text
4
['maçã', 'banana', 'uva', 'manga']
```

`.append()` acrescenta um item no final.

</details>

#### Exercício 16: Fora do alcance (conserte)

Isto dá o erro `IndexError: list index out of range` ("índice da lista fora do alcance"). Por quê? Conserte para imprimir o último item.

<!-- error -->
```python
dias = ["seg", "ter", "qua"]
print(dias[3])
```

```text
IndexError: list index out of range
```

<details>
<summary>Ver resposta</summary>

A lista tem 3 itens, nas posições `0`, `1` e `2`. Não existe posição `3`.

```python
dias = ["seg", "ter", "qua"]
print(dias[2])
```

```text
qua
```

</details>

#### Exercício 17: Monte uma lista (escreva você)

Crie uma lista vazia chamada `compras`, acrescente `"arroz"`, `"feijão"` e `"café"` com `.append()`, e imprima a lista e o tamanho dela.

<details>
<summary>Ver resposta</summary>

```python
compras = []
compras.append("arroz")
compras.append("feijão")
compras.append("café")
print(compras)
print(len(compras))
```

```text
['arroz', 'feijão', 'café']
3
```

</details>

---

## Parte 4: Laços for (uma primeira prova)

Um laço `for` repete as linhas recuadas uma vez para cada item de uma lista (ou cada letra de uma palavra). Aula completa: módulo 02.

#### Exercício 18: Um item por volta (preveja a saída)

```python
bichos = ["gato", "cachorro", "peixe"]
for bicho in bichos:
    print(f"Eu tenho um {bicho}")
```

<details>
<summary>Ver resposta</summary>

```text
Eu tenho um gato
Eu tenho um cachorro
Eu tenho um peixe
```

A cada volta do laço, `bicho` guarda o próximo item da lista.

</details>

#### Exercício 19: O que está dentro do laço? (preveja a saída)

```python
for bicho in ["gato", "cachorro"]:
    print(bicho)
print("pronto")
```

<details>
<summary>Ver resposta</summary>

```text
gato
cachorro
pronto
```

`print("pronto")` não está recuado, então fica fora do laço e roda uma vez só, no final.

</details>

#### Exercício 20: enumerate a partir de 0 e de 1 (preveja a saída)

```python
musicas = ["abertura", "refrão"]
for i, musica in enumerate(musicas):
    print(i, musica)
for i, musica in enumerate(musicas, start=1):
    print(i, musica)
```

<details>
<summary>Ver resposta</summary>

```text
0 abertura
1 refrão
1 abertura
2 refrão
```

</details>

#### Exercício 21: Percorrendo uma palavra (escreva você)

Imprima cada letra da palavra `"python"` numa linha própria.

<details>
<summary>Ver resposta</summary>

```python
for letra in "python":
    print(letra)
```

```text
p
y
t
h
o
n
```

</details>

#### Exercício 22: Somando com um laço (escreva você)

Dada a lista `precos = [10, 25, 5, 40]`, use um laço `for` para somar todos os preços numa variável `total`, e imprima `Total: 80`.

<details>
<summary>Dica</summary>

Comece com `total = 0` **antes** do laço. Dentro do laço, faça `total = total + preco`.

</details>

<details>
<summary>Ver resposta</summary>

```python
precos = [10, 25, 5, 40]
total = 0
for preco in precos:
    total = total + preco
print(f"Total: {total}")
```

```text
Total: 80
```

O `print` está fora do laço, então mostra só o total final.

</details>

---

## Parte 5: Juntando tudo

#### Exercício 23: Impressora de listas (escreva você)

Escreva uma função `imprimir_lista(itens)` que recebe uma lista e imprime cada item numerado a partir de 1. Chame com `["leite", "ovos", "pão"]`.

```text
1. leite
2. ovos
3. pão
```

<details>
<summary>Ver resposta</summary>

```python
def imprimir_lista(itens):
    for numero, item in enumerate(itens, start=1):
        print(f"{numero}. {item}")

imprimir_lista(["leite", "ovos", "pão"])
```

```text
1. leite
2. ovos
3. pão
```

</details>

#### Exercício 24: Cumprimento para todo mundo (escreva você)

Escreva uma função `montar_cumprimento(nome)` que **devolve** `"Olá, <nome>!"`. Depois percorra a lista `["Ana", "Rui", "Lia"]` e imprima o cumprimento de cada pessoa.

<details>
<summary>Ver resposta</summary>

```python
def montar_cumprimento(nome):
    return f"Olá, {nome}!"

for pessoa in ["Ana", "Rui", "Lia"]:
    print(montar_cumprimento(pessoa))
```

```text
Olá, Ana!
Olá, Rui!
Olá, Lia!
```

</details>

#### Exercício 25: Contando letras (escreva você)

Dada a lista `palavras = ["sol", "oceano", "céu"]`, imprima cada palavra com o tamanho dela, como `sol: 3`. Depois imprima o total de letras.

<details>
<summary>Ver resposta</summary>

```python
palavras = ["sol", "oceano", "céu"]
total = 0
for palavra in palavras:
    print(f"{palavra}: {len(palavra)}")
    total = total + len(palavra)
print(f"Total de letras: {total}")
```

```text
sol: 3
oceano: 6
céu: 3
Total de letras: 12
```

</details>

#### Exercício 26: Diário do forno (escreva você)

Uma ceramista anota cada queima. Escreva uma função `nota_de_queima(peca, temperatura)` que **devolve** o texto `<peca> queimada a <temperatura> °C`. Depois, para a lista `["tigela", "caneca", "travessa"]`, imprima uma nota para cada peça, todas queimadas a `1050`.

```text
tigela queimada a 1050 °C
caneca queimada a 1050 °C
travessa queimada a 1050 °C
```

<details>
<summary>Dica</summary>

A função só monta o texto com uma f-string e devolve. O laço `for`, fora da função, chama a função uma vez por peça e imprime o que voltou.

</details>

<details>
<summary>Ver resposta</summary>

```python
def nota_de_queima(peca, temperatura):
    return f"{peca} queimada a {temperatura} °C"

for peca in ["tigela", "caneca", "travessa"]:
    print(nota_de_queima(peca, 1050))
```

```text
tigela queimada a 1050 °C
caneca queimada a 1050 °C
travessa queimada a 1050 °C
```

</details>

#### Exercício 27: Temperatura média (escreva você)

Escreva uma função `media(numeros)` que soma todos os números de uma lista com um laço `for` e **devolve** o total dividido pela quantidade de números. Use a função para imprimir a média das temperaturas do forno `[1000, 1050, 1100]`:

```text
Média: 1050.0
```

<details>
<summary>Dica</summary>

Dentro da função: comece um `total` em `0`, some cada número no laço e, depois do laço, faça `return total / len(numeros)`. Lembre que `/` sempre dá um `float`, então o resultado aparece como `1050.0`.

</details>

<details>
<summary>Ver resposta</summary>

```python
def media(numeros):
    total = 0
    for numero in numeros:
        total = total + numero
    return total / len(numeros)

temperaturas = [1000, 1050, 1100]
print(f"Média: {media(temperaturas)}")
```

```text
Média: 1050.0
```

Repare como as duas últimas linhas contam a história inteira: quais números, e o que a gente quer deles. Os detalhes ficam dentro da função.

</details>

---

## Resumo

- f-strings encaixam valores no texto: `f"Total: {preco * 2}"`. Sem `f`, nada é preenchido.
- Definir uma função escreve a receita; chamar (`nome()`) executa.
- Parâmetros são os nomes na definição; argumentos são os valores na chamada.
- `print` mostra um valor; `return` devolve o valor para você guardar e reaproveitar.
- As posições de uma lista começam em 0, o `for` visita um item por volta, e `enumerate(..., start=1)` numera para pessoas lerem.

## Se você travar

- **`IndentationError` ou `expected an indented block`** ("esperava um bloco recuado"): as linhas de dentro de um `def` ou de um `for` precisam começar com 4 espaços, todas com a mesma quantidade.
- **Uma função não imprime nada**: ela foi definida, mas nunca chamada. Chamar precisa do nome **e** dos parênteses: `dizer_oi()`.
- **Aparece `None` onde você esperava um valor**: a função usou `print` em vez de `return`.
- Ainda sem sair do lugar? Volte em [Textos](02-textos.md) ou em [Funções prontas do Python](03-funcoes-prontas.md), e siga o roteiro de [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Você pode seguir para o módulo 02 se consegue, sem olhar:

- [ ] Prever de novo, de memória, a saída dos Exercícios 6, 7 e 10.
- [ ] Explicar numa frase a diferença entre `print` e `return`.
- [ ] Escrever um laço `for` que imprime uma lista numerada a partir de 1.

<!-- nav:start -->

---

[← Anterior: Funções prontas do Python](03-funcoes-prontas.md) · [Índice](../README.md) · [Próxima: 02 · Decisões e repetições →](../02-decisoes-e-repeticoes/README.md)

<!-- nav:end -->
