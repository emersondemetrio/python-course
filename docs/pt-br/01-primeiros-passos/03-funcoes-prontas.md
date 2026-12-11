# Funções prontas do Python

> **Em uma frase:** funções prontas (em inglês, *built-in functions*) são ferramentas que já vêm com o Python, e você usa uma escrevendo o nome dela seguido de parênteses.

**Tempo:** cerca de 50 minutos · **Você precisa de:** [Textos](02-textos.md) · **Ao final você vai saber:** chamar funções prontas, diferenciar o nome de uma função de uma chamada, ler o que a pessoa digita com `input()`, arredondar números e numerar uma lista com `enumerate()`

## Por que importa

Você não precisa construir tudo do zero. O Python vem com dezenas de funções prontas para as tarefas mais comuns: mostrar texto, ler o que a pessoa digita, contar, converter, arredondar. Conhecer as principais economiza muito trabalho, e entender como **chamar** uma função evita uma das confusões mais comuns de quem está começando.

## Analogia

Pense numa cozinha que já veio com os eletrodomésticos instalados: liquidificador, torradeira, chaleira. Você não construiu nenhum deles, só usa. Cada aparelho tem um **nome** ("o liquidificador") e você **usa** apertando o botão e colocando alguma coisa dentro.

- Falar "o liquidificador" não é o mesmo que ligar o liquidificador. No Python, escrever `len` só **dá nome** à ferramenta.
- Escrever `len("café")` **aperta o botão**: chama a função com `"café"` dentro, e você recebe um resultado de volta.

## A ideia, passo a passo

### O que quer dizer "pronta"

Uma função **pronta** existe desde o momento em que o Python começa a rodar. Você não precisa criar com `def` nem importar nada. O `print` é a que você mais usou até agora.

As desta aula:

| Função | O que faz | Exemplo | Resultado |
|---|---|---|---|
| `print()` | mostra valores na tela | `print("oi")` | aparece `oi` |
| `input()` | pede para a pessoa digitar algo | `input("Nome? ")` | o texto digitado, como `str` |
| `len()` | conta itens ou caracteres | `len("chá")` | `3` |
| `type()` | diz o tipo de um valor | `type(3)` | `<class 'int'>` |
| `int()` `float()` `str()` | convertem para outro tipo | `int("5")` | `5` |
| `round()` | arredonda um número | `round(3.7)` | `4` |
| `enumerate()` | numera os itens de uma lista num laço | veja abaixo | |

### Chamar uma função: nome mais parênteses

Para **chamar** (executar) uma função, escreva o nome dela e depois `()`. O que vai dentro dos parênteses é a informação que você entrega a ela, chamada de **argumento**.

```python
print(len("cafezinho"))
```

Saída:

```text
9
```

Aqui duas funções são chamadas. O Python trabalha de dentro para fora: primeiro `len("cafezinho")` dá `9`, depois `print(9)` mostra o resultado.

### O nome sozinho não é uma chamada

Se você escreve o nome **sem** parênteses, está só se referindo à função, não executando. Imprimir isso mostra a descrição que o Python tem da ferramenta:

```python
print(len)
print(len("chá"))
```

Saída:

```text
<built-in function len>
3
```

A primeira linha não contou nada: ela só descreveu a ferramenta `len` ("função pronta len"). Você vai reencontrar isso no módulo 04, com arquivos: `arquivo.read` sem parênteses só descreve o método, enquanto `arquivo.read()` realmente lê o arquivo.

O mesmo vale para os **métodos**, que são funções presas a um valor por um ponto. `.upper()` transforma o texto em letras maiúsculas:

<!-- no-verify -->
```python
palavra = "chá"
print(palavra.upper)
print(palavra.upper())
```

```text
<built-in method upper of str object at 0x7f3a1c2b5e30>
CHÁ
```

(O número `0x7f...` é um endereço de memória e muda toda vez.) Sempre que aparecer um `<built-in ...>` ou `<bound method ...>` estranho na sua tela, a primeira coisa a conferir é: **esqueci os parênteses?**

### `print()`

Você já conhece bem o `print`. Ele pode receber vários argumentos, separados por vírgula:

```python
print("Peras:", 4, "Preço:", 2.5)
```

Saída:

```text
Peras: 4 Preço: 2.5
```

### `input()` sempre devolve texto

`input()` mostra uma mensagem, espera a pessoa digitar e apertar Enter, e devolve o que ela digitou **como string**, mesmo que ela tenha digitado só números.

<!-- no-verify -->
```python
idade = input("Quantos anos você tem? ")
print(type(idade))
```

```console
PS C:\Users\voce\Projetos> python idade.py
Quantos anos você tem? 30
<class 'str'>
```

Então, se você quer fazer contas com o valor, converta antes:

<!-- no-verify -->
```python
idade = int(input("Quantos anos você tem? "))
print(f"Ano que vem você vai ter {idade + 1}")
```

```console
PS C:\Users\voce\Projetos> python idade.py
Quantos anos você tem? 30
Ano que vem você vai ter 31
```

Repare de novo no "de dentro para fora": `input(...)` roda primeiro e dá `"30"`, depois `int("30")` dá `30`.

### `len()`

`len()` conta caracteres numa string e itens numa lista:

```python
print(len("Lisboa"))
print(len(["leite", "ovos", "pão"]))
print(len(""))
```

Saída:

```text
6
3
0
```

### `type()`, `int()`, `float()`, `str()`

Você conheceu estas em [Tipos de dados e variáveis](01-tipos-de-dados.md). Um lembrete rápido:

```python
print(type(2.5))
print(int("8") + 2)
print(float("1.5") + 1)
print(str(8) + "2")
```

Saída:

```text
<class 'float'>
10
2.5
82
```

### `round()`

`round()` arredonda um número. Com um segundo argumento, ele mantém essa quantidade de casas decimais:

```python
print(round(3.7))
print(round(3.14159, 2))
print(round(9.876, 1))
```

Saída:

```text
4
3.14
9.9
```

### `enumerate()`: numerando itens num laço

Quando você percorre uma lista com um laço, o `enumerate()` entrega a **posição** e o **item** juntos. As posições começam em `0`:

```python
compras = ["leite", "ovos", "pão"]
for posicao, item in enumerate(compras):
    print(posicao, item)
```

Saída:

```text
0 leite
1 ovos
2 pão
```

Pessoas costumam contar a partir de 1, então você pode dizer ao `enumerate` onde começar, com `start` (início):

```python
compras = ["leite", "ovos", "pão"]
for numero, item in enumerate(compras, start=1):
    print(f"{numero}. {item}")
```

Saída:

```text
1. leite
2. ovos
3. pão
```

Listas e laços ganham aulas completas no módulo 02.

### Palavras reservadas e nomes prontos

O Python tem dois tipos de palavras especiais, e elas se comportam de jeitos diferentes.

**Palavras reservadas** (em inglês, *keywords*) fazem parte da gramática do Python: `def`, `return`, `for`, `in`, `if`, `else`, `True`, `False`, `None` e mais algumas. Você **não pode** usar essas palavras como nomes.

<!-- error -->
```python
return = 5
```

```text
SyntaxError: invalid syntax
```

**Nomes prontos** como `print`, `len`, `str`, `int`, `list` e `input` **não** são palavras reservadas. O Python deixa você reaproveitar esses nomes para variáveis, mas isso esconde a ferramenta original, então é uma má ideia:

<!-- error -->
```python
str = "olá"
print(str(5))
```

```text
TypeError: 'str' object is not callable
```

A mensagem diz: "um objeto 'str' não pode ser chamado". Depois de `str = "olá"`, o nome `str` aponta para o texto `"olá"`, e não mais para a ferramenta de conversão, então `str(5)` tenta "chamar" um texto. **Regra prática:** nunca dê às suas variáveis os nomes `str`, `list`, `len`, `print`, `input`, `type`, `int` ou `sum`.

## Erros comuns

### Esquecer os parênteses

```python
nome = "ana"
print(nome.upper)
```

Você não vai ver `ANA`, e sim uma linha como `<built-in method upper of str object at 0x...>`. **Correção:** `print(nome.upper())`.

### Fazer conta com o que o `input()` devolveu

<!-- no-verify -->
```python
xicaras = input("Quantas xícaras? ")
print(xicaras * 2)
```

```console
Quantas xícaras? 3
33
```

`xicaras` é o texto `"3"`, e texto vezes 2 repete o texto. **Correção:** `xicaras = int(input("Quantas xícaras? "))`.

### Chamar algo que não é função

<!-- error -->
```python
total = 10
print(total())
```

```text
TypeError: 'int' object is not callable
```

Só funções podem ser chamadas com `()`. `total` é um número. **Correção:** `print(total)`.

### Usar uma variável chamada `len` (ou `str`, `list`...)

<!-- error -->
```python
len = 3
print(len("abc"))
```

```text
TypeError: 'int' object is not callable
```

**Correção:** escolha outro nome, como `tamanho`.

## Exercícios

### Preveja a saída

#### Exercício 1: De dentro para fora

```python
print(len("pão") + 1)
```

<details>
<summary>Ver resposta</summary>

```text
4
```

`len("pão")` é `3`, mais 1 dá `4`, e o `print` mostra.

</details>

#### Exercício 2: Nome ou chamada?

```python
print(type)
print(type(7))
```

<details>
<summary>Ver resposta</summary>

```text
<class 'type'>
<class 'int'>
```

A primeira linha só dá nome à ferramenta `type` (o Python descreve ela como uma classe). A segunda linha chama a ferramenta com `7`.

</details>

#### Exercício 3: Arredondando

```python
print(round(2.71828, 2))
print(round(7.6))
```

<details>
<summary>Ver resposta</summary>

```text
2.72
8
```

</details>

#### Exercício 4: Contando a partir de 1

```python
cores = ["vermelho", "azul"]
for n, cor in enumerate(cores, start=1):
    print(n, cor)
```

<details>
<summary>Ver resposta</summary>

```text
1 vermelho
2 azul
```

</details>

### Conserte o erro

#### Exercício 5: O pedido dobrado

A pessoa digita `4` e o programa imprime `44` em vez de `8`. Conserte.

<!-- no-verify -->
```python
pratos = input("Quantos pratos? ")
print(pratos * 2)
```

<details>
<summary>Dica</summary>

Que tipo o `input()` sempre devolve?

</details>

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
pratos = int(input("Quantos pratos? "))
print(pratos * 2)
```

```console
Quantos pratos? 4
8
```

</details>

#### Exercício 6: O nome quebrado

Por que isto dá erro, e como consertar?

<!-- no-verify -->
```python
list = ["chá", "café"]
print(len(list))
itens = list("abc")
```

<details>
<summary>Ver resposta</summary>

`list` é um nome pronto. Depois de `list = ["chá", "café"]`, ele não aponta mais para a ferramenta que cria listas, então `list("abc")` falha com `TypeError: 'list' object is not callable`. Troque o nome da variável:

```python
bebidas = ["chá", "café"]
print(len(bebidas))
itens = list("abc")
print(itens)
```

```text
2
['a', 'b', 'c']
```

</details>

### Escreva você

#### Exercício 7: Tamanho do nome

Peça o nome da pessoa com `input()` e imprima quantas letras ele tem, assim:

```console
Qual é o seu nome? Carla
Carla tem 5 letras
```

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
nome = input("Qual é o seu nome? ")
print(f"{nome} tem {len(nome)} letras")
```

</details>

#### Exercício 8: Dividindo a conta

Peça o total da conta e o número de pessoas (os dois com `input()`) e imprima quanto cada pessoa paga, arredondado para 2 casas decimais.

```console
Total da conta? 100
Quantas pessoas? 3
Cada pessoa paga 33.33
```

<details>
<summary>Dica</summary>

O total pode ter centavos, então converta com `float()`. O número de pessoas é inteiro, então use `int()`. Depois, use `round(valor, 2)`. Lembre que os centavos são digitados com ponto: `100.50`.

</details>

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
total = float(input("Total da conta? "))
pessoas = int(input("Quantas pessoas? "))
cada = total / pessoas
print(f"Cada pessoa paga {round(cada, 2)}")
```

</details>

#### Exercício 9: Lista de tarefas numerada

Crie uma lista com três tarefas e imprima numerada a partir de 1, no formato `1. tarefa`.

<details>
<summary>Ver resposta</summary>

```python
tarefas = ["regar as plantas", "sovar a argila", "comprar café"]
for numero, tarefa in enumerate(tarefas, start=1):
    print(f"{numero}. {tarefa}")
```

```text
1. regar as plantas
2. sovar a argila
3. comprar café
```

</details>

## Revisão

Estes retomam [Tipos de dados e variáveis](01-tipos-de-dados.md) e [Textos](02-textos.md).

#### Revisão 1: Texto mais número

Conserte esta linha de dois jeitos diferentes:

<!-- no-verify -->
```python
print("Itens: " + 3)
```

<details>
<summary>Ver resposta</summary>

```python
print("Itens: " + str(3))
print(f"Itens: {3}")
```

```text
Itens: 3
Itens: 3
```

</details>

#### Revisão 2: Preveja a saída

```python
a = 1
b = a
a = 5
print(f"{a} {b}")
```

<details>
<summary>Ver resposta</summary>

```text
5 1
```

`b` recebeu o valor que `a` tinha naquele momento (`1`). Mudar o `a` depois não muda o `b`.

</details>

## Resumo

- Funções prontas vêm com o Python: `print`, `input`, `len`, `type`, `int`, `float`, `str`, `round`, `enumerate`.
- Uma função só roda quando você **chama**: nome **mais** parênteses. O nome sozinho só descreve a ferramenta.
- `input()` sempre devolve um `str`. Converta antes de fazer contas.
- `enumerate(lista, start=1)` entrega um número e um item a cada volta do laço.
- Palavras reservadas (`def`, `return`, `for`...) não podem ser nomes. Nomes prontos (`str`, `list`, `len`...) podem, mas você nunca deve reaproveitar.

## Se você travar

- **Aparece algo como `<built-in function len>` ou `<built-in method upper ...>`**: você deu nome à função, mas não chamou. Coloque os parênteses: `len(x)`, `palavra.upper()`.
- **Contas com `input()` dão resultados estranhos, como `33` em vez de `6`**: o `input()` sempre devolve texto. Converta antes com `int()` ou `float()`.
- **`TypeError: '...' object is not callable`** ("o objeto ... não pode ser chamado"): você colocou `()` depois de algo que não é função, ou reaproveitou um nome pronto como `str`, `list` ou `len` numa variável. Troque o nome da variável.
- Ainda sem sair do lugar? Releia [O nome sozinho não é uma chamada](#o-nome-sozinho-não-é-uma-chamada) e siga o roteiro de [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Você pode seguir para a próxima aula se consegue, sem olhar:

- [ ] Explicar a diferença entre `len` e `len("olá")`.
- [ ] Dizer que tipo o `input()` sempre devolve, e como transformar em número.
- [ ] Imprimir uma lista numerada a partir de 1 com `enumerate`.

<!-- nav:start -->

---

[← Anterior: Textos: trabalhando com strings](02-textos.md) · [Índice](../README.md) · [Próxima: Prática →](04-pratica.md)

<!-- nav:end -->
