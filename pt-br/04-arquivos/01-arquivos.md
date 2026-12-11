# Arquivos

> **Em uma frase:** um arquivo deixa o seu programa guardar texto no disco e ler de volta depois, mesmo depois que o programa terminou.

**Tempo:** cerca de 60 minutos · **Você precisa de:** [Funções](../03-funcoes/01-funcoes.md) e [Listas](../02-decisoes-e-repeticoes/02-listas.md) · **Ao final você vai saber:** criar arquivos de texto, ler e acrescentar linhas neles a partir do Python

## Por que importa

As variáveis vivem na memória do computador, e a memória é apagada quando o programa termina. Se você quer que uma lista de compras, um diário ou uma lista de clientes ainda esteja lá amanhã, precisa colocar isso num arquivo. Quase todo programa de verdade que você usa (um app de notas, uma planilha, um jogo que salva o progresso) lê e escreve arquivos.

## Analogia

Pense num caderno guardado numa gaveta. A gaveta é o disco. O **nome escrito na capa** é o nome do arquivo. Saber o nome do caderno não deixa você ler o que está dentro: primeiro você precisa **tirar da gaveta e abrir**. Aí sim dá para ler as páginas, ou escrever numa página nova no final. Quando termina, você **fecha e guarda de volta**, para nada estragar.

O Python funciona do mesmo jeito: um nome de arquivo, depois abrir, depois ler ou escrever, depois fechar.

## A ideia, passo a passo

### Um nome de arquivo é só um texto

Esta linha **não** abre, não cria e não lê nada:

<!-- no-verify -->
```python
nome_arquivo = "compras.txt"
```

`nome_arquivo` é uma variável que guarda o texto `"compras.txt"`. É o nome na capa do caderno, nada mais. O arquivo no disco é outra coisa. Para usar o arquivo, você precisa pedir ao Python para abri-lo.

### Criando um arquivo com `open` e o modo `"w"`

`open` é uma função pronta do Python. Ela recebe o nome do arquivo e um **modo**, que diz o que você quer fazer:

| Modo | Nome | O que faz |
|---|---|---|
| `"r"` | read (ler) | Abre um arquivo que já existe, para ler. Dá erro se o arquivo não existir. |
| `"w"` | write (escrever) | Cria o arquivo, ou **apaga tudo** que tem nele se ele já existir, e então deixa você escrever. |
| `"a"` | append (acrescentar) | Abre o arquivo e escreve no **final**. Cria o arquivo se ele não existir. Nunca apaga nada. |

O jeito seguro de abrir um arquivo é com `with`:

```python
with open("compras.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("leite\n")
    arquivo.write("ovos\n")
    arquivo.write("pão\n")

print("Salvo!")
```

Saída:

```text
Salvo!
```

Vamos ler essa linha devagar:

- `open("compras.txt", "w", encoding="utf-8")` abre o arquivo para escrever.
- `as arquivo` dá um nome ao arquivo aberto, para você usá-lo dentro do bloco.
- Os `:` e a indentação criam um bloco, igual no `if`, no `for` e no `def`.
- Quando o bloco termina, o `with` **fecha o arquivo para você**. É por isso que usamos `with`: você nunca esquece de fechar.
- `encoding="utf-8"` diz ao Python como guardar letras como `ç`, `ã` e `é`. No Windows, sem isso, letras com acento podem virar símbolos estranhos. Coloque sempre.

### Lendo o arquivo inteiro com `read()`

```python
with open("compras.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("leite\n")
    arquivo.write("ovos\n")

with open("compras.txt", "r", encoding="utf-8") as arquivo:
    conteudo = arquivo.read()

print(conteudo)
```

Saída:

```text
leite
ovos
```

`arquivo.read()` devolve todo o conteúdo como **um único texto**. Repare nos parênteses: `read` é um método (uma função que pertence ao arquivo), e os `()` é que fazem ele rodar.

### Abrir não é ler

Se você imprimir o arquivo aberto, não aparece o texto. Aparece uma descrição do arquivo aberto:

```python
with open("compras.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("leite\n")

with open("compras.txt", "r", encoding="utf-8") as arquivo:
    print(arquivo)
```

Saída:

```text
<_io.TextIOWrapper name='compras.txt' mode='r' encoding='utf-8'>
```

É o Python dizendo: "este é um arquivo aberto chamado `compras.txt`, no modo de leitura". O caderno está aberto em cima da mesa, mas ninguém leu nada ainda. Para pegar o texto, chame `arquivo.read()`.

A mesma coisa acontece se você esquecer os parênteses:

<!-- no-verify -->
```python
with open("compras.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("leite\n")

with open("compras.txt", "r", encoding="utf-8") as arquivo:
    print(arquivo.read)
```

Saída:

```text
<built-in method read of _io.TextIOWrapper object at 0x7f3a2c1b2e80>
```

O número no final muda a cada execução, mas a mensagem é sempre "built-in method read" (método pronto `read`). `arquivo.read` é o **próprio método**; `arquivo.read()` **executa** o método.

### Por que o `"\n"` importa na hora de escrever

`write` escreve exatamente o que você passa. Ele **não** pula linha sozinho:

```python
with open("cores.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("vermelho")
    arquivo.write("verde")
    arquivo.write("azul")

with open("cores.txt", "r", encoding="utf-8") as arquivo:
    print(arquivo.read())
```

Saída:

```text
vermelhoverdeazul
```

As palavras ficaram grudadas. `"\n"` é o caractere de "nova linha". Coloque no final de cada linha:

```python
with open("cores.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("vermelho\n")
    arquivo.write("verde\n")
    arquivo.write("azul\n")

with open("cores.txt", "r", encoding="utf-8") as arquivo:
    print(arquivo.read())
```

Saída:

```text
vermelho
verde
azul
```

### Acrescentar sem apagar: o modo `"a"`

O modo `"w"` começa de uma página em branco toda vez. O modo `"a"` (append, acrescentar) mantém o que já está lá e escreve no final:

```python
with open("diario.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("Segunda: chuva\n")

with open("diario.txt", "a", encoding="utf-8") as arquivo:
    arquivo.write("Terça: sol\n")

with open("diario.txt", "a", encoding="utf-8") as arquivo:
    arquivo.write("Quarta: vento\n")

with open("diario.txt", "r", encoding="utf-8") as arquivo:
    print(arquivo.read())
```

Saída:

```text
Segunda: chuva
Terça: sol
Quarta: vento
```

Agora veja o que o `"w"` faz com o mesmo arquivo:

```python
with open("diario.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("Segunda: chuva\n")
    arquivo.write("Terça: sol\n")

with open("diario.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("Quarta: vento\n")

with open("diario.txt", "r", encoding="utf-8") as arquivo:
    print(arquivo.read())
```

Saída:

```text
Quarta: vento
```

Segunda e terça sumiram. **O `"w"` apaga primeiro e só depois escreve.** Use `"a"` quando quiser uma lista que cresce.

### Lendo linha por linha

Muitas vezes você quer cada linha separada, por exemplo para numerar. Existem três jeitos comuns.

**1. `splitlines()`** transforma o texto numa lista de linhas, sem o `"\n"`:

```python
with open("compras.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("leite\novos\npão\n")

with open("compras.txt", "r", encoding="utf-8") as arquivo:
    linhas = arquivo.read().splitlines()

print(linhas)
```

Saída:

```text
['leite', 'ovos', 'pão']
```

**2. `readlines()`** também devolve uma lista, mas **mantém** o `"\n"` no final de cada linha:

```python
with open("compras.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("leite\novos\npão\n")

with open("compras.txt", "r", encoding="utf-8") as arquivo:
    linhas = arquivo.readlines()

print(linhas)
```

Saída:

```text
['leite\n', 'ovos\n', 'pão\n']
```

**3. Um `for` direto no arquivo** lê uma linha por volta. Cada linha ainda vem com o seu `"\n"`, então use `.strip()` para tirá-lo:

```python
with open("compras.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("leite\novos\npão\n")

with open("compras.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        print("-", linha.strip())
```

Saída:

```text
- leite
- ovos
- pão
```

Se você esquecer o `.strip()`, aparece uma linha em branco depois de cada item, porque o `print` pula a sua própria linha, além da que já vem dentro do texto.

Para quem está começando, `read().splitlines()` costuma ser o mais simples: você ganha uma lista limpa e pode usar tudo o que já sabe sobre listas.

```python
with open("compras.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("leite\novos\npão\n")

with open("compras.txt", "r", encoding="utf-8") as arquivo:
    itens = arquivo.read().splitlines()

for numero, item in enumerate(itens, start=1):
    print(f"{numero}. {item}")

print(f"Total: {len(itens)} itens")
```

Saída:

```text
1. leite
2. ovos
3. pão
Total: 3 itens
```

### Funções que usam arquivos

Colocar o código de arquivos dentro de funções deixa ele reaproveitável. O nome do arquivo vira um **parâmetro**, então a mesma função serve para qualquer arquivo:

```python
def escrever_linha(nome_arquivo, texto):
    with open(nome_arquivo, "a", encoding="utf-8") as arquivo:
        arquivo.write(texto + "\n")


def ler_linhas(nome_arquivo):
    with open(nome_arquivo, "r", encoding="utf-8") as arquivo:
        return arquivo.read().splitlines()


escrever_linha("filmes.txt", "A Viagem de Chihiro")
escrever_linha("filmes.txt", "Central do Brasil")
print(ler_linhas("filmes.txt"))
```

Saída:

```text
['A Viagem de Chihiro', 'Central do Brasil']
```

### Quando o arquivo não existe

O modo `"r"` precisa que o arquivo exista. Se ele não existir, o Python para com `FileNotFoundError` (erro de arquivo não encontrado):

<!-- error -->
```python
with open("receitas.txt", "r", encoding="utf-8") as arquivo:
    print(arquivo.read())
```

```text
FileNotFoundError: [Errno 2] No such file or directory: 'receitas.txt'
```

A mensagem, em português: "não existe esse arquivo ou pasta: 'receitas.txt'". Os modos `"w"` e `"a"` nunca têm esse problema, porque **criam** o arquivo se ele não existir. Um truque simples: se você vai ler um arquivo que talvez ainda não exista, escreva nele no modo `"a"` antes (mesmo um texto vazio). Isso cria o arquivo sem apagar nada:

```python
with open("receitas.txt", "a", encoding="utf-8") as arquivo:
    arquivo.write("")

with open("receitas.txt", "r", encoding="utf-8") as arquivo:
    print(repr(arquivo.read()))
```

Saída:

```text
''
```

`repr` mostra o texto com as aspas, para você ver que ele está vazio. (No módulo 07 você vai aprender um jeito mais limpo de lidar com erros, com `try` e `except`.)

### Onde está o arquivo? Caminhos relativos

Quando você escreve `open("compras.txt", ...)`, o Python procura o arquivo na **pasta onde o terminal está** quando você roda o programa, e não necessariamente na pasta onde o `.py` está salvo.

<!-- no-verify -->
```powershell
PS C:\Users\voce\Projetos> python listas\compras.py
```

Aqui o terminal está em `Projetos`, então `compras.txt` é criado em `Projetos`, e não em `Projetos\listas`. Para as coisas ficarem previsíveis, sempre entre na pasta do programa com `cd` primeiro, e só então rode:

```powershell
PS C:\Users\voce\Projetos> cd listas
PS C:\Users\voce\Projetos\listas> python compras.py
```

Use `pwd` para conferir onde você está e `ls` para ver se o arquivo foi criado onde você esperava.

## Erros comuns

### Esquecer os parênteses do `read`

<!-- no-verify -->
```python
with open("compras.txt", "r", encoding="utf-8") as arquivo:
    conteudo = arquivo.read
print(conteudo)
```

```text
<built-in method read of _io.TextIOWrapper object at 0x7f3a2c1b2e80>
```

Não dá erro, mas também não aparece texto nenhum. `arquivo.read` é o método; `arquivo.read()` executa o método e devolve o conteúdo. **Correção:** `conteudo = arquivo.read()`.

### Usar `"w"` quando você queria `"a"`

Toda vez que o programa roda, o conteúdo antigo some e só fica a última linha. Não aparece mensagem de erro nenhuma, o que torna esse erro traiçoeiro. **Correção:** se você está acrescentando numa lista que deve crescer, use `"a"`.

### Linhas grudadas

<!-- no-verify -->
```python
arquivo.write(nota)
```

Todas as notas ficam na mesma linha: `comprar leiteligar para a avópagar o aluguel`. **Correção:** `arquivo.write(nota + "\n")`.

### Ler um arquivo que não existe

<!-- error -->
```python
with open("notas.txt", "r", encoding="utf-8") as arquivo:
    print(arquivo.read())
```

```text
FileNotFoundError: [Errno 2] No such file or directory: 'notas.txt'
```

Ou o arquivo nunca foi criado, ou o nome está escrito diferente (`Notas.txt`, `notas.text`), ou o terminal está em outra pasta. **Correção:** confira com `ls` e `pwd`. Se o arquivo deve ser criado no primeiro uso, abra com `"a"` antes de ler.

### Usar o arquivo fora do bloco `with`

<!-- error -->
```python
with open("compras.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("leite\n")

arquivo.write("ovos\n")
```

```text
ValueError: I/O operation on closed file.
```

A mensagem quer dizer "operação de leitura ou escrita num arquivo fechado". Quando o bloco `with` termina, o arquivo é fechado. A variável `arquivo` ainda existe, mas o caderno já voltou para a gaveta. **Correção:** indente a linha para ela ficar dentro do bloco, ou abra o arquivo de novo.

### Escrever um número

<!-- error -->
```python
with open("pontos.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write(42)
```

```text
TypeError: write() argument must be str, not int
```

Em português: "o argumento de write() precisa ser texto (str), não número inteiro (int)". `write` só aceita textos. **Correção:** `arquivo.write(str(42) + "\n")` ou `arquivo.write(f"{42}\n")`.

## Exercícios

### Preveja a saída

Leia o código, anote o que você acha que vai aparecer e só depois confira.

#### Exercício 1: Escrever e depois ler

```python
with open("bichos.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("gato\n")
    arquivo.write("cachorro\n")

with open("bichos.txt", "r", encoding="utf-8") as arquivo:
    print(arquivo.read())
```

<details>
<summary>Ver resposta</summary>

Saída:

```text
gato
cachorro
```

O modo `"w"` criou o arquivo com duas linhas, e `read()` devolveu tudo.

</details>

#### Exercício 2: Escrever duas vezes

```python
with open("bichos.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("gato\n")

with open("bichos.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("peixe\n")

with open("bichos.txt", "r", encoding="utf-8") as arquivo:
    print(arquivo.read())
```

<details>
<summary>Ver resposta</summary>

Saída:

```text
peixe
```

O segundo `"w"` apagou o arquivo antes de escrever. O gato sumiu.

</details>

#### Exercício 3: Acrescentar

```python
with open("bichos.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("gato\n")

with open("bichos.txt", "a", encoding="utf-8") as arquivo:
    arquivo.write("peixe\n")

with open("bichos.txt", "r", encoding="utf-8") as arquivo:
    linhas = arquivo.read().splitlines()

print(len(linhas))
print(linhas[-1])
```

<details>
<summary>Ver resposta</summary>

Saída:

```text
2
peixe
```

O `"a"` manteve `gato` e acrescentou `peixe`. A lista tem 2 linhas, e `linhas[-1]` é a última.

</details>

#### Exercício 4: Sem quebra de linha

```python
with open("palavra.txt", "w", encoding="utf-8") as arquivo:
    for letra in ["s", "o", "l"]:
        arquivo.write(letra)

with open("palavra.txt", "r", encoding="utf-8") as arquivo:
    print(arquivo.read())
```

<details>
<summary>Ver resposta</summary>

Saída:

```text
sol
```

Sem `"\n"`, as letras são escritas uma depois da outra, na mesma linha.

</details>

### Conserte o erro

#### Exercício 5: A lista que nunca cresce

Este programa deveria guardar uma lista de livros, acrescentando um a cada vez que roda. Mas ele sempre termina só com o último livro. Conserte.

<!-- no-verify -->
```python
def adicionar_livro(titulo):
    with open("livros.txt", "w", encoding="utf-8") as arquivo:
        arquivo.write(titulo + "\n")
```

<details>
<summary>Dica</summary>

Olhe o modo. Qual modo apaga, e qual acrescenta?

</details>

<details>
<summary>Ver resposta</summary>

```python
def adicionar_livro(titulo):
    with open("livros.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(titulo + "\n")


adicionar_livro("Dom Casmurro")
adicionar_livro("O Hobbit")

with open("livros.txt", "r", encoding="utf-8") as arquivo:
    print(arquivo.read())
```

Saída:

```text
Dom Casmurro
O Hobbit
```

O modo `"w"` apaga o arquivo toda vez. O modo `"a"` escreve no final.

</details>

#### Exercício 6: Linhas em branco por todo lado

Este programa imprime uma linha em branco depois de cada item. Conserte para a lista aparecer sem buracos.

<!-- no-verify -->
```python
with open("compras.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("arroz\nfeijão\n")

with open("compras.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        print(linha)
```

<details>
<summary>Dica</summary>

Cada linha lida do arquivo ainda vem com o seu `"\n"`. E o `print` acrescenta mais um.

</details>

<details>
<summary>Ver resposta</summary>

```python
with open("compras.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("arroz\nfeijão\n")

with open("compras.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        print(linha.strip())
```

Saída:

```text
arroz
feijão
```

`.strip()` tira o `"\n"` (e espaços) das pontas da linha.

</details>

#### Exercício 7: O texto que nunca aparece

Este programa deveria mostrar o conteúdo do arquivo, mas mostra uma coisa estranha. Conserte.

<!-- no-verify -->
```python
with open("saudacao.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("Bom dia!\n")

with open("saudacao.txt", "r", encoding="utf-8") as arquivo:
    print(arquivo)
```

<details>
<summary>Ver resposta</summary>

```python
with open("saudacao.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("Bom dia!\n")

with open("saudacao.txt", "r", encoding="utf-8") as arquivo:
    print(arquivo.read())
```

Saída:

```text
Bom dia!
```

`arquivo` é o arquivo aberto, não o texto dele. `arquivo.read()` pega o texto.

</details>

### Escreva você

#### Exercício 8: Suas comidas favoritas

Escreva um programa que salve três comidas favoritas em `comidas.txt` (uma por linha), depois leia o arquivo e mostre as comidas numeradas a partir de 1.

<details>
<summary>Dica</summary>

Escreva com `"w"` e `"\n"`. Leia com `read().splitlines()`. Use `enumerate(..., start=1)`.

</details>

<details>
<summary>Ver resposta</summary>

```python
with open("comidas.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("feijoada\n")
    arquivo.write("lasanha\n")
    arquivo.write("açaí\n")

with open("comidas.txt", "r", encoding="utf-8") as arquivo:
    comidas = arquivo.read().splitlines()

for numero, comida in enumerate(comidas, start=1):
    print(f"{numero}. {comida}")
```

Saída:

```text
1. feijoada
2. lasanha
3. açaí
```

</details>

#### Exercício 9: Salvar uma lista inteira

Você guarda uma lista dos esmaltes do seu ateliê de cerâmica. Escreva uma função `salvar_lista(nome_arquivo, itens)` que escreva cada item da lista numa linha. Depois leia o arquivo e mostre quantas linhas ele tem.

<!-- no-verify -->
```python
esmaltes = ["celadon", "tenmoku", "shino", "cinza"]
```

<details>
<summary>Dica</summary>

Abra o arquivo uma vez só e use um `for` **dentro** do bloco `with` para escrever cada item.

</details>

<details>
<summary>Ver resposta</summary>

```python
def salvar_lista(nome_arquivo, itens):
    with open(nome_arquivo, "w", encoding="utf-8") as arquivo:
        for item in itens:
            arquivo.write(item + "\n")


esmaltes = ["celadon", "tenmoku", "shino", "cinza"]
salvar_lista("esmaltes.txt", esmaltes)

with open("esmaltes.txt", "r", encoding="utf-8") as arquivo:
    linhas = arquivo.read().splitlines()

print(f"O arquivo tem {len(linhas)} linhas.")
```

Saída:

```text
O arquivo tem 4 linhas.
```

</details>

#### Exercício 10: Contar as linhas que combinam

Escreva uma função `contar_linhas_com(nome_arquivo, palavra)` que devolva quantas linhas do arquivo contêm `palavra`. Teste com o arquivo abaixo.

<!-- no-verify -->
```python
with open("tarefas.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("comprar leite\n")
    arquivo.write("ligar para o banco\n")
    arquivo.write("comprar selos\n")
    arquivo.write("regar as plantas\n")
```

<details>
<summary>Dica</summary>

Leia as linhas para uma lista, comece um contador em 0 e use `if palavra in linha:` dentro de um `for`.

</details>

<details>
<summary>Ver resposta</summary>

```python
def contar_linhas_com(nome_arquivo, palavra):
    with open(nome_arquivo, "r", encoding="utf-8") as arquivo:
        linhas = arquivo.read().splitlines()
    contador = 0
    for linha in linhas:
        if palavra in linha:
            contador = contador + 1
    return contador


with open("tarefas.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("comprar leite\n")
    arquivo.write("ligar para o banco\n")
    arquivo.write("comprar selos\n")
    arquivo.write("regar as plantas\n")

print(contar_linhas_com("tarefas.txt", "comprar"))
print(contar_linhas_com("tarefas.txt", "plantas"))
```

Saída:

```text
2
1
```

</details>

## Revisão

#### Revisão 1: f-strings (módulo 01)

O que isto mostra?

```python
item = "café"
preco = 12.5
print(f"Um {item} custa R$ {preco}")
```

<details>
<summary>Ver resposta</summary>

Saída:

```text
Um café custa R$ 12.5
```

Dentro das `{}`, a f-string coloca o valor de cada variável.

</details>

#### Revisão 2: return ou print (módulo 03)

O que isto mostra? Preste atenção no que a função **devolve**.

```python
def dobro(numero):
    print("Calculando...")
    return numero * 2


resultado = dobro(4)
print(resultado + 1)
```

<details>
<summary>Ver resposta</summary>

Saída:

```text
Calculando...
9
```

O `print` dentro da função mostra uma mensagem. O `return` devolve `8`, que fica guardado em `resultado`. Depois, `8 + 1` dá `9`.

</details>

#### Revisão 3: listas e for (módulo 02)

Escreva um laço que mostre só os itens desta lista que têm mais de 4 letras.

<!-- no-verify -->
```python
frutas = ["kiwi", "manga", "figo", "banana"]
```

<details>
<summary>Ver resposta</summary>

```python
frutas = ["kiwi", "manga", "figo", "banana"]
for fruta in frutas:
    if len(fruta) > 4:
        print(fruta)
```

Saída:

```text
manga
banana
```

</details>

## Resumo

- Um nome de arquivo é só um texto. `open(nome, modo, encoding="utf-8")` é o que de fato abre o arquivo.
- Use `with open(...) as arquivo:` para o arquivo ser fechado sozinho quando o bloco terminar.
- `"r"` lê, `"w"` apaga e escreve, `"a"` escreve no final. Na dúvida, `"a"` é o que nunca perde dados.
- `write` não pula linha: coloque o `"\n"` por conta própria. `arquivo.read().splitlines()` dá uma lista limpa de linhas.
- Abrir não é ler: `print(arquivo)` mostra o arquivo aberto, `print(arquivo.read())` mostra o texto dele.

## Se você travar

- **`FileNotFoundError`**: o arquivo não está onde o Python está procurando. Rode `pwd` e `ls` no terminal: o arquivo está lá, com exatamente esse nome? Releia [Onde está o arquivo? Caminhos relativos](#onde-está-o-arquivo-caminhos-relativos).
- **A sua lista guarda só o último item**: você abriu com `"w"`, que apaga. Use `"a"`.
- **Aparece `<_io.TextIOWrapper ...>` ou `<built-in method read ...>`**: você imprimiu o arquivo aberto ou esqueceu os `()` do `read()`. Releia [Abrir não é ler](#abrir-não-é-ler).
- Ainda sem saída? Siga os passos de [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Você pode seguir para a próxima aula se consegue, sem olhar:

- [ ] Escrever um bloco `with open(...)` que acrescenta uma linha num arquivo, com `"\n"` no final
- [ ] Dizer o que fazem `"r"`, `"w"` e `"a"`, e qual deles apaga
- [ ] Ler um arquivo para uma lista de linhas e mostrar as linhas numeradas a partir de 1

<!-- nav:start -->

---

[← Anterior: 04 · Arquivos](README.md) · [Índice](../README.md) · [Próxima: Projeto: Notas Rápidas →](02-projeto-caderno.md)

<!-- nav:end -->
