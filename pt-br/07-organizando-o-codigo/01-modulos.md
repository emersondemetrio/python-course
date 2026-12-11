# Módulos

> **Em uma frase:** um módulo é só um arquivo `.py`, e o `import` deixa um arquivo usar as funções e variáveis escritas em outro.

**Tempo:** cerca de 50 minutos · **Você precisa de:** [Funções](../03-funcoes/01-funcoes.md) e o [módulo 06](../06-estruturas-de-dados/README.md) · **Ao final você vai saber:** separar seu código em vários arquivos, importar de um para o outro e usar o `if __name__ == "__main__":`

## Por que importa

Imagine um livro de receitas em que cada receita, cada dica e cada lista de compras está escrita numa única página sem fim. Daria para achar as coisas, mas seria sofrido. Conforme seus programas crescem, acontece o mesmo com o código. Os módulos deixam você colocar o código relacionado num arquivo próprio, com um nome claro, e usar de qualquer lugar. Você já usou módulos que vêm com o Python, como `random`, `json` e `os`. Nesta lição você vai criar os seus.

## Analogia

Pense numa cozinha. Você não guarda as facas, os temperos e os pratos numa caixa só. Tem uma gaveta para as facas, uma prateleira para os temperos, um armário para os pratos. Quando precisa de canela, vai à prateleira dos temperos.

Cada arquivo `.py` é uma gaveta com etiqueta. `import temperos` quer dizer "vou usar coisas da gaveta de temperos". E um **pacote** é um armário inteiro: uma pasta com várias gavetas dentro.

## A ideia, passo a passo

### Importando um módulo que vem com o Python

Isso você já conhece. O `import` deixa o módulo inteiro disponível, e você usa as coisas dele com um ponto:

```python
import math

print(math.sqrt(16))
print(math.pi > 3)
```

Saída:

```text
4.0
True
```

`math.sqrt` se lê como "a função `sqrt` (raiz quadrada) que mora dentro de `math`". O nome do módulo funciona como uma etiqueta, então você sempre sabe de onde cada coisa veio.

### Importando só o que precisa com `from`

Se você só precisa de uma ou duas coisas, o `from ... import ...` traz elas direto, sem o nome do módulo na frente:

```python
from math import sqrt, pi

print(sqrt(25))
print(round(pi, 2))
```

Saída:

```text
5.0
3.14
```

Os dois jeitos funcionam. `import math` deixa tudo bem etiquetado (`math.sqrt`). `from math import sqrt` é mais curto. Na dúvida, prefira `import math`: quem ler seu código sempre vai saber de onde veio o `sqrt`.

### O seu próprio módulo

Aqui está a grande ideia: **qualquer arquivo `.py` que você escreve é um módulo**. Crie uma pasta com dois arquivos:

<!-- no-verify -->
```text
receitas/
├── conversoes.py
└── principal.py
```

Em `conversoes.py`, coloque algumas funções úteis:

<!-- no-verify -->
```python
# conversoes.py

GRAMAS_POR_XICARA = 120

def xicaras_para_gramas(xicaras):
    return xicaras * GRAMAS_POR_XICARA

def celsius_para_fahrenheit(celsius):
    return celsius * 9 / 5 + 32
```

Em `principal.py`, importe e use:

<!-- no-verify -->
```python
# principal.py
import conversoes

farinha = conversoes.xicaras_para_gramas(2)
forno = conversoes.celsius_para_fahrenheit(180)

print(f"Farinha: {farinha} g")
print(f"Forno: {forno} F")
```

Rode o `principal.py` de dentro da pasta `receitas`:

```console
PS C:\Users\voce\Projetos\receitas> python principal.py
Farinha: 240 g
Forno: 356.0 F
```

Repare:

- Você escreve `import conversoes`, **sem** o `.py`.
- O Python procura `conversoes.py` na **mesma pasta** do arquivo que você está rodando. É por isso que você roda de dentro de `receitas`.
- Você também pode escrever `from conversoes import xicaras_para_gramas`.

Agora o `principal.py` é curto e conta uma história, e os detalhes de cada conversão moram na sua própria gaveta.

### `if __name__ == "__main__":`

Tem uma surpresa esperando. Imagine que você colocou um testezinho rápido no final de `conversoes.py`:

<!-- no-verify -->
```python
# conversoes.py
def xicaras_para_gramas(xicaras):
    return xicaras * 120

print("Testando:", xicaras_para_gramas(1))
```

Agora rode o `principal.py` de novo:

```console
PS C:\Users\voce\Projetos\receitas> python principal.py
Testando: 120
Farinha: 240 g
```

A linha de teste rodou, mesmo você tendo rodado o `principal.py`! Quando o Python importa um arquivo, ele **roda o arquivo inteiro**, de cima a baixo. Definir funções não tem problema, mas qualquer `print` ou outra ação solta no arquivo roda também.

A solução é esta linha famosa:

<!-- no-verify -->
```python
# conversoes.py
def xicaras_para_gramas(xicaras):
    return xicaras * 120

if __name__ == "__main__":
    print("Testando:", xicaras_para_gramas(1))
```

Todo arquivo tem uma variável escondida chamada `__name__` (dois sublinhados de cada lado). Quando você roda um arquivo direto (`python conversoes.py`), o Python coloca `"__main__"` no `__name__` dele. Quando o arquivo é importado por outro, o `__name__` é o nome do arquivo, `"conversoes"`. Então o `if` quer dizer: "rode isto só quando este arquivo for o que está sendo rodado, e não quando ele for importado".

Você mesmo pode ver:

```python
print(__name__)
```

Saída:

```text
__main__
```

Um hábito comum é colocar o "começo" do programa dentro de uma função chamada `main()` (principal, em inglês) e chamar ela a partir desse `if`:

<!-- no-verify -->
```python
# principal.py
import conversoes

def main():
    print(f"Farinha: {conversoes.xicaras_para_gramas(2)} g")

if __name__ == "__main__":
    main()
```

### Pacotes: pastas de módulos

Quando você tem muitos módulos, agrupe numa pasta. Uma pasta de módulos com um arquivo chamado `__init__.py` dentro é um **pacote**. O `__init__.py` pode ser totalmente vazio: só de existir, ele diz ao Python "esta pasta é um pacote".

<!-- no-verify -->
```text
cozinha/
├── principal.py
└── ferramentas/
    ├── __init__.py
    ├── conversoes.py
    └── cronometros.py
```

No `principal.py`, você importa com um ponto entre a pasta e o arquivo:

<!-- no-verify -->
```python
# principal.py
from ferramentas import conversoes
from ferramentas.cronometros import minutos_para_segundos

print(conversoes.xicaras_para_gramas(2))
print(minutos_para_segundos(3))
```

Leia `from ferramentas.cronometros import minutos_para_segundos` como "da gaveta `cronometros`, dentro do armário `ferramentas`, me traga `minutos_para_segundos`".

### Explorando um módulo com `dir()` e `help()`

Quando você conhece um módulo novo, pode perguntar a ele o que ele tem:

```python
import math

nomes = [n for n in dir(math) if not n.startswith("_")]
print(nomes[:5])
```

Saída:

```text
['acos', 'acosh', 'asin', 'asinh', 'atan']
```

O `dir(math)` lista tudo o que tem dentro. O `help(math.sqrt)` mostra a documentação de uma função. Experimente no Python interativo (digite `python` no terminal).

## Erros comuns

### Dar ao seu arquivo o nome de um módulo do Python

Você cria um arquivo chamado `random.py` para praticar com o módulo `random`:

<!-- no-verify -->
```python
# random.py  (o seu arquivo)
import random
print(random.choice(["chá", "café"]))
```

```console
PS C:\Users\voce\Projetos> python random.py
AttributeError: module 'random' has no attribute 'choice' (consider renaming 'C:\Users\voce\Projetos\random.py' since it has the same name as the standard library module named 'random' and prevents importing that standard library module)
```

O Python procura módulos **primeiro** na sua pasta. Então o `import random` importou o **seu** `random.py`, que não tem `choice`. A própria mensagem sugere: "considere renomear o arquivo, porque ele tem o mesmo nome de um módulo da biblioteca padrão". Renomeie para algo como `pratica_random.py` e apague a pasta `__pycache__` que tiver aparecido ao lado. O mesmo vale para `json.py`, `math.py`, `os.py`, `test.py` e por aí vai.

### Rodar da pasta errada

```console
PS C:\Users\voce\Projetos> python principal.py
C:\Python312\python.exe: can't open file 'C:\\Users\\voce\\Projetos\\principal.py': [Errno 2] No such file or directory
```

O terminal está em `Projetos`, mas o `principal.py` mora em `Projetos\receitas`. O Python procurou o `principal.py` na pasta atual e não achou ("não foi possível abrir o arquivo"). Use `pwd` para ver onde você está e `ls` para ver o que tem ali, depois `cd receitas` e rode `python principal.py` de novo.

Se em vez disso aparecer `ModuleNotFoundError: No module named 'conversoes'` ("nenhum módulo chamado conversoes"), confira se o `conversoes.py` está escrito exatamente assim e se está na **mesma pasta** do `principal.py`.

### Escrever `.py` no import

<!-- error -->
```python
import json.py
```

```text
Traceback (most recent call last):
ModuleNotFoundError: No module named 'json.py'
```

O import usa o nome do módulo, não o nome do arquivo. Escreva `import json` (ou `import conversoes`).

### Esquecer o nome do módulo

<!-- error -->
```python
import math
print(sqrt(9))
```

```text
Traceback (most recent call last):
NameError: name 'sqrt' is not defined
```

Com `import math`, você tem que escrever `math.sqrt(9)`. Para usar `sqrt` sozinho, importe com `from math import sqrt`.

## Exercícios

### Preveja a saída

#### Exercício 1: Dois jeitos de importar

<!-- no-verify -->
```python
import math
from math import floor

print(math.ceil(2.1))
print(floor(2.9))
```

<details>
<summary>Dica</summary>

`ceil` (teto, em inglês) arredonda para cima, `floor` (chão) arredonda para baixo.

</details>

<details>
<summary>Ver resposta</summary>

```python
import math
from math import floor

print(math.ceil(2.1))
print(floor(2.9))
```

Saída:

```text
3
2
```

</details>

#### Exercício 2: O que roda no import?

Você tem estes dois arquivos na mesma pasta. O que aparece quando você roda `python app.py`?

<!-- no-verify -->
```python
# saudacoes.py
def ola(nome):
    return f"Olá, {nome}!"

print("saudacoes carregado")

if __name__ == "__main__":
    print(ola("testador"))
```

<!-- no-verify -->
```python
# app.py
import saudacoes

print(saudacoes.ola("Ana"))
```

<details>
<summary>Ver resposta</summary>

```console
PS C:\Users\voce\Projetos> python app.py
saudacoes carregado
Olá, Ana!
```

O `print("saudacoes carregado")` está solto no arquivo, então roda no import. A linha dentro do `if __name__ == "__main__":` não roda, porque o `saudacoes.py` foi importado, e não rodado direto. Se você rodasse `python saudacoes.py`, veria `saudacoes carregado` e `Olá, testador!`.

</details>

### Conserte o erro

#### Exercício 3: Nome que falta

Conserte este programa de dois jeitos diferentes: uma vez mudando a linha do `import`, outra vez mudando a linha do `print`.

<!-- no-verify -->
```python
import random
print(choice(["vermelho", "verde", "azul"]))
```

<details>
<summary>Ver resposta</summary>

Jeito 1, mudando o import:

<!-- no-verify -->
```python
from random import choice
print(choice(["vermelho", "verde", "azul"]))
```

Jeito 2, mudando o print:

<!-- no-verify -->
```python
import random
print(random.choice(["vermelho", "verde", "azul"]))
```

</details>

### Escreva você

#### Exercício 4: Seu primeiro módulo

Crie uma pasta `loja` com dois arquivos:

1. `precos.py`, com uma função `com_imposto(preco)` que devolve o preço mais 10%, e uma função `formatar_preco(preco)` que devolve um texto como `"R$ 11.00"` (use `f"R$ {preco:.2f}"`).
2. `principal.py`, que importa `precos`, calcula o preço de um item que custa 10 e imprime formatado.

Rode o `principal.py` de dentro da pasta `loja`.

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
# precos.py
def com_imposto(preco):
    return preco * 1.10

def formatar_preco(preco):
    return f"R$ {preco:.2f}"
```

<!-- no-verify -->
```python
# principal.py
import precos

final = precos.com_imposto(10)
print(precos.formatar_preco(final))
```

```console
PS C:\Users\voce\Projetos\loja> python principal.py
R$ 11.00
```

O `:.2f` dentro das chaves quer dizer "mostre este número com 2 casas decimais". (O Python usa ponto como separador decimal.)

</details>

#### Exercício 5: Acrescente um `main()`

Mude o `principal.py` do exercício anterior para o código morar numa função `main()`, chamada a partir do `if __name__ == "__main__":`. Depois acrescente um autoteste rápido no final do `precos.py`, protegido pelo mesmo `if`, para ele só rodar quando você rodar `python precos.py`.

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
# precos.py
def com_imposto(preco):
    return preco * 1.10

def formatar_preco(preco):
    return f"R$ {preco:.2f}"

if __name__ == "__main__":
    print(formatar_preco(com_imposto(100)))
```

<!-- no-verify -->
```python
# principal.py
import precos

def main():
    final = precos.com_imposto(10)
    print(precos.formatar_preco(final))

if __name__ == "__main__":
    main()
```

`python principal.py` imprime `R$ 11.00`. `python precos.py` imprime `R$ 110.00`.

</details>

## Revisão

#### Revisão 1: JSON (módulo 06)

Escreva a função `carregar_notas()`, no padrão "carregar ou começar vazio": ela devolve a lista salva em `notas.json`, ou uma lista vazia se o arquivo ainda não existe.

<details>
<summary>Ver resposta</summary>

```python
import json
import os

def carregar_notas():
    if not os.path.exists("notas.json"):
        return []
    with open("notas.json", "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)

print(carregar_notas())
```

Saída:

```text
[]
```

Essa função é uma ótima candidata a ter seu próprio módulo, como `armazenamento.py`.

</details>

#### Revisão 2: Compreensões (módulo 06)

Reescreva como compreensão de lista:

<!-- no-verify -->
```python
arquivos = ["principal.py", "notas.txt", "precos.py", "foto.jpg"]
arquivos_python = []
for a in arquivos:
    if a.endswith(".py"):
        arquivos_python.append(a)
print(arquivos_python)
```

<details>
<summary>Ver resposta</summary>

```python
arquivos = ["principal.py", "notas.txt", "precos.py", "foto.jpg"]
arquivos_python = [a for a in arquivos if a.endswith(".py")]
print(arquivos_python)
```

Saída:

```text
['principal.py', 'precos.py']
```

</details>

## Resumo

- Um módulo é um arquivo `.py`. `import nome` (sem `.py`) usa ele como `nome.coisa`; `from nome import coisa` usa como `coisa`.
- O Python procura seus módulos na pasta do arquivo que você roda. Rode de dentro da pasta do projeto.
- Importar roda o arquivo inteiro. Coloque o código de "só rodar quando executado direto" embaixo de `if __name__ == "__main__":`.
- Um pacote é uma pasta com um `__init__.py`. Importe com pontos: `from ferramentas.cronometros import minutos_para_segundos`.
- Nunca dê aos seus arquivos o nome de módulos do Python (`random.py`, `json.py`, `test.py`).

## Se você travar

- **`ModuleNotFoundError: No module named '...'`**: o Python não achou o arquivo. Confira a grafia, se não tem `.py` no import, e se o arquivo está na mesma pasta do que você está rodando. Rode `pwd` e `ls` no terminal para conferir.
- **`can't open file ... No such file or directory`**: o terminal está na pasta errada. Use `cd` para entrar na pasta do projeto.
- **`AttributeError: module 'random' has no attribute ...`**: você tem um arquivo com o mesmo nome de um módulo do Python. Renomeie o seu arquivo e apague a pasta `__pycache__`.
- Algo roda "sozinho" quando você importa? Mova para dentro do `if __name__ == "__main__":`.
- Ainda com dúvida? Veja [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Pode seguir para a próxima lição se você consegue, sem olhar:

- [ ] Mover uma função para outro arquivo e usar ela com `import`.
- [ ] Explicar para que serve o `if __name__ == "__main__":`.
- [ ] Dizer por que um arquivo chamado `random.py` causa problemas.

<!-- nav:start -->

---

[← Anterior: 07 · Organizando o código](README.md) · [Índice](../README.md) · [Próxima: Exceções →](02-excecoes.md)

<!-- nav:end -->
