# Quando você travar

> **Em uma frase:** travar faz parte de programar, e um método simples (ler o erro, olhar por dentro, explicar, pesquisar, perguntar do jeito certo, descansar) destrava você sem ninguém do lado.

**Tempo:** cerca de 30 minutos · **Você precisa de:** [Bons hábitos](05-bons-habitos.md) · **Ao final você vai saber:** ler uma mensagem de erro de baixo para cima, reconhecer os seis erros mais comuns de quem está começando e usar pesquisa e IA para entender um problema sem receber a resposta pronta

## Por que importa

Estudando sozinho, não tem ninguém olhando por cima do seu ombro quando algo quebra. E tudo bem: quem programa profissionalmente também passa boa parte do dia travado. O que faz alguém ser bom não é nunca travar, é ter um **método** para destravar. Esta aula dá esse método para você. Todas as aulas do curso apontam para cá.

## Analogia

Quando uma peça racha no forno, quem trabalha com cerâmica não desiste do ofício. Olha a rachadura: onde ela está, que formato tem. Uma rachadura na base diz uma coisa (espessura desigual), uma na borda diz outra (secou rápido demais). A rachadura é informação.

Uma mensagem de erro é a rachadura do seu código. Ela diz onde e, muitas vezes, por quê.

## A ideia, passo a passo

### O método, em seis passos

Quando algo não funcionar, siga estes passos em ordem. A maioria dos problemas se resolve no passo 1 ou 2.

1. **Leia o erro, de baixo para cima.**
2. **Olhe por dentro:** use `print` para ver o que o código está fazendo de verdade.
3. **Explique em voz alta**, linha por linha (o patinho de borracha).
4. **Pesquise** a mensagem de erro exata.
5. **Peça para uma IA explicar**, não para consertar.
6. **Faça uma pausa** e depois volte.

### Passo 1: Leia o erro de baixo para cima

Uma mensagem de erro do Python se chama **traceback** ("rastro", em inglês). Ela vem sempre em inglês e tem sempre o mesmo formato:

```text
Traceback (most recent call last):
  File "C:\Users\ana\Projetos\loja.py", line 3, in <module>
    print("Total: " + 3)
          ~~~~~~~~~~^~~
TypeError: can only concatenate str (not "int") to str
```

Leia **de baixo para cima**:

1. **A última linha** é a mais importante: o **tipo** de erro (`TypeError`) e uma **descrição**.
2. **Logo acima:** a linha de código que falhou, muitas vezes com marcas `^` ou `~` apontando o lugar exato.
3. **Acima disso:** o **arquivo** e o **número da linha** (`line 3`, linha 3).

Depois vá até essa linha no editor. O problema está nela ou, às vezes, na linha logo antes.

Não se assuste com tracebacks compridos. Você vai ver alguns nos próximos módulos, com muitas linhas. A regra é a mesma: primeiro a última linha, depois o número da linha que aponta para o **seu** arquivo.

Como as mensagens vêm em inglês, vale ter um tradutor à mão no começo. Com o tempo, você vai reconhecer as mais comuns de cara.

### Os seis erros mais comuns

Você vai encontrar estes de novo e de novo. Alguns usam coisas que você só aprende nos próximos módulos: leia agora e volte a esta página quando encontrar cada um de verdade.

#### SyntaxError: o Python não entende o que você escreveu

<!-- error -->
```python
print("Olá)
```

```text
SyntaxError: unterminated string literal (detected at line 1)
```

Algo quebra a gramática do Python: falta uma aspa, um parêntese ou dois-pontos. **Procure:** o que está faltando nessa linha, ou na linha anterior.

#### NameError: o Python não conhece esse nome

<!-- error -->
```python
pritn("Olá")
```

```text
NameError: name 'pritn' is not defined. Did you mean: 'print'?
```

Um erro de digitação, uma letra maiúscula onde não devia, ou um nome usado antes de ser criado. **Procure:** a grafia. O Python muitas vezes sugere o nome certo ("Did you mean": você quis dizer).

#### IndentationError: os espaços no começo da linha estão errados

<!-- error -->
```python
    print("Oi")
```

```text
IndentationError: unexpected indent
```

No Python, os espaços no começo da linha (a **indentação**) têm significado, como você vai ver no módulo 02. Aqui uma linha começa com espaços sem motivo ("unexpected indent": recuo inesperado). **Procure:** linhas que não estão alinhadas com as vizinhas.

#### TypeError: misturar coisas que não combinam

<!-- error -->
```python
print("Xícaras: " + 3)
```

```text
TypeError: can only concatenate str (not "int") to str
```

Você tentou juntar dois tipos de valor que não se juntam, aqui um texto e um número ("só dá para concatenar str, não int, com str"). Você vai aprender sobre os tipos de valores no módulo 01. **Procure:** que tipo de valor é cada parte.

#### ValueError: tipo certo, valor errado

<!-- error -->
```python
int("dez")
```

```text
ValueError: invalid literal for int() with base 10: 'dez'
```

O `int` transforma texto em número, mas só texto feito de algarismos, como `"10"`. `"dez"` é texto, mas não é um número que o Python saiba ler. **Procure:** o valor que de fato chegou. Mostre ele com `print`.

#### FileNotFoundError: o arquivo não está onde o Python procurou

<!-- error -->
```python
open("esmaltes.txt")
```

```text
FileNotFoundError: [Errno 2] No such file or directory: 'esmaltes.txt'
```

Você vai abrir arquivos no módulo 04. Este erro quer dizer que o Python procurou o arquivo na pasta em que o terminal está, e ele não estava lá. **Procure:** um erro de digitação no nome, ou o terminal numa pasta diferente (`pwd`).

### Passo 2: Olhe por dentro com `print`

Muitas vezes não aparece erro nenhum, mas o resultado está errado. Aí você precisa ver o que o código está fazendo de verdade. A ferramenta mais simples: acrescentar linhas com `print` para mostrar os valores pelo caminho.

```python
preco = 12
quantidade = 3
print("preco é", preco)
print("quantidade é", quantidade)
print("total é", preco * quantidade)
```

Saída:

```text
preco é 12
quantidade é 3
total é 36
```

Quando uma dessas linhas mostra algo que você não esperava, você achou onde o problema começa. Depois, apague os prints extras.

### Passo 3: O patinho de borracha

Quem programa tem um truque famoso: explicar o código, linha por linha, em voz alta, para um patinho de borracha (ou uma planta, ou uma caneca). "Esta linha cria o preço. Esta linha... espera, esta linha usa o nome errado."

Parece bobo, mas funciona. Explicar obriga você a ler o que está **realmente** escrito, não o que você **acha** que escreveu.

### Passo 4: Pesquise o erro exato

Copie a **última linha** do erro e cole num buscador, junto com a palavra "python":

```text
python TypeError: can only concatenate str (not "int") to str
```

Tire as partes que são só suas (nomes dos seus arquivos, das suas variáveis). Alguém já teve esse mesmo erro antes de você, com certeza. Muitas respostas estão em inglês, e um tradutor resolve. Procure respostas que **expliquem** por que acontece, não só código para copiar.

### Passo 5: Peça para uma IA explicar, não para consertar

Assistentes de IA (como o Claude ou o ChatGPT) são ótimos tutores, se você usar como tutores. Se você pede "conserta meu código", recebe código funcionando e não aprende nada. Peça para **explicar**.

Boas perguntas:

```text
Estou aprendendo Python e sou iniciante. Apareceu este erro:
TypeError: can only concatenate str (not "int") to str
Explique o que ele quer dizer com palavras simples. Não conserte meu código, quero consertar sozinha.
```

```text
Este é o meu código e o que eu esperava que ele mostrasse. Ele mostra outra coisa.
Me dê uma dica de onde olhar, mas não a resposta.
```

```text
Acabei de aprender sobre o terminal. Me faça 3 perguntas para ver se eu entendi.
```

Sempre diga que é iniciante, cole o erro exato e diga o que você esperava. E lembre: a IA pode errar. Se uma explicação não fizer sentido, pergunte de outro jeito, ou confira com a aula.

### Passo 6: Faça uma pausa

Se você está travado há mais de 20 ou 30 minutos, pare. Caminhe, beba água, faça outra coisa. O cérebro continua trabalhando no problema em segundo plano, e muitas vezes a resposta aparece assim que você senta de novo. Isso não é desistir, faz parte do método.

## Erros comuns

### Ler só a primeira linha do traceback

A primeira linha é sempre `Traceback (most recent call last):`. Ela não diz nada sobre o seu problema.

**Como resolver:** comece pela **última** linha.

### Mudar várias coisas de uma vez

Você tenta cinco correções ao mesmo tempo. Agora funciona, mas você não sabe qual delas importou, ou quebra de um jeito novo.

**Como resolver:** mude **uma** coisa, rode, olhe o resultado. Depois a próxima.

### Copiar código que você não entende

Você cola uma resposta da internet ou de uma IA. Funciona hoje. Semana que vem aparece um problema parecido e você volta à estaca zero.

**Como resolver:** antes de colar, confira se você consegue explicar cada linha. Se não consegue, peça uma explicação primeiro.

## Exercícios

### Preveja o resultado

#### Exercício 1: Qual erro?

Sem rodar, que tipo de erro cada um vai dar?

<!-- no-verify -->
```python
print("Barro"
```

<!-- no-verify -->
```python
Print("Barro")
```

<!-- no-verify -->
```python
print("Tigelas: " + 4)
```

<details>
<summary>Ver resposta</summary>

1. `SyntaxError`: o parêntese nunca é fechado.
2. `NameError`: `Print` com P maiúsculo não existe.
3. `TypeError`: não dá para juntar texto e número com `+`.

</details>

#### Exercício 2: Onde está o problema?

```text
Traceback (most recent call last):
  File "C:\Users\ana\Projetos\atelie.py", line 7, in <module>
    print("Peças: " + 12)
          ~~~~~~~~~~^~~~
TypeError: can only concatenate str (not "int") to str
```

Qual arquivo, qual linha e que tipo de problema?

<details>
<summary>Ver resposta</summary>

- Arquivo: `atelie.py`
- Linha: 7
- Problema: um `TypeError`, texto e número juntados com `+`.

</details>

### Conserte o erro

#### Exercício 3: Olhe por dentro

Este programa deveria mostrar o peso total de barro para 4 tigelas de 350 gramas cada, mas o resultado parece errado. Acrescente linhas com `print` para descobrir por quê, e depois conserte.

<!-- no-verify -->
```python
tigelas = 4
gramas_por_tigela = 350
total = tigelas + gramas_por_tigela
print("Total de gramas:", total)
```

<details>
<summary>Dica</summary>

Mostre `tigelas`, `gramas_por_tigela` e `total` separadamente. Qual deles não é o que você esperava? Olhe a conta que cria esse valor.

</details>

<details>
<summary>Ver resposta</summary>

```python
tigelas = 4
gramas_por_tigela = 350
total = tigelas * gramas_por_tigela
print("Total de gramas:", total)
```

Saída:

```text
Total de gramas: 1400
```

O programa usava `+` (somar) em vez de `*` (multiplicar), então mostrava 354. Não apareceu mensagem de erro: o código era válido, só estava errado. É exatamente nessa hora que mostrar os valores ajuda.

</details>

### Escreva você

#### Exercício 4: Escreva uma boa pergunta

Você rodou isto e recebeu um erro:

<!-- no-verify -->
```python
print("Olá, mundo!"
```

Escreva a mensagem que você mandaria para uma IA para **entender** o erro, sem pedir para ela consertar o código.

<details>
<summary>Ver resposta</summary>

Uma boa versão:

```text
Sou iniciante e estou aprendendo Python. Rodei esta linha:
print("Olá, mundo!"
e apareceu: SyntaxError: '(' was never closed
O que esse erro quer dizer? Por favor, explique, mas não me dê a linha corrigida.
```

Ela diz que você é iniciante, mostra o código exato e o erro exato, e pede uma explicação em vez de uma correção.

</details>

## Revisão

#### Revisão 1: Pasta errada

Você roda `python ola.py` e recebe `can't open file ... No such file or directory`. Quais dois comandos do terminal ajudam a descobrir por quê?

<details>
<summary>Ver resposta</summary>

`pwd` (onde eu estou?) e `ls` (o que tem aqui?). Veja [O terminal](02-o-terminal.md).

</details>

#### Revisão 2: Não salvou

Você consertou um erro, rodou o programa e recebeu o mesmo erro de novo. Qual é a primeira coisa a conferir?

<details>
<summary>Ver resposta</summary>

Se você salvou o arquivo (a bolinha branca na aba). Veja [Seu primeiro programa](04-seu-primeiro-programa.md).

</details>

## Resumo

- O método: **ler o erro, olhar por dentro, explicar, pesquisar, pedir explicação, fazer uma pausa**.
- Leia um traceback **de baixo para cima**: tipo do erro, linha que falhou, número da linha.
- Os seis erros comuns: `SyntaxError`, `NameError`, `IndentationError`, `TypeError`, `ValueError`, `FileNotFoundError`.
- Nenhum erro, mas resultado errado? **Mostre** os valores pelo caminho com `print`.
- Peça à IA para **explicar**, não para consertar. Diga que é iniciante e cole o erro exato.

## Se você travar

- **Nesta própria aula:** tudo bem. Volte a ela quando encontrar cada erro de verdade. Vai fazer mais sentido nessa hora.
- **O tipo de erro não está na lista acima:** pesquise o nome dele mais "python" e "iniciante".
- **Você está travado há mais de 30 minutos:** passo 6. Sério.

## Checkpoint

Você está pronto para o próximo módulo se consegue:

- [ ] Apontar o tipo do erro, a linha que falhou e o número da linha num traceback.
- [ ] Citar pelo menos quatro dos seis erros comuns e dizer o que causa cada um.
- [ ] Escrever uma pergunta para uma IA pedindo explicação em vez de correção.

<!-- nav:start -->

---

[← Anterior: Bons hábitos](05-bons-habitos.md) · [Índice](../README.md) · [Próxima: 01 · Primeiros passos →](../01-primeiros-passos/README.md)

<!-- nav:end -->
