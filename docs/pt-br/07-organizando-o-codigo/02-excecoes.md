# Exceções

> **Em uma frase:** uma exceção é o jeito do Python dizer "algo deu errado aqui", e o `try`/`except` deixa você decidir o que fazer quando isso acontece, no lugar de deixar o programa quebrar.

**Tempo:** cerca de 50 minutos · **Você precisa de:** [Módulos](01-modulos.md) e [Lendo erros](../03-funcoes/03-lendo-erros.md) · **Ao final você vai saber:** capturar um erro específico com `try`/`except`, pedir uma informação de novo até ela vir certa, e usar `raise` para uma função avisar que não consegue fazer o que pediram

## Por que importa

Desde o seu primeiro programa você vê erros como `TypeError`, `KeyError` e `FileNotFoundError`. Esses são as **exceções**. Até agora, toda exceção fazia o programa parar. Mas muitas delas não são defeitos no seu código: a pessoa digitou letras onde você esperava um número, ou um arquivo ainda não existe. Um bom programa espera essas situações e lida com elas com calma. Nesta lição você aprende a **capturar** exceções, e também a **lançar** as suas, que é o jeito honesto de uma função dizer "não consigo fazer isto".

## Analogia

Pense num garçom anotando um pedido. Um cliente pede o peixe, mas o peixe acabou. O garçom não desmaia no meio do restaurante (isso é o programa quebrar). Ele também não traz um prato vazio fingindo que é peixe (isso é devolver um valor falso). Ele volta e diz: "Desculpe, o peixe acabou." Isso é **lançar** uma exceção: contar a verdade sobre o problema.

Aí o cliente decide o que fazer: pedir o frango, ou ir embora. Isso é **capturar** a exceção: a parte do programa que sabe o que fazer em seguida.

## A ideia, passo a passo

### Como uma exceção aparece

<!-- no-verify -->
```python
print("Começo")
numero = int("doze")
print("Fim")
```

```text
Começo
Traceback (most recent call last):
  File "exemplo.py", line 2, in <module>
    numero = int("doze")
ValueError: invalid literal for int() with base 10: 'doze'
```

Leia de **baixo para cima**:

- A última linha tem o **tipo** da exceção (`ValueError`) e uma mensagem. Aqui ela diz "valor inválido para `int()`: 'doze'".
- Acima dela, a linha de código onde aconteceu, e o número dessa linha (`line 2`).
- O `"Fim"` nunca foi impresso: o programa parou na exceção.

### Capturando uma exceção com `try` e `except`

Coloque o código arriscado dentro de `try:` (tentar). Se acontecer uma exceção ali, o Python pula para o `except:` (exceto) no lugar de quebrar.

```python
texto = "doze"
try:
    numero = int(texto)
    print(f"Você digitou {numero}")
except ValueError:
    print(f"'{texto}' não é um número")
print("O programa continua")
```

Saída:

```text
'doze' não é um número
O programa continua
```

Como o caminho acontece:

1. O Python roda as linhas de dentro do `try`, uma a uma.
2. O `int(texto)` lança `ValueError`. O Python **para** o bloco `try` ali mesmo (então o `Você digitou...` nunca é impresso).
3. Ele procura um `except` que combine com `ValueError` e roda esse bloco.
4. O programa continua depois do `try`/`except` inteiro.

Se nada dá errado, o bloco `except` é simplesmente pulado:

```python
texto = "12"
try:
    numero = int(texto)
    print(f"Você digitou {numero}")
except ValueError:
    print(f"'{texto}' não é um número")
```

Saída:

```text
Você digitou 12
```

### Um uso clássico: perguntar até a resposta ser válida

Junte o `try`/`except` com o `while True` (módulo 02) para continuar perguntando até a pessoa digitar algo válido:

<!-- no-verify -->
```python
while True:
    texto = input("Quantas xícaras? ")
    try:
        xicaras = int(texto)
        break
    except ValueError:
        print("Digite um número inteiro, como 2.")

print(f"Certo, {xicaras} xícaras.")
```

```console
PS C:\Users\voce\Projetos> python xicaras.py
Quantas xícaras? duas
Digite um número inteiro, como 2.
Quantas xícaras? 2
Certo, 2 xícaras.
```

O `break` só roda se o `int(texto)` funcionou, porque quando ele falha o Python pula para o `except` antes de chegar no `break`.

### Capture exceções específicas

Sempre diga o nome da exceção que você espera. Problemas diferentes merecem respostas diferentes:

```python
precos = {"latte": 8.5}

for item in ["latte", "mocha"]:
    try:
        print(f"{item}: {precos[item]}")
    except KeyError:
        print(f"{item}: não tem no cardápio")
```

Saída:

```text
latte: 8.5
mocha: não tem no cardápio
```

Você pode ter vários blocos `except` para vários tipos de problema:

```python
def ler_idade(texto):
    try:
        idade = int(texto)
        return 100 / idade
    except ValueError:
        return "não é um número"
    except ZeroDivisionError:
        return "a idade não pode ser zero"

print(ler_idade("abc"))
print(ler_idade("0"))
print(ler_idade("50"))
```

Saída:

```text
não é um número
a idade não pode ser zero
2.0
```

(`ZeroDivisionError` é o erro de divisão por zero.)

### Nunca capture tudo às cegas

Você pode encontrar código assim:

<!-- no-verify -->
```python
try:
    total = preco * quantidade
except:
    print("Algo deu errado")
```

Um `except:` sem nome captura **todas** as exceções, inclusive as causadas pelos seus próprios erros de digitação. Se você escrevesse `quantidae` por engano, receberia "Algo deu errado" no lugar de um `NameError` claro, dizendo a linha e o nome. Seu defeito fica invisível. Capture só o que você espera e sabe resolver.

### `else` e `finally`

Dois blocos extras, opcionais:

- `else:` (senão) roda só se **não** aconteceu nenhuma exceção no `try`.
- `finally:` (finalmente) roda **sempre**, com ou sem exceção. Serve para arrumar as coisas no final.

```python
def converter(texto):
    try:
        numero = int(texto)
    except ValueError:
        print(f"{texto}: inválido")
    else:
        print(f"{texto}: válido, o dobro é {numero * 2}")
    finally:
        print("  (conferido)")

converter("7")
converter("sete")
```

Saída:

```text
7: válido, o dobro é 14
  (conferido)
sete: inválido
  (conferido)
```

Você não vai precisar deles com frequência. O `with open(...)` já faz essa arrumação dos arquivos por você, e esse é um dos motivos de usarmos ele.

### Lançando suas próprias exceções com `raise`

Agora o outro lado. Quando a **sua** função recebe algo que ela não consegue resolver, ela não deve fingir que está tudo bem. Ela deve lançar uma exceção com `raise` (levantar, em inglês).

Lembre da função `dividir` que muita gente escreve quando está começando:

```python
def dividir(a, b):
    if b == 0:
        print("[erro] não dá para dividir por zero")
        return 0
    return a / b

print(dividir(0, 5))
print(dividir(5, 0))
```

Saída:

```text
0.0
[erro] não dá para dividir por zero
0
```

Olhe os dois resultados: `0.0` e `0`. O primeiro é uma resposta certa (zero dividido por cinco é mesmo zero). O segundo é uma resposta **falsa**: cinco dividido por zero não é zero. Quem chama `dividir` não consegue diferenciar um do outro. Se esse número entrar numa conta ou num relatório, o erro se espalha em silêncio. A mensagem impressa ajuda uma pessoa olhando a tela, mas não ajuda o código que recebeu o `0`.

A versão honesta lança uma exceção:

```python
def dividir(a, b):
    if b == 0:
        raise ValueError("não dá para dividir por zero")
    return a / b

print(dividir(10, 4))

try:
    print(dividir(5, 0))
except ValueError as erro:
    print(f"Problema: {erro}")
```

Saída:

```text
2.5
Problema: não dá para dividir por zero
```

Agora não existe valor falso. Ou você recebe um resultado de verdade, ou recebe uma exceção que não dá para ignorar sem querer. E quem **chamou** decide o que fazer: mostrar uma mensagem, perguntar de novo, usar um valor padrão. O único trabalho da função é contar a verdade.

O `except ValueError as erro:` dá um nome à exceção (`erro`), para você conseguir imprimir a mensagem dela.

(O Python já lança `ZeroDivisionError` quando você divide por zero. Aqui lançamos a nossa para mostrar como o `raise` funciona e para dar uma mensagem mais clara.)

### Seu próprio tipo de exceção (rapidinho)

Em programas maiores, você pode criar seu próprio tipo de exceção, com um nome que descreve o seu problema. São duas linhas:

```python
class EmFalta(Exception):
    pass

def pedir(item, estoque):
    if estoque.get(item, 0) == 0:
        raise EmFalta(f"{item} acabou")
    estoque[item] = estoque[item] - 1
    return f"Um {item} saindo!"

estoque = {"peixe": 0, "frango": 3}
for item in ["frango", "peixe"]:
    try:
        print(pedir(item, estoque))
    except EmFalta as erro:
        print(f"Desculpe: {erro}")
```

Saída:

```text
Um frango saindo!
Desculpe: peixe acabou
```

O `class EmFalta(Exception): pass` cria um tipo novo de exceção. Você vai entender o `class` direito no módulo 08; por enquanto, copie o modelo. A vantagem: `except EmFalta` captura exatamente esse problema e mais nenhum.

## Erros comuns

### Capturar o tipo de exceção errado

<!-- error -->
```python
precos = {"latte": 8.5}
try:
    print(precos["mocha"])
except ValueError:
    print("Não tem no cardápio")
```

```text
Traceback (most recent call last):
KeyError: 'mocha'
```

Uma chave que não existe lança `KeyError`, não `ValueError`, então o `except` não combinou e o programa quebrou do mesmo jeito. Leia a última linha do traceback para descobrir o tipo exato e capture esse.

### Colocar código demais dentro do `try`

<!-- no-verify -->
```python
try:
    texto = input("Quantidade: ")
    quantidade = int(texto)
    total = quantidade * precoo
    print(total)
except NameError:
    print("Quantidade inválida")
```

O erro de digitação `precoo` lança `NameError`, e o programa diz "Quantidade inválida", o que é mentira. Deixe dentro do `try` só a linha que pode falhar pelo motivo que você espera (aqui, `int(texto)`) e capture a exceção certa (`ValueError`).

### Devolver um valor falso no lugar de lançar

<!-- no-verify -->
```python
def media(numeros):
    if len(numeros) == 0:
        return 0
    return sum(numeros) / len(numeros)
```

A média de nenhum número não é 0: ela não existe. Um relatório mostraria "média: 0" e pareceria normal. Prefira `raise ValueError("não dá para tirar a média de uma lista vazia")` e deixe quem chamou decidir.

### Esquecer os parênteses ao capturar dois tipos

<!-- error -->
```python
try:
    int("x")
except ValueError, TypeError:
    print("ruim")
```

```text
    except ValueError, TypeError:
           ^^^^^^^^^^^^^^^^^^^^^
SyntaxError: multiple exception types must be parenthesized
```

A mensagem diz "vários tipos de exceção precisam de parênteses". Para capturar dois tipos num `except` só, coloque os dois entre parênteses: `except (ValueError, TypeError):`.

## Exercícios

### Preveja a saída

#### Exercício 1: Onde ele para?

<!-- no-verify -->
```python
try:
    print("A")
    x = int("3")
    print("B")
    y = int("três")
    print("C")
except ValueError:
    print("D")
print("E")
```

<details>
<summary>Ver resposta</summary>

```python
try:
    print("A")
    x = int("3")
    print("B")
    y = int("três")
    print("C")
except ValueError:
    print("D")
print("E")
```

Saída:

```text
A
B
D
E
```

O `int("3")` funciona. O `int("três")` falha, então o Python pula direto para o `except`, e o `C` nunca é impresso.

</details>

#### Exercício 2: `else` e `finally`

<!-- no-verify -->
```python
for texto in ["5", "cinco"]:
    try:
        n = int(texto)
    except ValueError:
        print("ruim")
    else:
        print("bom", n)
    finally:
        print("pronto")
```

<details>
<summary>Ver resposta</summary>

```python
for texto in ["5", "cinco"]:
    try:
        n = int(texto)
    except ValueError:
        print("ruim")
    else:
        print("bom", n)
    finally:
        print("pronto")
```

Saída:

```text
bom 5
pronto
ruim
pronto
```

</details>

### Conserte o erro

#### Exercício 3: O zero falso

Reescreva esta função para que, no lugar de devolver `0` para uma lista vazia, ela lance um `ValueError` com uma mensagem clara. Depois chame a função com `[]` dentro de um `try` e imprima a mensagem.

<!-- no-verify -->
```python
def media(numeros):
    if len(numeros) == 0:
        return 0
    return sum(numeros) / len(numeros)
```

<details>
<summary>Ver resposta</summary>

```python
def media(numeros):
    if len(numeros) == 0:
        raise ValueError("não dá para tirar a média de uma lista vazia")
    return sum(numeros) / len(numeros)

print(media([4, 6]))
try:
    print(media([]))
except ValueError as erro:
    print(f"Problema: {erro}")
```

Saída:

```text
5.0
Problema: não dá para tirar a média de uma lista vazia
```

</details>

#### Exercício 4: A captura errada

Isto deveria imprimir `cidade desconhecida` para Paris, mas quebra. Conserte.

<!-- no-verify -->
```python
temperaturas = {"Recife": 30, "Curitiba": 14}
try:
    print(temperaturas["Paris"])
except ValueError:
    print("cidade desconhecida")
```

<details>
<summary>Ver resposta</summary>

```python
temperaturas = {"Recife": 30, "Curitiba": 14}
try:
    print(temperaturas["Paris"])
except KeyError:
    print("cidade desconhecida")
```

Saída:

```text
cidade desconhecida
```

</details>

### Escreva você

#### Exercício 5: Conversão segura

Escreva uma função `para_numero(texto)` que devolve o texto convertido em `float`, ou `None` se não der para converter. Teste com `"3.5"`, `"7"` e `"abc"`.

<details>
<summary>Ver resposta</summary>

```python
def para_numero(texto):
    try:
        return float(texto)
    except ValueError:
        return None

print(para_numero("3.5"))
print(para_numero("7"))
print(para_numero("abc"))
```

Saída:

```text
3.5
7.0
None
```

Devolver `None` aqui é um "valor falso"? Não exatamente: o nome e o objetivo da função dizem "tente converter, e me dê nada se não conseguir", e o `None` quer dizer claramente "nada", ao contrário do `0`, que parece um número de verdade.

</details>

#### Exercício 6: Carregar um arquivo com segurança

Escreva uma função `ler_anotacoes(nome_do_arquivo)` que devolve o conteúdo de um arquivo de texto, ou o texto `"(nenhuma anotação ainda)"` se o arquivo não existe. Use `try`/`except FileNotFoundError`.

<details>
<summary>Ver resposta</summary>

```python
def ler_anotacoes(nome_do_arquivo):
    try:
        with open(nome_do_arquivo, "r", encoding="utf-8") as arquivo:
            return arquivo.read()
    except FileNotFoundError:
        return "(nenhuma anotação ainda)"

print(ler_anotacoes("anotacoes.txt"))
```

Saída:

```text
(nenhuma anotação ainda)
```

</details>

## Revisão

#### Revisão 1: Módulos (lição anterior)

O que o `if __name__ == "__main__":` protege, e quando o código de dentro dele roda?

<details>
<summary>Ver resposta</summary>

Ele protege o código que só deve rodar quando o arquivo é executado direto, como `python precos.py`. Quando outro arquivo importa ele com `import precos`, o `__name__` vale `"precos"`, e não `"__main__"`, então esse código não roda.

</details>

#### Revisão 2: Dicionários (módulo 06)

Reescreva isto sem `try`/`except`, usando `.get()`:

<!-- no-verify -->
```python
estoque = {"maçãs": 3}
try:
    quantidade = estoque["peras"]
except KeyError:
    quantidade = 0
print(quantidade)
```

<details>
<summary>Ver resposta</summary>

```python
estoque = {"maçãs": 3}
quantidade = estoque.get("peras", 0)
print(quantidade)
```

Saída:

```text
0
```

Os dois funcionam. Para um valor padrão simples, o `.get()` é mais curto e mais claro.

</details>

## Resumo

- Uma exceção é um objeto de erro. Leia o traceback de baixo para cima: tipo, mensagem, linha.
- `try:` com o código arriscado, `except AlgumErro:` com o que fazer se falhar. Deixe o `try` pequeno e diga o nome da exceção.
- Nunca use um `except:` sem nome: ele esconde seus próprios defeitos.
- `raise ValueError("mensagem")` é o jeito honesto de uma função dizer "não consigo fazer isto". Não devolva valores falsos como `0`.
- `except AlgumErro as erro:` deixa você imprimir a mensagem. Exceções próprias: `class MeuErro(Exception): pass`.

## Se você travar

- **O programa quebrou mesmo com `try`/`except`**: o tipo no `except` não é o que aconteceu. Leia a última linha do traceback e use exatamente aquele nome.
- **O `except` roda quando não deveria**: tem código demais dentro do `try`. Deixe lá só a linha que pode falhar.
- **`SyntaxError` na linha do `except`**: faltaram os dois-pontos no final, ou os parênteses em volta de dois tipos.
- Não sabe qual exceção esperar? Rode o código sem `try` primeiro, provoque o erro de propósito e leia o nome na última linha.
- Ainda com dúvida? Veja [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Pode seguir para a próxima lição se você consegue, sem olhar:

- [ ] Escrever um laço que pede um número até a pessoa digitar um número válido.
- [ ] Capturar um `KeyError` ou um `ValueError` sem esconder os outros erros.
- [ ] Explicar por que `raise` é melhor do que devolver `0` quando uma função não consegue fazer o que pediram.

<!-- nav:start -->

---

[← Anterior: Módulos](01-modulos.md) · [Índice](../README.md) · [Próxima: uv e ruff →](03-uv-e-ruff.md)

<!-- nav:end -->
