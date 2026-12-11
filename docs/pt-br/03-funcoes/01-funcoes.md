# Funções: dando nome a um trabalho

> **Em uma frase:** uma função é um bloco de código com nome, que só executa quando você chama, e que pode receber valores e devolver um resultado.

**Tempo:** cerca de 90 a 120 minutos · **Você precisa de:** [03 · Repetições](../02-decisoes-e-repeticoes/03-repeticoes.md) · **Ao final você vai saber:** definir e chamar funções, distinguir parâmetros de argumentos e escolher entre `return` e `print`

## Por que importa

Sem funções, os programas viram listas longas e repetitivas de instruções. Se você precisa calcular um desconto em cinco lugares, escreve as mesmas linhas cinco vezes, e quando a regra muda precisa lembrar de corrigir as cinco.

Com uma função, você escreve a lógica **uma vez**, dá um nome claro a ela (`aplicar_desconto`) e usa onde precisar. Funções também deixam o código mais fácil de ler: `total = aplicar_desconto(preco)` diz o que acontece sem mostrar como.

Você usa funções desde o primeiro dia: `print()`, `len()`, `input()`. Agora vai escrever as suas.

## Analogia

Uma função é como uma **ficha de receita** na cozinha.

- Escrever a ficha ("Panqueca: misture farinha, ovos e leite, depois frite") não faz nenhuma panqueca. Isso é **definir** a função.
- Fazer panquecas seguindo a ficha é **chamar** a função. Você pode fazer quantas vezes quiser.
- A ficha diz "você precisa de: farinha, ovos, leite". Esses espaços em branco são os **parâmetros**.
- A farinha e os ovos de verdade que você trouxe hoje são os **argumentos**.
- O prato de panquecas no fim é o **valor de retorno**.

## A ideia, passo a passo

### Definindo uma função

```python
def dizer_ola():
    print("Olá!")
    print("Que bom te ver.")
```

As partes:

| Parte | Significado |
|---|---|
| `def` | "estou definindo uma função" (de *define*, definir) |
| `dizer_ola` | o nome que você escolheu (mesmas regras dos nomes de variável: minúsculas, palavras ligadas com `_`, sem acento) |
| `()` | onde ficam os parâmetros; aqui está vazio, mas os parênteses são obrigatórios |
| `:` | começa o bloco |
| linhas indentadas | o **corpo** da função: o que ela faz |

Se você rodar o código acima, **não aparece nada**. Isso é esperado. Você escreveu a ficha da receita, mas ninguém cozinhou ainda.

### Chamando uma função

Para executar a função, escreva o nome dela seguido de parênteses:

```python
def dizer_ola():
    print("Olá!")
    print("Que bom te ver.")

dizer_ola()
dizer_ola()
```

Saída:

```text
Olá!
Que bom te ver.
Olá!
Que bom te ver.
```

Duas chamadas, então o corpo executou duas vezes. **Definir não é chamar.** O `def` só ensina ao Python o que `dizer_ola` significa. A linha `dizer_ola()` é que executa de fato.

O Python lê o arquivo de cima para baixo, então uma função precisa ser definida **antes** da linha que a chama.

### Parâmetros e argumentos

Uma função fica muito mais útil quando consegue trabalhar com valores diferentes.

```python
def cumprimentar(nome):
    print(f"Boa noite, {nome}!")

cumprimentar("Ana")
cumprimentar("Bruno")
```

Saída:

```text
Boa noite, Ana!
Boa noite, Bruno!
```

Duas palavras que costumam ser confundidas:

- **Parâmetro**: o nome que fica no `def`, dentro dos parênteses. Aqui, `nome`. É um espaço vazio esperando um valor. É como uma variável que só existe dentro da função.
- **Argumento**: o valor de verdade que você passa quando **chama** a função. Aqui, `"Ana"` e depois `"Bruno"`.

Quando você chama `cumprimentar("Ana")`, o Python faz algo como `nome = "Ana"` e depois executa o corpo.

O argumento também pode ser uma variável:

```python
def cumprimentar(nome):
    print(f"Boa noite, {nome}!")

convidada = "Carla"
cumprimentar(convidada)
```

Saída:

```text
Boa noite, Carla!
```

Aqui, `convidada` é uma variável fora da função. O valor dela, `"Carla"`, é o argumento. Dentro da função, esse valor se chama `nome`. Os dois nomes não precisam ser iguais.

### Mais de um parâmetro

Separe os parâmetros com vírgulas. Os argumentos são combinados **na ordem**:

```python
def descrever_bicho(animal, nome_do_bicho):
    print(f"Eu tenho um {animal} chamado {nome_do_bicho}.")

descrever_bicho("gato", "Mimi")
descrever_bicho("Mimi", "gato")
```

Saída:

```text
Eu tenho um gato chamado Mimi.
Eu tenho um Mimi chamado gato.
```

A segunda chamada mostra o que acontece se você trocar a ordem: o Python não sabe o que você quis dizer, ele só segue as posições.

### Argumentos nomeados

Você pode dizer exatamente qual parâmetro recebe qual valor escrevendo o nome dele. Aí a ordem não importa:

```python
def descrever_bicho(animal, nome_do_bicho):
    print(f"Eu tenho um {animal} chamado {nome_do_bicho}.")

descrever_bicho(nome_do_bicho="Rex", animal="cachorro")
```

Saída:

```text
Eu tenho um cachorro chamado Rex.
```

### Valores padrão

Um parâmetro pode ter um **valor padrão**, usado quando você não passa um argumento para ele:

```python
def fazer_cafe(tamanho="médio"):
    print(f"Fazendo um café {tamanho}.")

fazer_cafe()
fazer_cafe("grande")
```

Saída:

```text
Fazendo um café médio.
Fazendo um café grande.
```

Você já usou um valor padrão sem saber: o `print` tem um parâmetro `sep` cujo padrão é um espaço `" "`. Quando você escreveu `print("a", "b", sep="-")`, passou um argumento nomeado para mudar isso.

### return vs print (a parte mais importante)

Leia esta seção devagar.

- `print` **mostra** um valor na tela, para uma pessoa ler. O programa não consegue usar esse valor depois.
- `return` ("devolver") **entrega** um valor de volta para o código que chamou a função. O programa pode guardar, fazer contas ou passar para outra função.

Compare estas duas funções:

```python
def somar_e_mostrar(a, b):
    print(a + b)

def somar_e_devolver(a, b):
    return a + b

somar_e_mostrar(2, 3)
resultado = somar_e_devolver(2, 3)
print(resultado * 10)
```

Saída:

```text
5
50
```

`somar_e_mostrar` imprimiu 5, e acabou ali. `somar_e_devolver` não imprimiu nada, mas devolveu 5, então deu para guardar em `resultado` e multiplicar por 10.

Uma analogia: você pede a uma amiga para calcular a conta do restaurante.

- Com `print`, ela fala o número em voz alta. Você ouviu, mas não anotou. Se precisar dele para a próxima conta, já era.
- Com `return`, ela te entrega um papel com o número. Você pode guardar e usar.

Quando o trabalho da função é **calcular** alguma coisa, use `return`. Deixe o `print` para o lugar que decide mostrar o resultado. A maioria das funções que você vai escrever deve devolver, e não imprimir.

### O que acontece sem return: None

Se uma função não tem `return`, ela devolve um valor especial chamado `None`, que quer dizer "nada".

```python
def somar_e_mostrar(a, b):
    print(a + b)

resultado = somar_e_mostrar(2, 3)
print(resultado)
```

Saída:

```text
5
None
```

O `5` vem do `print` **de dentro** da função. Depois, `resultado` é `None`, porque a função não devolveu nada. Essa é a surpresa mais comum de quem está começando.

### return encerra a função

Quando o Python chega num `return`, ele sai da função na hora. As linhas depois dele nunca executam:

```python
def verificar_idade(idade):
    if idade >= 18:
        return "adulto"
    return "menor"
    print("Esta linha nunca executa.")

print(verificar_idade(30))
print(verificar_idade(12))
```

Saída:

```text
adulto
menor
```

Isso também mostra que uma função pode ter mais de um `return`, cada um num caminho diferente.

### Funções que chamam funções

Uma função pode usar outras funções, inclusive as que você escreveu:

```python
def preco_com_taxa(preco):
    return preco * 1.1

def formatar_preco(preco):
    return f"R$ {preco:.2f}"

def mostrar_preco(item, preco):
    final = preco_com_taxa(preco)
    print(f"{item}: {formatar_preco(final)}")

mostrar_preco("Livro", 20)
mostrar_preco("Caneta", 3)
```

Saída:

```text
Livro: R$ 22.00
Caneta: R$ 3.30
```

`{preco:.2f}` dentro de uma f-string quer dizer "mostre este número com 2 casas decimais". Repare que o Python usa ponto, e não vírgula, para os decimais.

Cada função faz um trabalho pequeno. `mostrar_preco` junta todas. É assim que programas maiores são construídos.

### Docstrings: explicando o que a função faz

Um texto logo abaixo do `def`, entre aspas triplas, é uma **docstring** (texto de documentação). Ele explica o que a função faz para quem for ler o código depois (inclusive você, daqui a três meses).

```python
def media(numeros):
    """Devolve a média de uma lista de números."""
    return sum(numeros) / len(numeros)

print(media([8, 6, 10]))
```

Saída:

```text
8.0
```

No Cursor ou no VS Code, se você passar o mouse sobre `media(...)`, a docstring aparece numa caixinha.

## Erros comuns

### Chamar uma função antes de definir

<!-- error -->
```python
cumprimentar("Ana")

def cumprimentar(nome):
    print(f"Olá, {nome}")
```

```text
    cumprimentar("Ana")
    ^^^^^^^^^^^^
NameError: name 'cumprimentar' is not defined
```

"O nome 'cumprimentar' não está definido". O Python lê de cima para baixo. Na linha 1, ele ainda não viu o `def`. Mova a chamada para baixo da definição.

### Esquecer um argumento

<!-- error -->
```python
def cumprimentar(nome):
    print(f"Olá, {nome}")

cumprimentar()
```

```text
    cumprimentar()
    ~~~~~~~~~~~~^^
TypeError: cumprimentar() missing 1 required positional argument: 'nome'
```

"Falta 1 argumento posicional obrigatório: 'nome'". A função tem um parâmetro `nome` sem valor padrão, então você precisa passar algo. Correção: `cumprimentar("Ana")`.

### Usar print onde precisava de return

<!-- error -->
```python
def dobro(n):
    print(n * 2)

resultado = dobro(5) + 1
```

```text
    resultado = dobro(5) + 1
                ~~~~~~~~~^~~
TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'
```

O erro diz que você tentou somar `None` com um número. Por que `None`? Porque `dobro` imprime mas não devolve. Correção: troque `print(n * 2)` por `return n * 2`.

```python
def dobro(n):
    return n * 2

resultado = dobro(5) + 1
print(resultado)
```

Saída:

```text
11
```

### Esquecer os parênteses

<!-- no-verify -->
```python
def dizer_ola():
    print("Olá!")

dizer_ola
print(dizer_ola)
```

```console
PS C:\Users\voce\Projetos> python ola.py
<function dizer_ola at 0x000001A2B3C4D5E0>
```

Sem parênteses, você está só **mencionando** a função, e não chamando. A linha `dizer_ola` sozinha não faz nada, e imprimir mostra uma descrição da função (o número estranho é onde ela mora na memória, e muda a cada vez). Escreva `dizer_ola()`.

A mesma coisa acontece com métodos. Se você escreve `meu_arquivo.read` em vez de `meu_arquivo.read()`, recebe uma descrição do método, e não o conteúdo.

## Exercícios

### Preveja a saída

#### Exercício 1: Definida mas não chamada

```python
def manha():
    print("Bom dia")

def noite():
    print("Boa noite")

noite()
noite()
```

<details>
<summary>Ver resposta</summary>

```text
Boa noite
Boa noite
```

`manha` foi definida mas nunca chamada, então o corpo dela nunca executou. `noite` foi chamada duas vezes.

</details>

#### Exercício 2: print ou return?

```python
def a(x):
    print(x + 1)

def b(x):
    return x + 1

primeiro = a(10)
segundo = b(10)
print(primeiro)
print(segundo)
```

<details>
<summary>Ver resposta</summary>

```text
11
None
11
```

O primeiro `11` é impresso **dentro** de `a`, quando ela é chamada. `a` não devolve nada, então `primeiro` é `None`. `b` não imprime nada, mas devolve 11, que vai para `segundo`.

</details>

#### Exercício 3: Valores padrão

```python
def pedido(bebida, tamanho="pequeno", acucar=0):
    return f"{bebida} {tamanho} com {acucar} de açúcar"

print(pedido("chá"))
print(pedido("café", "grande"))
print(pedido("café", acucar=2))
```

<details>
<summary>Ver resposta</summary>

```text
chá pequeno com 0 de açúcar
café grande com 0 de açúcar
café pequeno com 2 de açúcar
```

Argumentos que faltam usam o valor padrão. Na última chamada, `acucar=2` é um argumento nomeado, então `tamanho` fica com o padrão.

</details>

### Conserte o bug

#### Exercício 4: O total que some

Este programa deveria imprimir `Total com gorjeta: 55.0`, mas imprime outra coisa. Corrija a função (não mude as duas últimas linhas).

<!-- no-verify -->
```python
def somar_gorjeta(conta):
    print(conta * 1.1)

total = somar_gorjeta(50)
print(f"Total com gorjeta: {total}")
```

<details>
<summary>Ver resposta</summary>

```python
def somar_gorjeta(conta):
    return conta * 1.1

total = somar_gorjeta(50)
print(f"Total com gorjeta: {total}")
```

Saída:

```text
Total com gorjeta: 55.00000000000001
```

A correção é `return` no lugar de `print`. Estranhou o número comprido? Os computadores guardam números decimais de um jeito que às vezes cria erros minúsculos. Use `round(conta * 1.1, 2)` para ter `55.0`. Essa é uma esquisitice famosa de quase todas as linguagens de programação, e não um erro no seu código.

</details>

#### Exercício 5: A ordem importa

Isto quebra. Descubra por quê sem rodar, depois corrija.

<!-- no-verify -->
```python
print(quadrado(4))

def quadrado(n):
    return n * n
```

<details>
<summary>Ver resposta</summary>

```python
def quadrado(n):
    return n * n

print(quadrado(4))
```

Saída:

```text
16
```

A função foi chamada antes de ser definida, o que dá `NameError: name 'quadrado' is not defined`.

</details>

### Escreva você

#### Exercício 6: Área de um retângulo

Escreva uma função `area(largura, altura)` que **devolve** a área. Use para imprimir a área de um retângulo de 3 por 4 e de um de 10 por 2, e depois a soma das duas áreas.

<details>
<summary>Ver resposta</summary>

```python
def area(largura, altura):
    return largura * altura

primeira = area(3, 4)
segunda = area(10, 2)
print(primeira)
print(segunda)
print(primeira + segunda)
```

Saída:

```text
12
20
32
```

Como `area` devolve, dá para somar os dois resultados. Com `print` dentro da função, a última linha seria impossível.

</details>

#### Exercício 7: Saudação com valor padrão

Escreva uma função `boas_vindas(nome, idioma="pt")` que devolve `"Bem-vindo, <nome>!"` quando o idioma é `"pt"` e `"Welcome, <nome>!"` quando é `"en"`. Imprima o resultado para `"Ana"` nos dois idiomas.

<details>
<summary>Ver resposta</summary>

```python
def boas_vindas(nome, idioma="pt"):
    if idioma == "en":
        return f"Welcome, {nome}!"
    return f"Bem-vindo, {nome}!"

print(boas_vindas("Ana"))
print(boas_vindas("Ana", "en"))
```

Saída:

```text
Bem-vindo, Ana!
Welcome, Ana!
```

</details>

#### Exercício 8: Contar palavras longas

Escreva uma função `contar_longas(palavras, tamanho_minimo)` que recebe uma lista de palavras e um número, e **devolve** quantas palavras têm pelo menos `tamanho_minimo` letras.

<details>
<summary>Dica</summary>

Dentro da função: um contador, um laço `for`, um `if` e um `return` depois do laço (e não dentro dele).

</details>

<details>
<summary>Ver resposta</summary>

```python
def contar_longas(palavras, tamanho_minimo):
    contagem = 0
    for palavra in palavras:
        if len(palavra) >= tamanho_minimo:
            contagem += 1
    return contagem

print(contar_longas(["sol", "arco-íris", "nuvem", "céu"], 5))
```

Saída:

```text
2
```

Se o `return` estivesse indentado dentro do `for`, a função pararia depois de conferir só a primeira palavra.

</details>

#### Exercício 9: De print para return

Esta função imprime uma linha de recibo. Reescreva para ela **devolver** o texto, e depois imprima três linhas usando a função.

<!-- no-verify -->
```python
def linha_do_recibo(item, preco):
    print(f"{item}: R$ {preco}")
```

<details>
<summary>Ver resposta</summary>

```python
def linha_do_recibo(item, preco):
    return f"{item}: R$ {preco}"

print(linha_do_recibo("Pão", 4))
print(linha_do_recibo("Leite", 3))
print(linha_do_recibo("Café", 12))
```

Saída:

```text
Pão: R$ 4
Leite: R$ 3
Café: R$ 12
```

Agora a função só **monta** o texto, e quem chama decide o que fazer com ele: imprimir, salvar num arquivo ou colocar numa lista.

</details>

## Revisão

#### Revisão 1: Função com laço e lista

Escreva uma função `numerada(itens)` que recebe uma lista e **devolve uma lista nova** com cada item numerado a partir do 1, como `"1. leite"`.

<details>
<summary>Ver resposta</summary>

```python
def numerada(itens):
    resultado = []
    for numero, item in enumerate(itens, start=1):
        resultado.append(f"{numero}. {item}")
    return resultado

print(numerada(["leite", "ovos", "pão"]))
```

Saída:

```text
['1. leite', '2. ovos', '3. pão']
```

</details>

#### Revisão 2: Decisão dentro de uma função

Escreva uma função `estado_da_agua(temperatura)` que devolve `"gelo"`, `"água"` ou `"vapor"` (0 ou menos, entre 1 e 99, 100 ou mais). Teste com -5, 25 e 100.

<details>
<summary>Ver resposta</summary>

```python
def estado_da_agua(temperatura):
    if temperatura <= 0:
        return "gelo"
    elif temperatura < 100:
        return "água"
    else:
        return "vapor"

for t in [-5, 25, 100]:
    print(t, estado_da_agua(t))
```

Saída:

```text
-5 gelo
25 água
100 vapor
```

</details>

## Resumo

- `def nome(parametros):` **define** uma função; nada executa ainda. `nome(argumentos)` **chama** a função.
- Um **parâmetro** é o nome que fica no `def`; um **argumento** é o valor que você passa na chamada.
- Os argumentos combinam com os parâmetros pela posição ou pelo nome (`tamanho="grande"`). Parâmetros podem ter valores padrão.
- `print` mostra um valor na tela; `return` devolve o valor para o programa poder usar. Funções que calculam devem usar `return`.
- Uma função sem `return` devolve `None`. `return` encerra a função na hora.

## Se você travar

- **Nada acontece quando você roda o arquivo**: você definiu a função mas nunca chamou. Acrescente uma linha como `cumprimentar("Ana")` no fim, sem `def` e sem indentação.
- **`NameError: name 'cumprimentar' is not defined`**: ou o nome está escrito diferente, ou você chama a função **acima** do `def` dela. O Python lê de cima para baixo.
- **`TypeError: cumprimentar() missing 1 required positional argument`**: o `def` pede um valor que a chamada não passou. Conte os parâmetros e os argumentos.
- **Aparece `None` impresso**: a função usa `print` em vez de `return`, então não devolve nada. Releia a seção sobre `return` vs `print`.
- Ainda não deu certo? Siga os passos de [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Você pode seguir para a próxima aula se consegue, sem olhar:

- [ ] Apontar o parâmetro e o argumento em `cumprimentar("Ana")` e no `def` dela
- [ ] Explicar, com as suas palavras, a diferença entre `return` e `print`
- [ ] Escrever uma função que recebe dois valores e devolve um resultado, sem olhar um exemplo

<!-- nav:start -->

---

[← Anterior: 03 · Funções](README.md) · [Índice](../README.md) · [Próxima: Escopo: onde as variáveis moram →](02-escopo.md)

<!-- nav:end -->
