# Condições: tomando decisões

> **Em uma frase:** uma condição faz o seu programa executar algumas linhas só quando algo é verdadeiro.

**Tempo:** cerca de 60 a 90 minutos · **Você precisa de:** [04 · Prática](../01-primeiros-passos/04-pratica.md) · **Ao final você vai saber:** comparar valores, escolher entre caminhos com `if`/`elif`/`else` e combinar condições com `and`, `or`, `not`

## Por que importa

Quase todo programa útil toma decisões. Um app de compras mostra "frete grátis" só se o total for alto o bastante. Uma tela de login só deixa você entrar se a senha estiver certa. Sem condições, um programa faz exatamente a mesma coisa toda vez, aconteça o que acontecer.

## Analogia

Pense na hora de sair de casa de manhã. Você olha pela janela e pensa: "**Se** estiver chovendo, levo guarda-chuva. **Senão**, levo óculos de sol."

Você não leva os dois, e também não pula a decisão. Você confere uma coisa (está chovendo?) e a resposta decide o que você faz. É exatamente isso que `if` ("se") e `else` ("senão") fazem em Python.

## A ideia, passo a passo

### True e False

Python tem um tipo de valor com apenas duas opções: `True` (verdadeiro) e `False` (falso). Esse tipo se chama **bool** (abreviação de *booleano*, em homenagem ao matemático George Boole).

Repare nas letras maiúsculas: `True` e `False`, e não `true` e `false`.

```python
esta_chovendo = True
print(esta_chovendo)
print(type(esta_chovendo))
```

Saída:

```text
True
<class 'bool'>
```

### Comparações criam True ou False

Quando você compara dois valores, o Python responde com `True` ou `False`.

| Operador | Significado | Exemplo | Resultado |
|---|---|---|---|
| `==` | é igual a | `5 == 5` | `True` |
| `!=` | é diferente de | `5 != 3` | `True` |
| `>` | é maior que | `5 > 3` | `True` |
| `<` | é menor que | `5 < 3` | `False` |
| `>=` | é maior ou igual a | `5 >= 5` | `True` |
| `<=` | é menor ou igual a | `3 <= 2` | `False` |

```python
print(10 > 3)
print(10 == 3)
print("maçã" == "maçã")
print("maçã" == "Maçã")
```

Saída:

```text
True
False
True
False
```

A última dá `False` porque o Python trata letras maiúsculas e minúsculas como diferentes. `"maçã"` e `"Maçã"` não são o mesmo texto.

> **Importante:** `=` e `==` são coisas diferentes.
> - `=` **guarda** um valor numa variável: `idade = 30` ("idade agora vale 30").
> - `==` **faz uma pergunta**: `idade == 30` ("idade é igual a 30?").

### if: fazer algo só quando a condição é verdadeira

```python
temperatura = 32

if temperatura > 30:
    print("Está quente hoje.")
    print("Beba água.")

print("Tenha um bom dia!")
```

Saída:

```text
Está quente hoje.
Beba água.
Tenha um bom dia!
```

Três coisas para reparar:

1. A linha do `if` termina com dois-pontos `:`.
2. As linhas que pertencem ao `if` estão **indentadas** (deslocadas 4 espaços para a direita). Isso se chama o **bloco** do `if`.
3. `print("Tenha um bom dia!")` não está indentado, então está **fora** do `if`. Ele sempre executa.

Agora mude a temperatura para `20` e rode de novo:

```python
temperatura = 20

if temperatura > 30:
    print("Está quente hoje.")
    print("Beba água.")

print("Tenha um bom dia!")
```

Saída:

```text
Tenha um bom dia!
```

A condição deu `False`, então o Python pulou o bloco inteiro.

### Indentação não é enfeite

Em muitas linguagens, a indentação serve só para deixar o código bonito. Em Python, a indentação **é a estrutura**. É ela que diz ao Python quais linhas pertencem a qual bloco. Use 4 espaços (o seu editor faz isso sozinho quando você aperta Enter depois de um `:`).

### else: o que fazer caso contrário

```python
esta_chovendo = False

if esta_chovendo:
    print("Leve guarda-chuva.")
else:
    print("Leve óculos de sol.")
```

Saída:

```text
Leve óculos de sol.
```

`else` não tem condição. Ele quer dizer "em qualquer outro caso". Também termina com `:` e tem o seu próprio bloco indentado.

Repare em `if esta_chovendo:`. Como `esta_chovendo` já é `True` ou `False`, você não precisa escrever `if esta_chovendo == True:`. As duas formas funcionam, mas a curta é a mais usada.

### elif: mais de dois caminhos

`elif` quer dizer "senão, se". Use quando há várias opções.

```python
nota = 75

if nota >= 90:
    print("Excelente")
elif nota >= 70:
    print("Bom")
elif nota >= 50:
    print("Regular")
else:
    print("Precisa praticar")
```

Saída:

```text
Bom
```

O Python confere as condições **de cima para baixo** e executa **só a primeira que for verdadeira**. Depois disso ele pula o grupo `if`/`elif`/`else` inteiro. Mesmo que `75 >= 50` também seja verdade, "Regular" nunca aparece, porque o Python já encontrou uma resposta.

### Dois ifs não são a mesma coisa que if/elif

Essa é uma fonte muito comum de bugs (erros no programa). Compare:

```python
nivel = "erro"

if nivel == "erro":
    print("Algo deu errado")
if nivel == "erro" or nivel == "aviso":
    print("Confira os registros")
```

Saída:

```text
Algo deu errado
Confira os registros
```

Dois `if` separados são duas perguntas separadas. O Python faz as duas, então os dois blocos podem executar.

```python
nivel = "erro"

if nivel == "erro":
    print("Algo deu errado")
elif nivel == "erro" or nivel == "aviso":
    print("Confira os registros")
```

Saída:

```text
Algo deu errado
```

Com `elif`, elas viram **uma** decisão só. Assim que a primeira combina, o resto é pulado.

Regra prática: se só **uma** das opções deve acontecer, use `if`/`elif`/`else`.

### in: está dentro?

A palavra `in` confere se uma coisa está dentro de outra. Funciona com texto e, como você vai ver na próxima aula, com listas.

```python
print("a" in "banana")
print("z" in "banana")
print("nan" in "banana")
```

Saída:

```text
True
False
True
```

```python
email = "ana@exemplo.com"

if "@" in email:
    print("Parece um e-mail.")
else:
    print("Isso não é um e-mail.")
```

Saída:

```text
Parece um e-mail.
```

Você também pode usar `not in` ("não está em"):

```python
senha = "girassol"

if "1" not in senha:
    print("Sua senha deveria ter um número.")
```

Saída:

```text
Sua senha deveria ter um número.
```

### and, or, not: combinando condições

| Palavra | Verdadeiro quando... | Exemplo |
|---|---|---|
| `and` ("e") | os **dois** lados são verdadeiros | `idade >= 18 and tem_ingresso` |
| `or` ("ou") | **pelo menos um** lado é verdadeiro | `dia == "sábado" or dia == "domingo"` |
| `not` ("não") | a condição é falsa (ele inverte) | `not esta_chovendo` |

```python
idade = 25
tem_ingresso = True

if idade >= 18 and tem_ingresso:
    print("Pode entrar.")
```

Saída:

```text
Pode entrar.
```

```python
dia = "domingo"

if dia == "sábado" or dia == "domingo":
    print("Fim de semana!")
else:
    print("Dia útil.")
```

Saída:

```text
Fim de semana!
```

```python
esta_chovendo = False

if not esta_chovendo:
    print("Vamos caminhar.")
```

Saída:

```text
Vamos caminhar.
```

### O bug clássico do `or`

Este código parece certo quando você lê em voz alta, mas está errado:

```python
dia = "segunda"

if dia == "sábado" or "domingo":
    print("Fim de semana!")
```

Saída:

```text
Fim de semana!
```

Segunda não é fim de semana, então por que apareceu? O Python lê a condição como duas partes separadas:

- `dia == "sábado"` é `False`
- `"domingo"` sozinho... é só um texto. E o Python trata qualquer texto que não esteja vazio como "verdadeiro o bastante".

Então a condição inteira vira `False or "domingo"`, que conta como verdadeiro. A correção é **repetir a comparação** dos dois lados:

```python
dia = "segunda"

if dia == "sábado" or dia == "domingo":
    print("Fim de semana!")
else:
    print("Dia útil.")
```

Saída:

```text
Dia útil.
```

## Erros comuns

### Usar `=` no lugar de `==`

<!-- error -->
```python
temperatura = 30
if temperatura = 30:
    print("Quente")
```

```text
    if temperatura = 30:
       ^^^^^^^^^^^^^^^^
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
```

As mensagens de erro do Python vêm em inglês. Esta diz: "sintaxe inválida. Talvez você quisesse `==` ou `:=` no lugar de `=`?". `=` guarda um valor; ele não sabe fazer perguntas. O próprio Python sugere a correção. Use `==`:

```python
temperatura = 30
if temperatura == 30:
    print("Quente")
```

Saída:

```text
Quente
```

### Esquecer os dois-pontos

<!-- error -->
```python
idade = 20
if idade >= 18
    print("Adulto")
```

```text
    if idade >= 18
                  ^
SyntaxError: expected ':'
```

"Esperava `:`". Toda linha de `if`, `elif` e `else` termina com `:`. A correção é `if idade >= 18:`.

### Esquecer de indentar

<!-- error -->
```python
idade = 20
if idade >= 18:
print("Adulto")
```

```text
    print("Adulto")
    ^^^^^
IndentationError: expected an indented block after 'if' statement on line 2
```

"Esperava um bloco indentado depois do `if` da linha 2". Depois de um `:`, o Python espera pelo menos uma linha indentada. Mova o `print` 4 espaços para a direita.

### Maiúsculas e minúsculas

```python
resposta = "Sim"

if resposta == "sim":
    print("Ótimo!")
else:
    print("Tudo bem, fica para depois.")
```

Saída:

```text
Tudo bem, fica para depois.
```

Nenhum erro, mas o resultado está errado: `"Sim"` não é igual a `"sim"`. Uma correção comum é passar o texto para minúsculas antes, com `.lower()`:

```python
resposta = "Sim"

if resposta.lower() == "sim":
    print("Ótimo!")
else:
    print("Tudo bem, fica para depois.")
```

Saída:

```text
Ótimo!
```

### O atalho do `or`

Escrever `if x == "a" or "b":` dá sempre verdadeiro. Escreva `if x == "a" or x == "b":`. (Veja "O bug clássico do `or`" acima.)

## Exercícios

### Preveja a saída

Leia o código e anote o que ele imprime **antes** de rodar. Depois rode para conferir.

#### Exercício 1: Tamanho do café

```python
tamanho = "grande"

if tamanho == "pequeno":
    print("Fica 3 reais.")
elif tamanho == "médio":
    print("Fica 4 reais.")
else:
    print("Fica 5 reais.")
```

<details>
<summary>Ver resposta</summary>

```text
Fica 5 reais.
```

`tamanho` é `"grande"`. Não é `"pequeno"` nem `"médio"`, então o Python cai no `else`.

</details>

#### Exercício 2: Dois ifs

```python
estoque = 0

if estoque == 0:
    print("Sem estoque")
if estoque < 5:
    print("Pedir mais")
print("Pronto")
```

<details>
<summary>Ver resposta</summary>

```text
Sem estoque
Pedir mais
Pronto
```

São dois `if` separados, então o Python confere os dois. `0 == 0` é verdade e `0 < 5` também. `Pronto` está fora dos dois blocos, então sempre aparece.

</details>

#### Exercício 3: True ou False?

```python
print(7 >= 7)
print("gato" in "agatoado")
print(not (3 > 1))
print(10 != 10 or 2 < 3)
```

<details>
<summary>Ver resposta</summary>

```text
True
True
False
True
```

- `7 >= 7`: 7 é igual a 7, então "maior ou igual" é verdade.
- `"gato"` aparece dentro de "a**gato**ado".
- `3 > 1` é verdade, e o `not` inverte para falso.
- `10 != 10` é falso, mas `2 < 3` é verdade, e o `or` só precisa de um lado.

</details>

### Conserte o bug

#### Exercício 4: Verificador de fim de semana

Este programa imprime "Fim de semana!" até numa terça-feira. Encontre o problema e corrija.

<!-- no-verify -->
```python
dia = "terça"

if dia == "sábado" or "domingo":
    print("Fim de semana!")
else:
    print("Dia útil.")
```

<details>
<summary>Dica</summary>

Leia a condição em voz alta do jeito que o Python lê: duas partes separadas, ligadas por `or`.

</details>

<details>
<summary>Ver resposta</summary>

```python
dia = "terça"

if dia == "sábado" or dia == "domingo":
    print("Fim de semana!")
else:
    print("Dia útil.")
```

Saída:

```text
Dia útil.
```

`"domingo"` sozinho é um texto não vazio, que conta como verdadeiro. Você precisa repetir `dia ==` do lado direito do `or`.

</details>

#### Exercício 5: Só uma mensagem

Este programa deveria imprimir **uma** mensagem só, mas para um preço de 150 ele imprime duas. Corrija.

<!-- no-verify -->
```python
preco = 150

if preco > 100:
    print("Caro")
if preco > 50:
    print("Médio")
else:
    print("Barato")
```

<details>
<summary>Ver resposta</summary>

```python
preco = 150

if preco > 100:
    print("Caro")
elif preco > 50:
    print("Médio")
else:
    print("Barato")
```

Saída:

```text
Caro
```

Trocar o segundo `if` por `elif` transforma as duas perguntas em uma decisão só. Apenas a primeira condição verdadeira executa.

</details>

### Escreva você

#### Exercício 6: Par ou ímpar

Crie uma variável `numero` com qualquer número inteiro. Imprima `"par"` se ele for par e `"ímpar"` se for ímpar.

<details>
<summary>Dica</summary>

O operador `%` dá o resto de uma divisão. `7 % 2` é `1`, `8 % 2` é `0`. Números pares têm resto 0 quando divididos por 2.

</details>

<details>
<summary>Ver resposta</summary>

```python
numero = 7

if numero % 2 == 0:
    print("par")
else:
    print("ímpar")
```

Saída:

```text
ímpar
```

</details>

#### Exercício 7: Frete grátis

Uma loja dá frete grátis para pedidos de 50 reais ou mais. Crie uma variável `total` e imprima `"Frete grátis!"` ou `"O frete custa 8 reais."`. No segundo caso, imprima também quanto falta para o frete ficar grátis, usando uma f-string.

<details>
<summary>Ver resposta</summary>

```python
total = 42

if total >= 50:
    print("Frete grátis!")
else:
    print("O frete custa 8 reais.")
    print(f"Faltam {50 - total} reais para o frete grátis.")
```

Saída:

```text
O frete custa 8 reais.
Faltam 8 reais para o frete grátis.
```

Repare que `>=` é o operador certo aqui: um pedido de exatamente 50 reais deve ganhar frete grátis.

</details>

#### Exercício 8: Estado da água

Crie uma variável `temperatura` (em graus Celsius). Imprima:

- `"gelo"` se for 0 ou menos
- `"água"` se estiver entre 1 e 99
- `"vapor"` se for 100 ou mais

<details>
<summary>Ver resposta</summary>

```python
temperatura = 100

if temperatura <= 0:
    print("gelo")
elif temperatura < 100:
    print("água")
else:
    print("vapor")
```

Saída:

```text
vapor
```

Como o `elif` só é conferido quando a primeira condição deu falso, você não precisa escrever `temperatura > 0 and temperatura < 100`. Quando o Python chega no `elif`, ele já sabe que a temperatura está acima de 0.

</details>

## Revisão

Estes exercícios trazem de volta ideias do [módulo 01](../01-primeiros-passos/README.md).

#### Revisão 1: Misturando tipos

O que isto imprime?

```python
idade = 39
print(f"Ano que vem vou ter {idade + 1} anos.")
print("Ano que vem vou ter " + str(idade + 1) + " anos.")
```

<details>
<summary>Ver resposta</summary>

```text
Ano que vem vou ter 40 anos.
Ano que vem vou ter 40 anos.
```

O mesmo resultado de dois jeitos. A f-string calcula `idade + 1` dentro das chaves e transforma em texto para você. Com `+`, é você quem precisa converter o número em texto com `str()`.

</details>

#### Revisão 2: Nome longo

Escreva um programa com uma variável `nome`. Se o nome tiver mais de 6 letras, imprima `"<nome> é um nome longo"`, senão imprima `"<nome> é um nome curto"`.

<details>
<summary>Dica</summary>

A função pronta `len()` diz quantos caracteres um texto tem.

</details>

<details>
<summary>Ver resposta</summary>

```python
nome = "Gabriela"

if len(nome) > 6:
    print(f"{nome} é um nome longo")
else:
    print(f"{nome} é um nome curto")
```

Saída:

```text
Gabriela é um nome longo
```

</details>

## Resumo

- `True` e `False` são valores do tipo `bool`. Comparações como `5 > 3` produzem esses valores.
- `=` guarda um valor; `==` pergunta "é igual?".
- `if` executa o seu bloco indentado só quando a condição é verdadeira. `else` cobre todos os outros casos. `elif` acrescenta mais caminhos.
- Em `if`/`elif`/`else`, só a **primeira** condição verdadeira executa. Dois `if` separados podem executar os dois.
- `and` precisa dos dois lados verdadeiros, `or` precisa de um, `not` inverte. Sempre escreva a comparação completa dos dois lados do `or`.

## Se você travar

- **`SyntaxError: expected ':'`**: falta o dois-pontos no fim da linha do `if`, `elif` ou `else`.
- **`IndentationError: expected an indented block`**: a linha depois dos dois-pontos precisa começar com 4 espaços. Releia [Indentação não é enfeite](#indentação-não-é-enfeite) se isso continuar acontecendo.
- **`SyntaxError: invalid syntax` num `if` com um `=` só**: você escreveu `=` (guardar) onde precisava de `==` (comparar).
- **Aparece a mensagem errada, sem erro nenhum**: imprima os valores logo antes do `if` (`print(idade)`) para ver o que o Python está realmente comparando. Atenção a `"Ana"` vs `"ana"` e a números guardados como texto.
- Ainda não deu certo? Siga os passos de [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Você pode seguir para a próxima aula se consegue, sem olhar:

- [ ] Explicar a diferença entre `=` e `==`
- [ ] Escrever de memória um `if`/`elif`/`else` com três caminhos
- [ ] Dizer por que dois `if` seguidos podem executar os dois, mas `if`/`elif` executa só um

<!-- nav:start -->

---

[← Anterior: 02 · Decisões e repetições](README.md) · [Índice](../README.md) · [Próxima: Listas: muitos valores num lugar só →](02-listas.md)

<!-- nav:end -->
