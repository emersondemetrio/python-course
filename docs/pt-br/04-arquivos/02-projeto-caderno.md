# Projeto: Notas Rápidas

> **Em uma frase:** você vai construir o `notas.py`, um programinha que pede uma nota, guarda no arquivo `notas.txt` e mostra todas as suas notas numeradas, inclusive as de ontem.

**Tempo:** cerca de 60 a 90 minutos · **Você precisa de:** [Arquivos](01-arquivos.md) · **Ao final você vai saber:** montar um programa completo a partir de funções pequenas e uma `main()`

## Por que importa

Este é o seu primeiro programa que **lembra das coisas**. Ele usa quase tudo o que você aprendeu até aqui: variáveis, f-strings, `input`, listas, `for`, funções, `return` e arquivos. Construir o programa passo a passo, uma função pequena de cada vez, é exatamente como programadores constroem programas maiores também.

## Analogia

Pense numa cozinha com três cozinheiros e um chef. Um cozinheiro só **anota** os pedidos no quadro. Outro só **lê** o quadro em voz alta. Outro só **recebe** os pedidos dos clientes. Nenhum deles decide o que acontece depois. Quem decide é o chef, a `main()`: "receba o pedido, anote no quadro, agora leia o quadro". Cada cozinheiro faz um trabalho simples e bem feito, e só uma pessoa controla o fluxo.

## A ideia, passo a passo

Crie uma pasta para este projeto dentro da sua pasta `Projetos`, abra no editor e crie um arquivo chamado `notas.py`.

```powershell
cd ~\Projetos
mkdir notas
cd notas
cursor .
```

No macOS ou no Linux:

```bash
cd ~/Projetos
mkdir notas
cd notas
cursor .
```

(Se você usa o VS Code em vez do Cursor, troque `cursor .` por `code .`.)

### Passo 1: uma constante com o nome do arquivo

No topo do `notas.py`, escreva:

<!-- no-verify -->
```python
ARQUIVO_NOTAS = "notas.txt"
```

Isto é só um texto com o nome do arquivo. Ainda não abre nem cria nada. Escrevemos o nome da variável em MAIÚSCULAS porque ela é uma **constante**: um valor definido uma vez que nunca muda. O Python não obriga isso; é uma convenção que avisa às outras pessoas "não me altere".

Por que usar uma variável? Se um dia você quiser renomear o arquivo, muda em **um** lugar só, em vez de caçar o nome pelo programa inteiro.

### Passo 2: uma função que salva uma nota

<!-- no-verify -->
```python
def salvar_nota(nome_arquivo, nota):
    with open(nome_arquivo, "a", encoding="utf-8") as arquivo:
        arquivo.write(nota + "\n")
```

- `nome_arquivo` e `nota` são **parâmetros**: nomes que só existem dentro da função. Eles recebem os valores que você passar quando chamar a função.
- Usamos `"a"` porque queremos que a lista de notas **cresça**. Com `"w"`, cada nota nova apagaria todas as antigas.
- `+ "\n"` coloca cada nota na sua própria linha.

Teste agora mesmo. Coloque estas linhas embaixo da função, salve com `Ctrl+S` e rode `python notas.py`:

```python
def salvar_nota(nome_arquivo, nota):
    with open(nome_arquivo, "a", encoding="utf-8") as arquivo:
        arquivo.write(nota + "\n")


salvar_nota("notas.txt", "comprar café")
salvar_nota("notas.txt", "ligar para o dentista")

with open("notas.txt", "r", encoding="utf-8") as arquivo:
    print(arquivo.read())
```

Saída:

```text
comprar café
ligar para o dentista
```

Você também pode conferir o arquivo no terminal: `cat notas.txt` (funciona no PowerShell também). Se rodar o programa de novo, as duas notas são acrescentadas outra vez: é o `"a"` fazendo o trabalho dele. Apague o `notas.txt` sempre que quiser começar do zero.

Quando funcionar, **apague as linhas de teste**. Deixe só a função.

### Passo 3: uma função que lê todas as notas

<!-- no-verify -->
```python
def ler_notas(nome_arquivo):
    with open(nome_arquivo, "a", encoding="utf-8") as arquivo:
        arquivo.write("")
    with open(nome_arquivo, "r", encoding="utf-8") as arquivo:
        return arquivo.read().splitlines()
```

Repare em duas coisas:

- O primeiro `with` abre o arquivo no modo `"a"` e não escreve nada. Por quê? Na primeiríssima vez que você rodar o programa, o `notas.txt` ainda não existe, e o modo `"r"` daria erro com `FileNotFoundError`. O modo `"a"` cria o arquivo se ele não existir, e nunca apaga nada.
- Esta função **devolve** (`return`) a lista de notas. Ela não mostra nada na tela. Ler e mostrar são dois trabalhos diferentes.

Teste:

```python
def salvar_nota(nome_arquivo, nota):
    with open(nome_arquivo, "a", encoding="utf-8") as arquivo:
        arquivo.write(nota + "\n")


def ler_notas(nome_arquivo):
    with open(nome_arquivo, "a", encoding="utf-8") as arquivo:
        arquivo.write("")
    with open(nome_arquivo, "r", encoding="utf-8") as arquivo:
        return arquivo.read().splitlines()


print(ler_notas("notas.txt"))
salvar_nota("notas.txt", "comprar café")
print(ler_notas("notas.txt"))
```

Saída:

```text
[]
['comprar café']
```

A primeira chamada devolve uma lista vazia `[]` porque o arquivo acabou de ser criado, vazio. Depois de salvar uma nota, a lista tem um item.

### Passo 4: uma função que mostra as notas

<!-- no-verify -->
```python
def mostrar_notas(notas):
    print("Suas notas:")
    for numero, nota in enumerate(notas, start=1):
        print(f"{numero}. {nota}")
```

Esta recebe uma **lista** (não um nome de arquivo) e só mostra na tela. Ela não sabe nem se importa de onde a lista veio. Teste com uma lista escrita à mão:

```python
def mostrar_notas(notas):
    print("Suas notas:")
    for numero, nota in enumerate(notas, start=1):
        print(f"{numero}. {nota}")


mostrar_notas(["comprar café", "ligar para o dentista", "regar as plantas"])
```

Saída:

```text
Suas notas:
1. comprar café
2. ligar para o dentista
3. regar as plantas
```

### Passo 5: uma função que pede uma nota

<!-- no-verify -->
```python
def pedir_nota():
    return input("Escreva uma nota: ")
```

O `input` mostra a mensagem, espera você digitar e apertar Enter, e devolve o que você digitou como texto. A função devolve esse texto para quem a chamou.

### Passo 6: `main()`, o chef

Agora a função que controla o fluxo inteiro:

<!-- no-verify -->
```python
def main():
    nota = pedir_nota()
    salvar_nota(ARQUIVO_NOTAS, nota)
    notas = ler_notas(ARQUIVO_NOTAS)
    mostrar_notas(notas)


main()
```

Leia a `main()` em voz alta: "peça uma nota, salve no arquivo de notas, leia todas as notas, mostre". Parece uma receita. Todos os detalhes ficam dentro das outras funções.

A última linha, `main()`, é a **chamada**. Sem ela, o Python só *definiria* as funções e o programa não faria nada.

O nome `main` vem do inglês e quer dizer "principal". Ele não é obrigatório, mas é o nome que programadores do mundo inteiro usam para a função que comanda o programa, então vale a pena se acostumar com ele.

### O programa completo

<!-- no-verify -->
```python
ARQUIVO_NOTAS = "notas.txt"


def salvar_nota(nome_arquivo, nota):
    with open(nome_arquivo, "a", encoding="utf-8") as arquivo:
        arquivo.write(nota + "\n")


def ler_notas(nome_arquivo):
    with open(nome_arquivo, "a", encoding="utf-8") as arquivo:
        arquivo.write("")
    with open(nome_arquivo, "r", encoding="utf-8") as arquivo:
        return arquivo.read().splitlines()


def mostrar_notas(notas):
    print("Suas notas:")
    for numero, nota in enumerate(notas, start=1):
        print(f"{numero}. {nota}")


def pedir_nota():
    return input("Escreva uma nota: ")


def main():
    nota = pedir_nota()
    salvar_nota(ARQUIVO_NOTAS, nota)
    notas = ler_notas(ARQUIVO_NOTAS)
    mostrar_notas(notas)


main()
```

Rode algumas vezes. As notas das vezes anteriores continuam lá:

```console
PS C:\Users\voce\Projetos\notas> python notas.py
Escreva uma nota: comprar café
Suas notas:
1. comprar café
PS C:\Users\voce\Projetos\notas> python notas.py
Escreva uma nota: ligar para o dentista
Suas notas:
1. comprar café
2. ligar para o dentista
```

### Parâmetro ou variável global? Por que `nome_arquivo` e `ARQUIVO_NOTAS` têm nomes diferentes

`ARQUIVO_NOTAS` é criada no topo do arquivo, fora de todas as funções. `nome_arquivo` é um parâmetro que só existe dentro de `salvar_nota` e de `ler_notas`. Quando a `main()` chama `salvar_nota(ARQUIVO_NOTAS, nota)`, o **valor** de `ARQUIVO_NOTAS` (o texto `"notas.txt"`) é passado para a função, e lá dentro ele se chama `nome_arquivo`.

O valor que você passa numa chamada se chama **argumento**. Então: em `def salvar_nota(nome_arquivo, nota)`, `nome_arquivo` é um **parâmetro**. Em `salvar_nota(ARQUIVO_NOTAS, nota)`, `ARQUIVO_NOTAS` é um **argumento**. Nomes diferentes, mesmo valor, naquele momento.

## Erros comuns

### Definir a `main()` e nunca chamar

<!-- no-verify -->
```python
def main():
    nota = pedir_nota()
    salvar_nota(ARQUIVO_NOTAS, nota)
```

Você roda o programa e nada acontece. Nenhum erro, nenhuma pergunta. Definir uma função não executa a função. **Correção:** acrescente `main()` no final do arquivo, sem indentação.

### Chamar uma função antes de ela ser definida

<!-- error -->
```python
main()


def main():
    print("Olá")
```

```text
NameError: name 'main' is not defined. Did you mean: 'min'?
```

A mensagem quer dizer "o nome 'main' não está definido. Você quis dizer 'min'?". (A parte do "Did you mean" é só o Python chutando um nome parecido que já existe, `min`. Aqui o chute está errado; ignore.) O Python lê o arquivo de cima para baixo. Na primeira linha, `main` ainda não existe. **Correção:** coloque todos os `def` primeiro e a chamada `main()` bem no final.

### Esquecer de salvar o arquivo antes de rodar

Você muda o código, roda, e aparece o comportamento antigo. O editor mostra um ponto (ou uma bolinha branca) na aba quando há mudanças não salvas. **Correção:** `Ctrl+S`, depois rode.

### Mostrar em vez de devolver

<!-- no-verify -->
```python
def ler_notas(nome_arquivo):
    with open(nome_arquivo, "r", encoding="utf-8") as arquivo:
        print(arquivo.read().splitlines())
```

Agora `notas = ler_notas(ARQUIVO_NOTAS)` guarda `None` (o valor "nada"), e `mostrar_notas(notas)` dá erro:

<!-- error -->
```python
def mostrar_notas(notas):
    for numero, nota in enumerate(notas, start=1):
        print(f"{numero}. {nota}")


mostrar_notas(None)
```

```text
TypeError: 'NoneType' object is not iterable
```

Em português: "um objeto do tipo None não dá para percorrer". Uma função sem `return` devolve `None`. **Correção:** faça `return` da lista, e deixe o `mostrar_notas` cuidar de mostrar.

## Exercícios

Cada exercício muda o programa completo acima. Copie o programa para o `notas.py` antes e confira que ele roda.

### Preveja a saída

#### Exercício 1: O que fica salvo?

Imagine que o `notas.txt` não existe. O que isto mostra?

```python
def salvar_nota(nome_arquivo, nota):
    with open(nome_arquivo, "a", encoding="utf-8") as arquivo:
        arquivo.write(nota + "\n")


def ler_notas(nome_arquivo):
    with open(nome_arquivo, "a", encoding="utf-8") as arquivo:
        arquivo.write("")
    with open(nome_arquivo, "r", encoding="utf-8") as arquivo:
        return arquivo.read().splitlines()


salvar_nota("notas.txt", "pagar o aluguel")
salvar_nota("notas.txt", "comprar pão")
notas = ler_notas("notas.txt")
print(len(notas))
print(notas[0])
```

<details>
<summary>Ver resposta</summary>

Saída:

```text
2
pagar o aluguel
```

Duas notas foram salvas. `notas[0]` é a primeira, porque as listas começam a contar do 0.

</details>

### Conserte o erro

#### Exercício 2: O caderno com amnésia

Alguém mudou um caractere em `salvar_nota`, e agora só a última nota sobrevive. Qual foi, e como consertar?

<!-- no-verify -->
```python
def salvar_nota(nome_arquivo, nota):
    with open(nome_arquivo, "w", encoding="utf-8") as arquivo:
        arquivo.write(nota + "\n")
```

<details>
<summary>Ver resposta</summary>

O modo mudou de `"a"` para `"w"`. O modo `"w"` apaga o arquivo toda vez que abre. Volte para `"a"`.

</details>

### Escreva você

#### Exercício 3: Mostrar a contagem

Depois da lista, mostre quantas notas existem, assim:

```console
Suas notas:
1. comprar café
2. ligar para o dentista
Você tem 2 notas.
```

<details>
<summary>Dica</summary>

`len(notas)` dá o número de itens da lista. Acrescente uma linha em `mostrar_notas`, depois do laço (não dentro dele).

</details>

<details>
<summary>Ver resposta</summary>

```python
def mostrar_notas(notas):
    print("Suas notas:")
    for numero, nota in enumerate(notas, start=1):
        print(f"{numero}. {nota}")
    print(f"Você tem {len(notas)} notas.")


mostrar_notas(["comprar café", "ligar para o dentista"])
```

Saída:

```text
Suas notas:
1. comprar café
2. ligar para o dentista
Você tem 2 notas.
```

Se o `print` estivesse indentado um nível a mais, ele rodaria uma vez para cada nota.

</details>

#### Exercício 4: Ignorar notas vazias

Se você só aperta Enter sem digitar nada, uma linha vazia é salva. Mude a `main()` para que uma nota vazia (ou só com espaços) **não** seja salva, e apareça uma mensagem no lugar.

```console
PS C:\Users\voce\Projetos\notas> python notas.py
Escreva uma nota:
Nota vazia, nada foi salvo.
Suas notas:
1. comprar café
```

<details>
<summary>Dica</summary>

`nota.strip()` tira os espaços das duas pontas. Um texto vazio `""` conta como falso num `if`, então `if nota.strip() == "":` (ou `if not nota.strip():`) detecta uma nota vazia.

</details>

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
def main():
    nota = pedir_nota()
    if nota.strip() == "":
        print("Nota vazia, nada foi salvo.")
    else:
        salvar_nota(ARQUIVO_NOTAS, nota)
    notas = ler_notas(ARQUIVO_NOTAS)
    mostrar_notas(notas)
```

A decisão fica na `main()`, a função que controla o fluxo. A `salvar_nota` continua simples: salva o que receber.

</details>

#### Exercício 5: Um menu que continua (desafio)

Agora o programa pede uma nota e termina. Faça ele mostrar um menu e continuar rodando até a pessoa escolher sair:

```console
PS C:\Users\voce\Projetos\notas> python notas.py
1) Adicionar uma nota
2) Mostrar as notas
0) Sair
Escolha: 1
Escreva uma nota: comprar café
1) Adicionar uma nota
2) Mostrar as notas
0) Sair
Escolha: 2
Suas notas:
1. comprar café
1) Adicionar uma nota
2) Mostrar as notas
0) Sair
Escolha: 0
Tchau!
```

<details>
<summary>Dica</summary>

Um laço `while True:` repete o seu bloco para sempre. Dentro dele, `break` para o laço na hora. Então o formato é:

```python
while True:
    # mostre o menu
    # peça uma escolha
    # se a escolha for "0": mostre "Tchau!" e dê break
    # elif "1": peça e salve
    # elif "2": leia e mostre
```

Lembre que o `input` sempre devolve texto, então compare com `"1"`, e não com `1`.

</details>

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
def mostrar_menu():
    print("1) Adicionar uma nota")
    print("2) Mostrar as notas")
    print("0) Sair")


def main():
    while True:
        mostrar_menu()
        escolha = input("Escolha: ")
        if escolha == "0":
            print("Tchau!")
            break
        elif escolha == "1":
            nota = pedir_nota()
            salvar_nota(ARQUIVO_NOTAS, nota)
        elif escolha == "2":
            mostrar_notas(ler_notas(ARQUIVO_NOTAS))
        else:
            print("Opção desconhecida, tente de novo.")


main()
```

`mostrar_notas(ler_notas(ARQUIVO_NOTAS))` chama primeiro a `ler_notas`, e passa o resultado direto para a `mostrar_notas`. É o mesmo que duas linhas com uma variável no meio.

</details>

## Revisão

#### Revisão 1: parâmetro ou argumento? (módulo 03)

Neste código, quais nomes são **parâmetros** e quais valores são **argumentos**?

<!-- no-verify -->
```python
def saudar(nome, periodo):
    print(f"Boa {periodo}, {nome}!")


saudar("Ana", "noite")
```

<details>
<summary>Ver resposta</summary>

`nome` e `periodo` são parâmetros (no `def`). `"Ana"` e `"noite"` são argumentos (na chamada). O programa mostra `Boa noite, Ana!`.

</details>

#### Revisão 2: concatenação ou interpolação (módulo 01)

O que cada linha mostra, e qual delas dá erro?

<!-- no-verify -->
```python
quantidade = 3
print(f"Você tem {quantidade} notas")
print("Você tem " + str(quantidade) + " notas")
print("Você tem " + quantidade + " notas")
```

<details>
<summary>Ver resposta</summary>

As duas primeiras mostram `Você tem 3 notas`. A terceira dá erro, `TypeError: can only concatenate str (not "int") to str`, porque o `+` não consegue juntar um texto com um número. A f-string converte o número sozinha; com `+` você precisa de `str(quantidade)`.

</details>

## Resumo

- Um programa de verdade é um conjunto de funções pequenas, cada uma com um trabalho, mais uma `main()` que controla o fluxo.
- Salve com o modo `"a"` para a lista crescer; leia com `read().splitlines()` para ganhar uma lista.
- Abrir o arquivo no modo `"a"` antes de ler cria o arquivo na primeira vez e evita o `FileNotFoundError`.
- Funções que **leem** devem devolver (`return`) os dados; funções que **mostram** devem imprimir.
- Defina tudo primeiro e chame a `main()` na última linha.

## Se você travar

- **O programa não faz nada quando você roda**: confira se a última linha é `main()`, sem indentação.
- **`NameError: name '...' is not defined`**: alguma função está sendo chamada antes do seu `def`, ou o nome está escrito diferente. Todos os `def` vêm primeiro; a `main()` vem por último.
- **`TypeError: 'NoneType' object is not iterable`**: uma função que deveria devolver uma lista está imprimindo a lista em vez de devolver. Releia [Mostrar em vez de devolver](#mostrar-em-vez-de-devolver).
- **Você mudou o código mas nada mudou**: salve com `Ctrl+S` antes de rodar.
- Ainda sem saída? Siga os passos de [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Você pode seguir para o próximo módulo se consegue, sem olhar:

- [ ] Explicar o que cada uma das cinco funções do `notas.py` faz, com uma frase para cada
- [ ] Explicar por que a `ler_notas` abre o arquivo no modo `"a"` antes de ler
- [ ] Acrescentar uma funcionalidade nova (como a contagem de notas) mudando uma função só

<!-- nav:start -->

---

[← Anterior: Arquivos](01-arquivos.md) · [Índice](../README.md) · [Próxima: 05 · Git e GitHub →](../05-git-e-github/README.md)

<!-- nav:end -->
