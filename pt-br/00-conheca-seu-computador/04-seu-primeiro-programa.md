# Seu primeiro programa

> **Em uma frase:** você escreve instruções num arquivo `.py`, salva, e pede ao Python para executá-lo pelo terminal; o Python lê o arquivo uma linha de cada vez, de cima para baixo.

**Tempo:** cerca de 40 minutos · **Você precisa de:** [Instalando o Python e um editor](03-instalando-python-e-um-editor.md) · **Ao final você vai saber:** criar, salvar e rodar um arquivo Python, usar o modo interativo para testes rápidos, escrever comentários e ler uma mensagem de erro simples

## Por que importa

Antes de aprender *o que* escrever, você precisa saber *onde* escrever, como rodar e o que fazer quando o Python reclama. Essas três coisas acontecem em todos os exercícios do curso, então vale a pena se acostumar com elas agora.

## Analogia

Pense numa receita e numa cozinheira.

- A **receita** é o seu arquivo `.py`: uma lista de instruções escritas numa língua que a cozinheira entende.
- A **cozinheira** é o **interpretador** do Python: um programa que lê a receita linha por linha e faz o que ela diz.

Escrever uma receita não põe o jantar na mesa. Alguém precisa ler e cozinhar. Do mesmo jeito, **escrever código não executa o código**. Você precisa pedir ao Python para ler o arquivo.

E se a receita diz "adicione 2 xícaras de açcuar", a cozinheira para e diz "não sei o que é açcuar". Isso é uma **mensagem de erro**. Não é uma bronca, é a cozinheira dizendo exatamente onde ela se confundiu.

## A ideia, passo a passo

### Python é uma linguagem e um programa

A palavra "Python" quer dizer duas coisas:

- Uma **linguagem de programação**: um conjunto de palavras e regras para escrever instruções.
- Um **programa** instalado no seu computador, chamado **interpretador**, que lê essas instruções e as executa.

Quando você digita `python` no terminal, está iniciando o interpretador.

### Crie seu primeiro arquivo

1. Abra sua pasta `Projetos` no editor (**File → Open Folder**).
2. No painel Explorer, à esquerda, passe o mouse sobre o nome da pasta e clique no ícone **New File** (Novo Arquivo, uma folha com `+`). Ou use **File → New File**.
3. Dê o nome `ola.py` e aperte Enter.
4. Digite esta linha no arquivo:

```python
print("Olá, mundo!")
```

Saída:

```text
Olá, mundo!
```

`print` é uma instrução que mostra alguma coisa na tela. O texto vai entre parênteses e entre aspas.

O `.py` no final do nome é a **extensão** (você viu isso em [Arquivos e pastas](01-arquivos-e-pastas.md)). Ela diz ao computador e ao editor que esse é um arquivo Python.

### Salve, depois rode

O que você digita no editor muda o arquivo **só na memória do editor** até você salvar. Uma bolinha branca na aba, ao lado do nome do arquivo, quer dizer "há mudanças não salvas".

1. Salve com **Ctrl + S** (Cmd + S no macOS). A bolinha branca some.
2. Abra o terminal embutido (**Ctrl + '**). Ele começa na pasta que você abriu.
3. Rode o arquivo digitando `python` seguido do nome do arquivo:

```powershell
PS C:\Users\ana\Projetos> python ola.py
Olá, mundo!
```

No macOS e no Linux, digite `python3 ola.py`.

Parabéns: esse é o seu primeiro programa. Se você esquecer de salvar, o Python roda a versão **antiga** do arquivo, e você vai ficar se perguntando por que sua mudança "não funcionou".

> Mais adiante, no módulo 07, você vai conhecer uma ferramenta chamada **uv** e rodar arquivos com `uv run ola.py`. A ideia é exatamente a mesma.

### De cima para baixo, uma linha de cada vez

O Python lê o arquivo da primeira linha até a última, em ordem.

```python
print("Amasse o barro")
print("Modele a tigela")
print("Leve ao forno")
```

Saída:

```text
Amasse o barro
Modele a tigela
Leve ao forno
```

Mude a ordem das linhas, e a ordem da saída muda junto.

### O modo interativo (REPL)

Se você digita `python` **sem** o nome de um arquivo, o Python abre o **modo interativo**, também chamado de **REPL** (do inglês *Read, Evaluate, Print, Loop*: ler, avaliar, mostrar, repetir). Ele lê uma linha, executa, mostra o resultado e espera a próxima.

```console
PS C:\Users\ana> python
Python 3.15.0 ... on win32
Type "help", "copyright", "credits" or "license" for more information.
>>> 2 + 3
5
>>> print("Oi")
Oi
>>> exit()
PS C:\Users\ana>
```

O `>>>` é o prompt do próprio Python. Quer dizer "digite uma linha de Python".

| | REPL (`python`) | Arquivo (`python ola.py`) |
|---|---|---|
| Bom para | Experimentos rápidos, testar uma coisa | Programas de verdade |
| O código fica salvo? | Não, some quando você sai | Sim, fica no arquivo |
| Como sair | `exit()` | Termina sozinho |

Neste curso você vai escrever principalmente **arquivos**. Use o REPL como rascunho.

### Sintaxe: a gramática do Python

**Sintaxe** é o conjunto de regras sobre como o código deve ser escrito: onde vão os parênteses, onde vão as aspas, quais palavras são especiais. O Python é rigoroso com isso. Uma aspa ou um parêntese faltando faz o Python nem conseguir começar a rodar o arquivo.

```python
print("Café")
print("Chá")
```

Saída:

```text
Café
Chá
```

Todo `(` que abre precisa de um `)` que fecha. Toda `"` que abre precisa de uma `"` que fecha.

### Comentários: anotações para gente

Uma linha que começa com `#` é um **comentário**. O Python ignora completamente. Comentários são anotações para você e para quem mais for ler o código.

```python
# Este programa cumprimenta quem está usando
print("Bom dia!")  # um comentário também pode ficar no fim da linha
```

Saída:

```text
Bom dia!
```

As cores que o editor usa nos comentários só servem para ajudar na leitura. Elas não mudam o que o código faz.

### Lendo uma mensagem de erro

Quando algo está errado, o Python para e mostra um erro. A mensagem é sempre em inglês, parece assustadora, mas segue um padrão:

```text
Traceback (most recent call last):
  File "C:\Users\ana\Projetos\ola.py", line 2, in <module>
    pritn("Olá")
    ^^^^^
NameError: name 'pritn' is not defined. Did you mean: 'print'?
```

Leia **de baixo para cima**:

1. **Última linha:** o tipo de erro (`NameError`) e uma descrição. O Python até sugere a correção: "Did you mean: 'print'?" ("Você quis dizer 'print'?").
2. **Logo acima:** a linha de código que causou o problema, com `^^^^^` apontando o lugar exato.
3. **Acima disso:** o nome do arquivo e o **número da linha** (`line 2`, linha 2).

Erros são informação, não fracasso. Toda pessoa que programa vê dezenas deles por dia. A aula 6, [Quando você travar](06-quando-voce-travar.md), vai mais fundo.

## Erros comuns

### Esquecer de fechar as aspas

<!-- error -->
```python
print("Olá)
```

```text
SyntaxError: unterminated string literal (detected at line 1)
```

**Por quê:** o texto começou com `"` mas nunca terminou, então o Python não sabe onde o texto acaba. A mensagem quer dizer "texto não terminado".

**Como resolver:** feche as aspas.

```python
print("Olá")
```

```text
Olá
```

### Esquecer de fechar o parêntese

<!-- error -->
```python
print("Olá"
```

```text
SyntaxError: '(' was never closed
```

**Por quê:** todo `(` precisa de um `)` correspondente. A mensagem quer dizer "o '(' nunca foi fechado".

**Como resolver:** `print("Olá")`.

### Um erro de digitação num nome

<!-- error -->
```python
pritn("Olá")
```

```text
NameError: name 'pritn' is not defined. Did you mean: 'print'?
```

**Por quê:** o Python só conhece as palavras que conhece. `pritn` não quer dizer nada para ele ("name 'pritn' is not defined": o nome 'pritn' não está definido).

**Como resolver:** leia a sugestão da última linha e escreva `print`.

### Letra maiúscula

<!-- error -->
```python
Print("Olá")
```

```text
NameError: name 'Print' is not defined. Did you mean: 'print'?
```

**Por quê:** o Python diferencia **maiúsculas de minúsculas**: `Print` e `print` são nomes diferentes.

**Como resolver:** use minúsculas, `print`.

### Rodar um arquivo da pasta errada

```powershell
PS C:\Users\ana> python ola.py
python: can't open file 'C:\\Users\\ana\\ola.py': [Errno 2] No such file or directory
```

**Por quê:** você está em `C:\Users\ana`, mas o arquivo está em `C:\Users\ana\Projetos`. O Python procura o arquivo na pasta em que o terminal está ("No such file or directory": não existe esse arquivo ou pasta).

**Como resolver:** vá antes para a pasta certa (`cd Projetos`) e depois rode `python ola.py`.

### Digitar `python` sozinho e ficar preso

```console
PS C:\Users\ana\Projetos> python
Python 3.15.0 ...
>>>
```

**Por quê:** sem o nome de um arquivo, o Python abre o REPL. O seu arquivo não rodou.

**Como resolver:** digite `exit()` e aperte Enter para sair, depois rode `python ola.py`.

### Rodar antes de salvar

Você troca `print("Olá")` por `print("Tchau")`, roda o arquivo e continua vendo `Olá`.

**Por quê:** a mudança não foi salva. Procure a bolinha branca na aba do editor.

**Como resolver:** Ctrl + S, e rode de novo.

## Exercícios

### Preveja o resultado

#### Exercício 1: A ordem importa

O que isto mostra?

```python
print("Almoço")
print("Café da manhã")
print("Jantar")
```

<details>
<summary>Ver resposta</summary>

```text
Almoço
Café da manhã
Jantar
```

O Python executa as linhas na ordem em que foram escritas, não na ordem que faz sentido para nós.

</details>

#### Exercício 2: Comentários

O que isto mostra?

```python
# print("um")
print("dois")
# print("três")
print("quatro")
```

<details>
<summary>Ver resposta</summary>

```text
dois
quatro
```

Linhas que começam com `#` são comentários, então o Python pula.

</details>

#### Exercício 3: Lendo um erro

Olhe este erro:

```text
Traceback (most recent call last):
  File "C:\Users\ana\Projetos\mercado.py", line 4, in <module>
    prnt("Leite")
    ^^^^
NameError: name 'prnt' is not defined. Did you mean: 'print'?
```

Em que arquivo está o problema, em que linha, e como resolver?

<details>
<summary>Ver resposta</summary>

- Arquivo: `mercado.py`
- Linha: 4
- Correção: trocar `prnt` por `print`.

Lendo de baixo para cima, você tem tudo o que precisa.

</details>

### Conserte o erro

#### Exercício 4: Três probleminhas

Este arquivo tem três erros, um por linha. Conserte.

<!-- no-verify -->
```python
print("Maçãs)
Print("Bananas")
print("Cerejas"
```

<details>
<summary>Ver resposta</summary>

```python
print("Maçãs")
print("Bananas")
print("Cerejas")
```

Saída:

```text
Maçãs
Bananas
Cerejas
```

Faltava fechar as aspas na linha 1, a linha 2 tinha um `P` maiúsculo, e faltava fechar o parêntese na linha 3. O Python para no **primeiro** erro que encontra, então você veria esses erros um de cada vez.

</details>

### Escreva você

#### Exercício 5: Sobre mim

Crie um arquivo chamado `sobre_mim.py` que mostre três linhas: seu nome, sua cidade e sua comida favorita. Coloque um comentário no topo explicando o que o programa faz. Depois rode pelo terminal.

<details>
<summary>Ver resposta</summary>

```python
# Mostra uma pequena apresentação sobre mim
print("Meu nome é Ana")
print("Moro em Florianópolis")
print("Amo pão de queijo")
```

Saída:

```text
Meu nome é Ana
Moro em Florianópolis
Amo pão de queijo
```

Para rodar: salve com Ctrl + S, confira que o terminal está na pasta do arquivo e digite `python sobre_mim.py`.

</details>

#### Exercício 6: REPL ou arquivo

1. Abra o REPL (digite `python` sozinho) e calcule `7 * 6`. Depois saia do REPL.
2. Crie um arquivo `multiplicar.py` com `print(7 * 6)` e rode.

Qual a diferença entre o que você precisou digitar em cada caso?

<details>
<summary>Ver resposta</summary>

No REPL:

```console
>>> 7 * 6
42
>>> exit()
```

No arquivo:

```python
print(7 * 6)
```

```text
42
```

O REPL mostra sozinho o resultado de uma conta. Num arquivo, nada aparece se você não usar `print`. Além disso, o código do REPL some depois do `exit()`, e o arquivo continua salvo.

</details>

## Revisão

#### Revisão 1: Pelo terminal

Você está em `C:\Users\ana` e o seu arquivo `ola.py` está em `C:\Users\ana\Projetos`. Escreva os dois comandos para rodá-lo.

<details>
<summary>Ver resposta</summary>

```powershell
cd Projetos
python ola.py
```

Veja [O terminal](02-o-terminal.md) se isso foi difícil.

</details>

#### Revisão 2: Não reconhecido

Você digita `python ola.py` e o terminal diz `O termo 'python' não é reconhecido`. O problema está no seu arquivo?

<details>
<summary>Ver resposta</summary>

Não. O terminal não consegue encontrar o próprio programa Python. O problema é o **PATH**. O seu arquivo nem chegou a ser aberto. Veja [Instalando o Python e um editor](03-instalando-python-e-um-editor.md).

</details>

## Resumo

- Python é uma **linguagem** e também um **programa** (o interpretador) que executa arquivos `.py`.
- **Escrever não é executar.** Salve com Ctrl + S e rode com `python arquivo.py` a partir da pasta do arquivo.
- O Python lê o arquivo **de cima para baixo**, uma linha de cada vez.
- `python` sozinho abre o **REPL** (`>>>`), bom para experimentos rápidos. Saia com `exit()`.
- Leia os erros **de baixo para cima**: tipo do erro, linha de código, número da linha.

## Se você travar

- **"can't open file ... No such file or directory":** o terminal está numa pasta diferente da do seu arquivo. Rode `pwd` e `ls`, depois `cd` para a pasta certa.
- **Sua mudança "não funciona":** procure a bolinha branca na aba. Salve e rode de novo.
- **`SyntaxError`:** procure uma `"` ou um `)` faltando na linha que o Python aponta, ou na linha logo antes.
- Para um método geral, veja [Quando você travar](06-quando-voce-travar.md).

## Checkpoint

Você está pronto para a próxima aula se consegue:

- [ ] Criar um arquivo `.py` novo no editor, salvar e rodar pelo terminal embutido.
- [ ] Explicar por que uma mudança pode não aparecer quando você roda o arquivo.
- [ ] Apontar o tipo do erro e o número da linha numa mensagem de erro.

<!-- nav:start -->

---

[← Anterior: Instalando o Python e um editor](03-instalando-python-e-um-editor.md) · [Índice](../README.md) · [Próxima: Bons hábitos →](05-bons-habitos.md)

<!-- nav:end -->
