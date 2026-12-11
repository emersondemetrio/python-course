# Lendo erros: o Python está tentando ajudar

> **Em uma frase:** uma mensagem de erro diz o que deu errado e em qual linha, e você lê de baixo para cima.

**Tempo:** cerca de 60 a 90 minutos · **Você precisa de:** [02 · Escopo](02-escopo.md) · **Ao final você vai saber:** ler um traceback de baixo para cima, reconhecer os erros mais comuns e investigar resultados errados com prints e com o depurador

## Por que importa

Erros não são sinal de que você é ruim em programação. Programadores profissionais veem erros muitas vezes por dia. O que muda com a experiência não é a quantidade de erros, e sim a velocidade com que você entende cada um.

A boa notícia: as mensagens de erro do Python estão entre as mais claras de todas as linguagens. Na maioria das vezes, a resposta está escrita ali na tela. Você só precisa saber onde olhar.

Um detalhe: as mensagens vêm em inglês. Nesta aula você vai aprender a reconhecer as mais comuns, e com o tempo elas ficam familiares, mesmo que você não fale inglês.

## Analogia

Uma mensagem de erro é como o **bilhete que o mecânico deixa no seu carro**. Ele não diz "seu carro é ruim". Ele diz: "Problema: pneu furado. Onde: roda dianteira esquerda." O **quê** e o **onde** são tudo o que você precisa para começar a consertar.

No Python, o **quê** é a última linha da mensagem, e o **onde** é o número da linha logo acima.

## A ideia, passo a passo

### A anatomia de um traceback

Quando um programa quebra, o Python imprime um **traceback** ("rastro"): o caminho que o programa fez até bater no problema. Aqui está um programa salvo como `loja.py`:

<!-- error -->
```python
def preco_total(precos):
    total = 0
    for preco in precos:
        total = total + preco
    return total

carrinho = [10, 20, "5"]
print(preco_total(carrinho))
```

```text
Traceback (most recent call last):
  File "C:\Users\voce\Projetos\loja.py", line 8, in <module>
    print(preco_total(carrinho))
          ~~~~~~~~~~~^^^^^^^^^^
  File "C:\Users\voce\Projetos\loja.py", line 4, in preco_total
    total = total + preco
            ~~~~~~^~~~~~~
TypeError: unsupported operand type(s) for +: 'int' and 'str'
```

Parece assustador. Leia **de baixo para cima**:

1. **Última linha: o que aconteceu.** `TypeError: unsupported operand type(s) for +: 'int' and 'str'`. Em palavras simples: "você tentou usar `+` entre um número (`int`) e um texto (`str`), e eu não sei fazer isso."
2. **Logo acima: onde aconteceu.** `line 4, in preco_total` ("linha 4, dentro de preco_total"), a linha `total = total + preco`. As marquinhas `~~~^~~~` apontam a parte exata da linha.
3. **Mais acima: como chegamos ali.** A linha 8 chamou `preco_total(carrinho)`. Isso é útil quando o problema está no que você **passou** para a função.

Agora dá para raciocinar: na linha 4, `preco` era um texto. De onde veio um texto? Da lista da linha 7: `"5"` está entre aspas. Correção: `carrinho = [10, 20, 5]`.

"most recent call last" quer dizer "a chamada mais recente fica por último". O passo mais recente está embaixo. É por isso que você começa a ler por ali.

### O tipo do erro é uma grande pista

A palavra antes do `:` na última linha é o **tipo** do erro. Cada tipo aponta para um tipo diferente de problema.

#### SyntaxError: o Python nem consegue ler o código

O código quebra as regras de escrita do Python, então **nada executa**, nem as linhas antes do erro.

<!-- error -->
```python
print("Olá"
```

```text
    print("Olá"
         ^
SyntaxError: '(' was never closed
```

"O `(` nunca foi fechado". Procure parênteses, aspas, dois-pontos e vírgulas faltando ou sobrando. O `^` mostra onde o Python se confundiu, o que às vezes fica um pouco depois do erro de verdade. Se a linha parecer certa, confira a linha **de cima**.

#### IndentationError: os espaços estão errados

<!-- error -->
```python
nome = "Ana"
    print(nome)
```

```text
    print(nome)
IndentationError: unexpected indent
```

"Indentação inesperada". Uma linha está indentada onde não deveria (ou sem indentação onde deveria, depois de um `:`). Confira se cada bloco usa a mesma quantidade de espaços.

#### NameError: o Python não conhece este nome

<!-- error -->
```python
mensagem = "Oi"
print(mensagen)
```

```text
    print(mensagen)
          ^^^^^^^^
NameError: name 'mensagen' is not defined. Did you mean: 'mensagem'?
```

"O nome 'mensagen' não está definido. Você quis dizer 'mensagem'?". Geralmente é um erro de digitação, uma variável usada antes de ser criada, uma variável local usada fora da função dela ou um texto sem aspas. O Python até sugere o nome que você provavelmente quis escrever.

#### TypeError: o valor tem o tipo errado para esta operação

<!-- error -->
```python
idade = 39
print("Idade: " + idade)
```

```text
    print("Idade: " + idade)
          ~~~~~~~~~~^~~~~~~
TypeError: can only concatenate str (not "int") to str
```

"Só dá para juntar texto (`str`) com texto, e não com número (`int`)". Você misturou tipos que não funcionam juntos. Aqui, a correção é `"Idade: " + str(idade)` ou, melhor, `f"Idade: {idade}"`. Um `TypeError` também aparece quando você chama uma função com a quantidade errada de argumentos.

#### IndexError: essa posição não existe

<!-- error -->
```python
dias = ["seg", "ter", "qua"]
print(dias[3])
```

```text
    print(dias[3])
          ~~~~^^^
IndexError: list index out of range
```

"Índice da lista fora do intervalo". Lembre: 3 itens quer dizer índices 0, 1 e 2.

#### ValueError: tipo certo, valor errado

<!-- error -->
```python
quantidade = int("três")
```

```text
    quantidade = int("três")
                 ~~~^^^^^^^^
ValueError: invalid literal for int() with base 10: 'três'
```

`int()` aceita um texto, então o **tipo** está certo. Mas o texto `"três"` não pode virar número, então o **valor** está errado. Isso acontece muito com `input()`, quando a pessoa digita letras onde você esperava um número.

### Tabela-resumo

| Erro | Em palavras simples | Primeira coisa a conferir |
|---|---|---|
| `SyntaxError` | "Não consigo ler isto" | Parênteses, aspas, dois-pontos, vírgulas |
| `IndentationError` | "Os espaços estão errados" | Indentação depois do `:` e dentro dos blocos |
| `NameError` | "Não conheço este nome" | Erros de digitação, ordem das linhas, aspas faltando |
| `TypeError` | "Esses tipos não combinam" | Mistura de texto e número, quantidade de argumentos, `None` |
| `IndexError` | "Essa posição não existe" | Tamanho da lista, começar do 0 |
| `ValueError` | "Tipo certo, valor errado" | O que foi digitado ou passado para o `int()` |

### Depurar com print: tornar o invisível visível

Alguns bugs não quebram nada. O programa roda, mas o resultado está errado. Aí a pergunta é: "o que tem de verdade dentro das minhas variáveis?" A ferramenta mais simples é **imprimir** essas variáveis.

```python
def media(numeros):
    total = 0
    for n in numeros:
        total += n
    return total / len(numeros) + 1

print(media([4, 6, 8]))
```

Saída:

```text
7.0
```

A média de 4, 6 e 8 deveria ser 6. Acrescente prints temporários para ver o que acontece:

```python
def media(numeros):
    total = 0
    for n in numeros:
        total += n
        print(f"DEBUG n={n} total={total}")
    print(f"DEBUG len={len(numeros)}")
    return total / len(numeros) + 1

print(media([4, 6, 8]))
```

Saída:

```text
DEBUG n=4 total=4
DEBUG n=6 total=10
DEBUG n=8 total=18
DEBUG len=3
7.0
```

O total (18) e o tamanho (3) estão certos, então o problema deve estar na linha do `return`: tem um `+ 1` sobrando. Tire esse `+ 1` e, quando terminar, apague os prints de depuração.

Dicas:

- Comece os prints de depuração com algo fácil de achar, como `DEBUG`.
- Imprima o **nome** e o **valor**: `f"total={total}"`, e não só `total`.
- Imprima logo antes da linha onde as coisas dão errado.

### O depurador: pausar o programa e olhar em volta

O seu editor (Cursor ou VS Code) tem um **depurador** (*debugger*, em inglês): uma ferramenta que executa o programa passo a passo e mostra cada variável mudando. É como assistir a um filme em câmera lenta em vez de ver só a última cena.

Como usar:

1. Confira se a **extensão Python** está instalada no editor (painel Extensions, busque "Python").
2. Abra o seu arquivo `.py`.
3. Clique no espaço estreito **à esquerda do número de uma linha**. Aparece uma bolinha vermelha. Isso é um **breakpoint** ("ponto de parada"): "pause aqui".
4. Aperte **F5** (ou abra o painel Run and Debug e clique no botão verde de play). Se o editor perguntar, escolha **Python File**.
5. O programa executa e pausa **antes** de executar a linha da bolinha vermelha. Essa linha fica destacada.
6. À esquerda, o painel **Variables** mostra cada variável e o valor atual dela.
7. Use a barrinha de ferramentas no topo:

| Botão | Tecla | O que faz |
|---|---|---|
| Continue | F5 | Executa até o próximo breakpoint (ou até o fim) |
| Step Over | F10 | Executa a linha atual e para na próxima |
| Step Into | F11 | Se a linha chama uma das suas funções, entra nela |
| Stop | Shift+F5 | Para o programa |

Teste com o exemplo da `media` acima: coloque um breakpoint na linha `total += n`, aperte F5 e depois aperte F10 várias vezes, observando `n` e `total` mudarem no painel Variables.

Quando usar cada ferramenta:

- **A mensagem de erro** primeiro: muitas vezes ela já diz tudo.
- **Depurar com print** para uma olhada rápida em um ou dois valores.
- **O depurador** quando você precisa seguir o programa passo a passo, principalmente dentro de laços e funções.

## Erros comuns

### Ler só a primeira linha do traceback

O topo do traceback é o passo mais antigo, muitas vezes longe do problema. Sempre comece pela **última** linha e vá subindo.

### Corrigir a linha que a seta aponta, quando o problema está antes

No exemplo do `loja.py`, a quebra foi na linha 4, mas o erro de verdade era o `"5"` da linha 7. O traceback diz onde o programa **percebeu** o problema. Às vezes você precisa perguntar "de onde veio este valor?" e olhar mais para cima.

### Mudar muitas coisas de uma vez

Quando algo está quebrado, mude **uma** coisa, salve (Ctrl+S) e rode de novo. Se você mudar cinco coisas de uma vez e funcionar, não vai saber qual mudança resolveu. Se continuar falhando, não vai saber qual mudança piorou.

### Esquecer de salvar antes de rodar

Se você corrigiu o código mas o erro continua o mesmo, olhe a aba no editor: uma bolinha branca quer dizer que o arquivo não está salvo. O Python executa o arquivo que está no disco, e não o que você vê na tela.

## Exercícios

### Leia o erro

Nestes exercícios, não rode nada. Leia o código e o erro e responda: **qual** é o problema, **em qual linha** e **como** você corrigiria?

#### Exercício 1: O recibo

<!-- no-verify -->
```python
item = "Café"
preco = 4
print(item + " custa " + preco + " reais")
```

```text
  File "recibo.py", line 3, in <module>
    print(item + " custa " + preco + " reais")
          ~~~~~~~~~~~~~~~~~^~~~~~~
TypeError: can only concatenate str (not "int") to str
```

<details>
<summary>Ver resposta</summary>

**O quê:** um número (`preco`) está sendo juntado com `+` a textos. **Linha:** 3. **Correção:** use uma f-string, ou converta o número.

```python
item = "Café"
preco = 4
print(f"{item} custa {preco} reais")
```

Saída:

```text
Café custa 4 reais
```

</details>

#### Exercício 2: A amiga que sumiu

<!-- no-verify -->
```python
amigas = ["Ana", "Lia"]
for amiga in amigas:
    print(f"Oi, {amgia}!")
```

```text
  File "oi.py", line 3, in <module>
    print(f"Oi, {amgia}!")
                 ^^^^^
NameError: name 'amgia' is not defined. Did you mean: 'amiga'?
```

<details>
<summary>Ver resposta</summary>

**O quê:** um erro de digitação, `amgia` no lugar de `amiga`. **Linha:** 3. O Python até sugere a correção.

```python
amigas = ["Ana", "Lia"]
for amiga in amigas:
    print(f"Oi, {amiga}!")
```

Saída:

```text
Oi, Ana!
Oi, Lia!
```

</details>

#### Exercício 3: Dois passos de distância

<!-- no-verify -->
```python
def pegar_desconto(cupom):
    if cupom == "DESCONTO10":
        return 10

def preco_final(preco, cupom):
    return preco - pegar_desconto(cupom)

print(preco_final(100, "DESCONTO20"))
```

```text
  File "loja.py", line 8, in <module>
    print(preco_final(100, "DESCONTO20"))
          ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^
  File "loja.py", line 6, in preco_final
    return preco - pegar_desconto(cupom)
           ~~~~~~^~~~~~~~~~~~~~~~~~~~~~~
TypeError: unsupported operand type(s) for -: 'int' and 'NoneType'
```

<details>
<summary>Dica</summary>

`NoneType` é o tipo do `None`. Qual função devolveu `None`, e por quê?

</details>

<details>
<summary>Ver resposta</summary>

**O quê:** na linha 6, o código subtrai `None` de um número. `pegar_desconto("DESCONTO20")` devolveu `None`, porque o cupom não é `"DESCONTO10"` e a função não tem `return` para esse caso. **Correção:** devolver 0 quando o cupom não for válido.

```python
def pegar_desconto(cupom):
    if cupom == "DESCONTO10":
        return 10
    return 0

def preco_final(preco, cupom):
    return preco - pegar_desconto(cupom)

print(preco_final(100, "DESCONTO20"))
print(preco_final(100, "DESCONTO10"))
```

Saída:

```text
100
90
```

A quebra foi na linha 6, mas o erro de verdade estava em `pegar_desconto`. É por isso que às vezes você lê mais para cima.

</details>

### Encontre o bug

#### Exercício 4: Contagem errada

Isto deveria contar as palavras que começam com "b" e imprimir `3`, mas imprime `1`. Não aparece mensagem de erro. Use prints de depuração (ou o depurador) para achar o problema e depois corrija.

<!-- no-verify -->
```python
palavras = ["banana", "maçã", "batata", "bolo"]

for palavra in palavras:
    contagem = 0
    if palavra.startswith("b"):
        contagem += 1

print(contagem)
```

<details>
<summary>Dica</summary>

Acrescente `print(f"DEBUG palavra={palavra} contagem={contagem}")` como a última linha dentro do laço.

</details>

<details>
<summary>Ver resposta</summary>

```python
palavras = ["banana", "maçã", "batata", "bolo"]
contagem = 0

for palavra in palavras:
    if palavra.startswith("b"):
        contagem += 1

print(contagem)
```

Saída:

```text
3
```

O print de depuração mostraria `contagem` voltando a 0 a cada palavra. O contador precisa ser criado antes do laço.

</details>

#### Exercício 5: Três bugs

Este programa tem três bugs. Corrija um de cada vez: rode, leia o erro, corrija, salve, rode de novo.

<!-- no-verify -->
```python
def cumprimentar(nome)
    return f"Olá, {nome}!"

convidados = ["Ana", "Bia", "Caio"]
for i in range(4):
    print(cumprimentar(convidado[i]))
```

<details>
<summary>Ver resposta</summary>

1. `SyntaxError: expected ':'` na linha 1: a linha do `def` precisa de dois-pontos.
2. `NameError: name 'convidado' is not defined`: a lista se chama `convidados`.
3. `IndexError: list index out of range`: a lista tem 3 itens, mas `range(4)` vai até o índice 3. Melhor: percorra a lista diretamente.

```python
def cumprimentar(nome):
    return f"Olá, {nome}!"

convidados = ["Ana", "Bia", "Caio"]
for convidado in convidados:
    print(cumprimentar(convidado))
```

Saída:

```text
Olá, Ana!
Olá, Bia!
Olá, Caio!
```

</details>

### Escreva você

#### Exercício 6: Provoque cada erro de propósito

Crie um arquivo `erros.py` e escreva o menor código que conseguir para causar cada erro: `SyntaxError`, `NameError`, `TypeError`, `IndexError` e `ValueError`. Rode cada um (deixe os outros como comentário, com `#`) e leia a mensagem.

<details>
<summary>Ver resposta</summary>

Um conjunto possível (rode um de cada vez):

<!-- no-verify -->
```python
# print("oi"          -> SyntaxError: '(' was never closed
# print(nada)         -> NameError: name 'nada' is not defined
# "a" + 1             -> TypeError: can only concatenate str (not "int") to str
# [1, 2][5]           -> IndexError: list index out of range
# int("olá")          -> ValueError: invalid literal for int() with base 10: 'olá'
```

Provocar erros de propósito é um ótimo jeito de perder o medo deles. Depois que você viu um erro uma vez, reconhece na próxima.

</details>

## Revisão

#### Revisão 1: Preveja e explique

O que isto imprime? Depois explique por que a segunda linha é `None`.

```python
def etiqueta(preco):
    print(f"Preço: {preco}")

resultado = etiqueta(9)
print(resultado)
```

<details>
<summary>Ver resposta</summary>

```text
Preço: 9
None
```

`etiqueta` imprime mas não devolve, então entrega `None`.

</details>

#### Revisão 2: Uma divisão segura

Escreva uma função `dividir_com_seguranca(a, b)` que devolve `a / b`, mas devolve `None` quando `b` é 0 (em vez de quebrar com `ZeroDivisionError`). Teste com `(10, 2)` e `(10, 0)`.

<details>
<summary>Ver resposta</summary>

```python
def dividir_com_seguranca(a, b):
    if b == 0:
        return None
    return a / b

print(dividir_com_seguranca(10, 2))
print(dividir_com_seguranca(10, 0))
```

Saída:

```text
5.0
None
```

Por que `None` e não `0`? Porque 0 poderia ser uma resposta de verdade (`0 / 5` dá 0). `None` diz com clareza "não existe resposta". No [módulo 07](../07-organizando-o-codigo/02-excecoes.md) você vai aprender um jeito ainda melhor: lançar o seu próprio erro com `raise`.

</details>

## Resumo

- Leia um traceback **de baixo para cima**: última linha = o que aconteceu; linha de cima = onde.
- O tipo do erro é uma pista: `SyntaxError` (não consigo ler), `IndentationError` (espaços), `NameError` (nome desconhecido), `TypeError` (tipos não combinam), `IndexError` (posição não existe), `ValueError` (valor errado).
- A linha que quebrou nem sempre é a linha com o erro; pergunte de onde veio o valor ruim.
- Para resultados errados sem quebra, imprima as variáveis (`f"DEBUG total={total}"`) ou use o depurador: breakpoint, F5, F10, F11.
- Mude uma coisa de cada vez e salve antes de rodar.

## Se você travar

- **O erro aponta para uma linha que parece certa**: olhe a linha **de cima**. Um `)` ou um `"` faltando muitas vezes faz o Python reclamar uma linha depois.
- **O traceback é longo e assustador**: leia primeiro só a última linha (o que aconteceu), depois a linha logo acima (onde). Ignore o resto por enquanto.
- **O depurador não para no seu breakpoint**: confira se a bolinha vermelha está numa linha que realmente executa e se você começou com **F5** (Run and Debug), e não com o botão normal de rodar.
- Ainda não deu certo? Siga os passos de [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Você pode seguir para a próxima aula se consegue, sem olhar:

- [ ] Ler um traceback e dizer em qual linha está o problema e que tipo de problema é
- [ ] Dizer o que `NameError`, `TypeError` e `IndexError` costumam significar
- [ ] Colocar um breakpoint no editor e executar uma função passo a passo

<!-- nav:start -->

---

[← Anterior: Escopo: onde as variáveis moram](02-escopo.md) · [Índice](../README.md) · [Próxima: 04 · Arquivos →](../04-arquivos/README.md)

<!-- nav:end -->
