# Marco 1: Um arquivo de texto

> **Em uma frase:** a primeira versão do Atanor é um programinha que guarda suas peças de cerâmica num arquivo de texto e depois mostra todas elas, numeradas.

**Tempo:** cerca de 90 minutos · **Você precisa de:** módulos [00](../00-conheca-seu-computador/README.md) a [04 · Arquivos](../04-arquivos/README.md) · **Ao final você vai saber:** guardar dados num arquivo e ler de volta, e organizar um programa em funções pequenas comandadas por `main()`

## Objetivo

Escrever o `atanor.py`, um programa pequeno que pede uma peça de cerâmica, guarda essa peça num arquivo de texto e mostra todas as peças guardadas até agora, numeradas.

## Pré-requisitos

Módulos 00 a 04: o terminal, variáveis, textos e f-strings, listas, `for`, funções com `return` e leitura e escrita de arquivos. Se algum desses ainda estiver confuso, releia antes [Funções](../03-funcoes/01-funcoes.md) e [Arquivos](../04-arquivos/01-arquivos.md).

## O que você vai construir

Quando você rodar, vai ficar assim:

```console
PS C:\Users\voce\Projetos\atanor> python atanor.py
Nome da peça: Tigela azul
Argila: grés
Salva!

Suas peças:
1. Tigela azul (grés)
2. Vaso pequeno (porcelana)
```

Cada peça é uma linha do arquivo `pecas.txt`, com o nome e a argila separados por ponto e vírgula:

```text
Tigela azul;grés
Vaso pequeno;porcelana
```

Por que ponto e vírgula? Porque é um caractere que quase nunca aparece no nome de uma peça. Assim dá para usá-lo para separar a linha de novo em duas partes.

## Passo a passo

### Passo 1: Crie a pasta e o arquivo

Dentro da sua pasta `Projetos`, crie uma pasta chamada `atanor`, abra essa pasta no Cursor e crie um arquivo vazio chamado `atanor.py`.

<details>
<summary>Ver resposta</summary>

```powershell
cd ~\Projetos
mkdir atanor
cd atanor
cursor .
```

No Cursor, crie o arquivo `atanor.py` na barra lateral.

</details>

### Passo 2: Transforme uma peça numa linha

Escreva uma função `criar_linha(nome, argila)` que **devolve** o texto que vai para o arquivo. Ela não imprime nada e não mexe no arquivo. Ela só monta o texto.

```python
print(criar_linha("Tigela azul", "grés"))
```

Deve imprimir:

```text
Tigela azul;grés
```

<details>
<summary>Dica</summary>

Use uma f-string com um `;` entre os dois valores.

</details>

<details>
<summary>Ver resposta</summary>

```python
def criar_linha(nome, argila):
    return f"{nome};{argila}"


print(criar_linha("Tigela azul", "grés"))
```

Saída:

```text
Tigela azul;grés
```

A função só **devolve** o texto. Quem chama decide o que fazer com ele: imprimir, guardar no arquivo, ou os dois.

</details>

### Passo 3: Transforme uma linha de volta numa peça

Agora o contrário. Escreva `descrever(linha)`, que recebe uma linha como `"Tigela azul;grés"` e devolve `"Tigela azul (grés)"`.

<details>
<summary>Dica</summary>

`linha.split(";")` corta o texto em cada `;` e entrega uma lista. O primeiro item é o nome, o segundo é a argila.

</details>

<details>
<summary>Ver resposta</summary>

```python
def descrever(linha):
    partes = linha.split(";")
    nome = partes[0]
    argila = partes[1]
    return f"{nome} ({argila})"


print(descrever("Tigela azul;grés"))
print(descrever("Vaso pequeno;porcelana"))
```

Saída:

```text
Tigela azul (grés)
Vaso pequeno (porcelana)
```

</details>

### Passo 4: Guarde uma peça no arquivo

Escreva `salvar_peca(nome, argila)`, que abre `pecas.txt` no modo **acrescentar** (`"a"`) e escreve a linha seguida de `\n`. Use a função `criar_linha` que você já tem.

Rode uma vez para testar e depois abra `pecas.txt` no Cursor para conferir.

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
def salvar_peca(nome, argila):
    with open("pecas.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(criar_linha(nome, argila) + "\n")


salvar_peca("Tigela azul", "grés")
```

- `"a"` acrescenta no fim do arquivo. Se você usasse `"w"`, cada vez que guardasse uma peça as anteriores seriam apagadas.
- `\n` coloca cada peça na sua própria linha.
- `encoding="utf-8"` faz as letras com acento (como em "grés") funcionarem no Windows.

</details>

### Passo 5: Leia todas as peças

Escreva `carregar_pecas()`, que lê `pecas.txt` e **devolve uma lista de linhas**, sem o `\n` no fim.

<details>
<summary>Dica</summary>

`arquivo.read()` entrega o texto inteiro. `.splitlines()` transforma esse texto numa lista, um item por linha, já sem o `\n`.

</details>

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
def carregar_pecas():
    with open("pecas.txt", "r", encoding="utf-8") as arquivo:
        return arquivo.read().splitlines()


print(carregar_pecas())
```

```console
PS C:\Users\voce\Projetos\atanor> python atanor.py
['Tigela azul;grés']
```

</details>

### Passo 6: Mostre as peças, numeradas

Escreva `mostrar_pecas(linhas)`, que recebe a lista de linhas e imprime cada peça numerada a partir de 1. Teste com uma lista escrita à mão, sem o arquivo.

```python
mostrar_pecas(["Tigela azul;grés", "Vaso pequeno;porcelana"])
```

Deve imprimir:

```text
Suas peças:
1. Tigela azul (grés)
2. Vaso pequeno (porcelana)
```

<details>
<summary>Dica</summary>

`enumerate(linhas, start=1)` entrega o número e a linha juntos. Use `descrever` para montar o texto.

</details>

<details>
<summary>Ver resposta</summary>

```python
def descrever(linha):
    partes = linha.split(";")
    return f"{partes[0]} ({partes[1]})"


def mostrar_pecas(linhas):
    print("Suas peças:")
    for numero, linha in enumerate(linhas, start=1):
        print(f"{numero}. {descrever(linha)}")


mostrar_pecas(["Tigela azul;grés", "Vaso pequeno;porcelana"])
```

Saída:

```text
Suas peças:
1. Tigela azul (grés)
2. Vaso pequeno (porcelana)
```

</details>

### Passo 7: Uma função para comandar tudo

Agora o seu programa tem funções pequenas, e cada uma faz uma coisa só. Escreva uma função `main()` que **comanda o fluxo inteiro**:

1. Pede o nome e a argila com `input`.
2. Guarda a peça.
3. Imprime `Salva!` e uma linha em branco.
4. Carrega todas as peças e mostra.

No fim do arquivo, chame `main()`. Essa é a única linha fora de uma função que faz alguma coisa de verdade.

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
def criar_linha(nome, argila):
    return f"{nome};{argila}"


def descrever(linha):
    partes = linha.split(";")
    return f"{partes[0]} ({partes[1]})"


def salvar_peca(nome, argila):
    with open("pecas.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(criar_linha(nome, argila) + "\n")


def carregar_pecas():
    with open("pecas.txt", "r", encoding="utf-8") as arquivo:
        return arquivo.read().splitlines()


def mostrar_pecas(linhas):
    print("Suas peças:")
    for numero, linha in enumerate(linhas, start=1):
        print(f"{numero}. {descrever(linha)}")


def main():
    nome = input("Nome da peça: ")
    argila = input("Argila: ")
    salvar_peca(nome, argila)
    print("Salva!")
    print()
    mostrar_pecas(carregar_pecas())


main()
```

Ler a `main()` é como ler a receita do programa: você vê cada passo em ordem, e os detalhes ficam nas outras funções.

</details>

## Confira se funciona

Apague o `pecas.txt` (se ele existir) e rode o programa duas vezes:

```console
PS C:\Users\voce\Projetos\atanor> python atanor.py
Nome da peça: Tigela azul
Argila: grés
Salva!

Suas peças:
1. Tigela azul (grés)
PS C:\Users\voce\Projetos\atanor> python atanor.py
Nome da peça: Vaso pequeno
Argila: porcelana
Salva!

Suas peças:
1. Tigela azul (grés)
2. Vaso pequeno (porcelana)
```

Se a segunda execução ainda mostra a primeira peça, o arquivo está funcionando: os dados sobreviveram depois que o programa fechou.

## Commit

Ainda não tem Git. Ele chega na próximo marco. Por enquanto, só mantenha a pasta guardada.

## Desafios extras

#### Extra 1: Conte as peças

Depois da lista, imprima `Você tem 2 peças.` usando a quantidade de linhas.

<details>
<summary>Ver resposta</summary>

```python
linhas = ["Tigela azul;grés", "Vaso pequeno;porcelana"]
print(f"Você tem {len(linhas)} peças.")
```

Saída:

```text
Você tem 2 peças.
```

</details>

#### Extra 2: Não guarde nomes vazios

Se a pessoa apertar Enter sem digitar um nome, imprima `O nome não pode ficar vazio.` e não guarde nada.

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
def main():
    nome = input("Nome da peça: ").strip()
    if nome == "":
        print("O nome não pode ficar vazio.")
        return
    argila = input("Argila: ")
    salvar_peca(nome, argila)
    print("Salva!")
    print()
    mostrar_pecas(carregar_pecas())
```

`.strip()` tira os espaços do começo e do fim, então digitar só espaços também conta como vazio. Um `return` sem nada depois simplesmente termina a função mais cedo.

</details>

#### Extra 3: Acrescente a técnica

Peça um terceiro campo, a técnica (por exemplo `torno` ou `modelagem manual`), e mostre também: `1. Tigela azul (grés, torno)`.

<details>
<summary>Ver resposta</summary>

```python
def criar_linha(nome, argila, tecnica):
    return f"{nome};{argila};{tecnica}"


def descrever(linha):
    nome, argila, tecnica = linha.split(";")
    return f"{nome} ({argila}, {tecnica})"


print(descrever(criar_linha("Tigela azul", "grés", "torno")))
```

Saída:

```text
Tigela azul (grés, torno)
```

`nome, argila, tecnica = ...` coloca cada item da lista na sua própria variável de uma vez. Se o seu `pecas.txt` antigo tiver linhas com só duas partes, apague o arquivo antes, senão `descrever` vai dar erro nessas linhas.

</details>

## Se você travar

- `FileNotFoundError: ... 'pecas.txt'`: você chamou `carregar_pecas()` antes de guardar qualquer peça, ou rodou o programa de outra pasta. Confira com `pwd` se o terminal está dentro de `atanor`.
- `IndexError: list index out of range` dentro de `descrever`: alguma linha do `pecas.txt` está sem `;`. Abra o arquivo no Cursor e corrija ou apague essa linha.
- A peça nova não aparece: provavelmente você usou `"w"` em vez de `"a"`, ou esqueceu de salvar o arquivo no Cursor antes de rodar (`Ctrl+S`).
- Continua sem saída? Siga os passos de [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Você pode seguir para a próximo marco se consegue:

- [ ] Explicar, sem olhar, por que `salvar_peca` usa `"a"` e não `"w"`.
- [ ] Explicar o que `criar_linha` e `descrever` fazem e por que uma é o contrário da outra.
- [ ] Rodar o `atanor.py` duas vezes e ver as peças da primeira execução aparecendo na segunda.

<!-- nav:start -->

---

[← Anterior: 12 · Projeto final: Atanor](README.md) · [Índice](../README.md) · [Próxima: Marco 2: Um repositório →](02-repositorio.md)

<!-- nav:end -->
