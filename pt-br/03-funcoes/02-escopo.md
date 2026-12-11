# Escopo: onde as variáveis moram

> **Em uma frase:** uma variável criada dentro de uma função só existe dentro daquela função, então as funções devem receber o que precisam como parâmetros e entregar os resultados com `return`.

**Tempo:** cerca de 60 minutos · **Você precisa de:** [01 · Funções](01-funcoes.md) · **Ao final você vai saber:** distinguir variáveis locais de globais, passar valores para dentro e para fora das funções e organizar um programa com `main()`

## Por que importa

Conforme os programas crescem, você vai ter muitas variáveis com nomes parecidos em lugares diferentes. Se qualquer parte do programa pudesse mudar qualquer variável, uma pequena mudança numa função poderia quebrar algo lá longe, e você nunca descobriria por quê.

**Escopo** é a regra do Python sobre qual parte do código enxerga qual variável. Entender isso ajuda você a escrever funções que são como caixas fechadas: entradas claras, saídas claras, sem surpresas.

## Analogia

Pense numa função como a **cozinha de um restaurante**.

- O que acontece na cozinha fica na cozinha. As tigelas e facas do cozinheiro (as **variáveis locais**) não aparecem no salão.
- O pedido entra por uma janelinha (os **parâmetros**), e o prato sai pela mesma janelinha (o **valor de retorno**).
- A cozinha pode olhar o cardápio pendurado na parede do salão (uma **variável global**), mas não deveria sair para rearrumar as mesas.

## A ideia, passo a passo

### Variáveis locais: nascem dentro, vivem dentro

Uma variável criada dentro de uma função é **local**. Ela nasce quando a função executa e desaparece quando a função termina.

<!-- error -->
```python
def fazer_cha():
    chaleira = "quente"
    print(f"A chaleira está {chaleira}.")

fazer_cha()
print(chaleira)
```

```text
A chaleira está quente.
Traceback (most recent call last):
    print(chaleira)
          ^^^^^^^^
NameError: name 'chaleira' is not defined
```

Dentro de `fazer_cha`, `chaleira` existe. Fora, depois que a função terminou, não existe mais. Se você precisa de um valor de dentro de uma função, **devolva** esse valor:

```python
def fazer_cha():
    chaleira = "quente"
    return chaleira

resultado = fazer_cha()
print(resultado)
```

Saída:

```text
quente
```

Parâmetros também são locais. Em `def cumprimentar(nome):`, a variável `nome` só existe enquanto `cumprimentar` está executando.

### Variáveis globais: criadas do lado de fora

Uma variável criada fora de qualquer função, no nível de cima do arquivo, é **global**. As funções conseguem **ler** essa variável:

```python
nome_da_loja = "Café da Esquina"

def receber():
    print(f"Bem-vindo ao {nome_da_loja}!")

receber()
```

Saída:

```text
Bem-vindo ao Café da Esquina!
```

### Mesmo nome, variáveis diferentes

Uma variável local pode ter o mesmo nome de uma global. Mesmo assim, são duas variáveis diferentes:

```python
mensagem = "Eu sou global"

def mostrar():
    mensagem = "Eu sou local"
    print(mensagem)

mostrar()
print(mensagem)
```

Saída:

```text
Eu sou local
Eu sou global
```

Criar `mensagem` dentro da função **não** mudou a global. Criou uma `mensagem` nova, local, que desapareceu no fim de `mostrar`.

### Mudar uma global de dentro de uma função: evite

Aqui está uma armadilha clássica:

<!-- error -->
```python
visitas = 0

def somar_visita():
    visitas = visitas + 1

somar_visita()
```

```text
    visitas = visitas + 1
              ^^^^^^^
UnboundLocalError: cannot access local variable 'visitas' where it is not associated with a value
```

"Não dá para acessar a variável local 'visitas' porque ela ainda não tem valor". Como a função **atribui** um valor a `visitas` (com `=`), o Python decide que `visitas` é uma variável local desta função. Aí, do lado direito, ele tenta ler essa `visitas` local, que ainda não tem valor.

O Python tem uma palavra-chave, `global`, que faz isso funcionar, mas programadores experientes evitam. O jeito melhor é passar o valor para dentro e devolver o valor novo:

```python
def somar_visita(visitas):
    return visitas + 1

visitas = 0
visitas = somar_visita(visitas)
visitas = somar_visita(visitas)
print(visitas)
```

Saída:

```text
2
```

Agora a função é uma caixa fechada: recebe um número, devolve um número e não depende de nada de fora.

### Por que caixas fechadas são melhores

Compare duas versões do mesmo programa.

**Versão 1:** as funções vão buscar variáveis globais.

```python
precos = [10, 20, 30]
total = 0

def calcular():
    for p in precos:
        print(p)

calcular()
print(total)
```

Saída:

```text
10
20
30
0
```

Só pelo nome e pela linha do `def`, é difícil saber do que `calcular` precisa e o que ela produz. E ela nem calcula um total.

**Versão 2:** tudo entra pelos parâmetros e sai pelo `return`.

```python
def calcular_total(precos):
    total = 0
    for p in precos:
        total += p
    return total

carrinho = [10, 20, 30]
print(calcular_total(carrinho))
print(calcular_total([5, 5]))
```

Saída:

```text
60
10
```

Só pela linha `def calcular_total(precos):`, você sabe do que ela precisa. Dá para usar com qualquer lista. Dá para testar sozinha. Esse é o hábito para construir: **valores entram pelos parâmetros, resultados saem pelo return.**

### Uma função controla o fluxo: main()

Quando um programa tem várias funções, ajuda ter **uma** função que controla o fluxo inteiro, chamando as outras na ordem. Por convenção, ela se chama `main` ("principal", em inglês).

```python
def perguntar_nome():
    return "Ana"  # num programa de verdade: input("Seu nome: ")

def montar_saudacao(nome):
    return f"Olá, {nome}! Que bom te ver de novo."

def mostrar(mensagem):
    print(mensagem)

def main():
    nome = perguntar_nome()
    saudacao = montar_saudacao(nome)
    mostrar(saudacao)

main()
```

Saída:

```text
Olá, Ana! Que bom te ver de novo.
```

Ler o `main` é como ler um sumário: perguntar o nome, montar a saudação, mostrar. Cada passo é uma função com um trabalho só, e os valores passam de uma para outra pelos `return` e pelos argumentos. Nada fica guardado em variáveis globais.

Repare que o arquivo só **define** funções, e a última linha chama `main()`. Essa única linha dá a partida em tudo.

### Uma espiada no futuro: `if __name__ == "__main__":`

Em muitos programas Python você vai ver isto no final:

```python
def main():
    print("Programa iniciado")

if __name__ == "__main__":
    main()
```

Saída:

```text
Programa iniciado
```

Por enquanto, leia assim: "se este arquivo é o que está sendo executado, chame `main()`". Isso faz diferença quando você divide um programa em vários arquivos ([módulo 07](../07-organizando-o-codigo/01-modulos.md)). Até lá, um `main()` simples no fim do arquivo está ótimo.

## Erros comuns

### Usar uma variável local fora da função dela

<!-- error -->
```python
def calcular():
    resultado = 2 + 2

calcular()
print(resultado)
```

```text
    print(resultado)
          ^^^^^^^^^
NameError: name 'resultado' is not defined
```

`resultado` só existia dentro de `calcular`. Devolva e guarde: `resultado = calcular()` (com `return 2 + 2` na função).

### Mudar uma global dentro de uma função

<!-- error -->
```python
contagem = 0

def aumentar():
    contagem += 1

aumentar()
```

```text
    contagem += 1
    ^^^^^^^^
UnboundLocalError: cannot access local variable 'contagem' where it is not associated with a value
```

Passe o valor como parâmetro e devolva o novo: `def aumentar(contagem): return contagem + 1`, e depois `contagem = aumentar(contagem)`.

### Chamar o main duas vezes, ou esquecer de chamar

Se você define `main()` mas nunca chama, o programa roda e não imprime nada. Se chama em dois lugares, tudo acontece duas vezes. Deve haver exatamente uma chamada `main()`, no fim do arquivo.

## Exercícios

### Preveja a saída

#### Exercício 1: Mesmo nome

```python
cor = "azul"

def pintar():
    cor = "vermelho"
    return cor

print(pintar())
print(cor)
```

<details>
<summary>Ver resposta</summary>

```text
vermelho
azul
```

A `cor` dentro de `pintar` é uma variável separada, local. A `cor` global nunca mudou.

</details>

#### Exercício 2: Passando valores adiante

```python
def passo_um(n):
    return n + 1

def passo_dois(n):
    return n * 10

def main():
    valor = 4
    valor = passo_um(valor)
    valor = passo_dois(valor)
    print(valor)

main()
```

<details>
<summary>Ver resposta</summary>

```text
50
```

4, depois `passo_um` dá 5, depois `passo_dois` dá 50.

</details>

#### Exercício 3: Vai quebrar?

Qual linha quebra, e com qual erro?

<!-- no-verify -->
```python
def criar_lista():
    itens = ["a", "b"]
    return len(itens)

tamanho = criar_lista()
print(tamanho)
print(itens)
```

<details>
<summary>Ver resposta</summary>

Imprime `2` e depois quebra na última linha com `NameError: name 'itens' is not defined`. `itens` é local de `criar_lista`. A função devolveu só o tamanho, e não a lista.

</details>

### Conserte o bug

#### Exercício 4: O contador

Reescreva isto para funcionar **sem** usar `global` e imprimir `3`.

<!-- no-verify -->
```python
curtidas = 0

def curtir():
    curtidas = curtidas + 1

curtir()
curtir()
curtir()
print(curtidas)
```

<details>
<summary>Ver resposta</summary>

```python
def curtir(curtidas):
    return curtidas + 1

curtidas = 0
curtidas = curtir(curtidas)
curtidas = curtir(curtidas)
curtidas = curtir(curtidas)
print(curtidas)
```

Saída:

```text
3
```

</details>

### Escreva você

#### Exercício 5: Um programinha com main

Escreva um programa com três funções e um `main`:

- `pegar_itens()` devolve a lista `["caderno", "caneta", "borracha"]`
- `formatar_itens(itens)` devolve uma lista nova com cada item numerado a partir do 1 (`"1. caderno"`)
- `mostrar(linhas)` imprime cada linha
- `main()` chama as três na ordem

<details>
<summary>Ver resposta</summary>

```python
def pegar_itens():
    return ["caderno", "caneta", "borracha"]

def formatar_itens(itens):
    linhas = []
    for numero, item in enumerate(itens, start=1):
        linhas.append(f"{numero}. {item}")
    return linhas

def mostrar(linhas):
    for linha in linhas:
        print(linha)

def main():
    itens = pegar_itens()
    linhas = formatar_itens(itens)
    mostrar(linhas)

main()
```

Saída:

```text
1. caderno
2. caneta
3. borracha
```

Cada função faz um trabalho só, e o `main` conta a história inteira em três linhas.

</details>

#### Exercício 6: Tire as globais

Este programa funciona, mas cada função depende de variáveis globais. Reescreva para que cada função receba o que precisa e devolva o resultado. A saída deve continuar a mesma.

<!-- no-verify -->
```python
nome = "Bruno"
horas = 6
valor_hora = 20
pagamento = 0

def calcular_pagamento():
    global pagamento
    pagamento = horas * valor_hora

def mostrar_pagamento():
    print(f"{nome} ganhou {pagamento} reais.")

calcular_pagamento()
mostrar_pagamento()
```

<details>
<summary>Ver resposta</summary>

```python
def calcular_pagamento(horas, valor_hora):
    return horas * valor_hora

def mensagem_de_pagamento(nome, pagamento):
    return f"{nome} ganhou {pagamento} reais."

def main():
    pagamento = calcular_pagamento(6, 20)
    print(mensagem_de_pagamento("Bruno", pagamento))

main()
```

Saída:

```text
Bruno ganhou 120 reais.
```

Agora você pode usar `calcular_pagamento` para qualquer pessoa, com quaisquer números, sem mexer em variáveis globais.

</details>

## Revisão

#### Revisão 1: return vs print de novo

Sem rodar, quantas linhas isto imprime, e quais são?

```python
def gritar(palavra):
    print(palavra.upper())

def sussurrar(palavra):
    return palavra.lower()

gritar("olá")
sussurrar("OLÁ")
print(sussurrar("TCHAU"))
```

<details>
<summary>Ver resposta</summary>

```text
OLÁ
tchau
```

Duas linhas. `gritar` imprime sozinha. A primeira chamada de `sussurrar` devolve `"olá"`, mas ninguém guarda nem imprime esse valor, então ele se perde. A última linha imprime o que `sussurrar` devolveu.

</details>

#### Revisão 2: Laço dentro de uma função

Escreva uma função `total_de_letras(palavras)` que devolve o total de letras numa lista de palavras. Teste com `["sol", "lua"]` (deve dar 6).

<details>
<summary>Ver resposta</summary>

```python
def total_de_letras(palavras):
    total = 0
    for palavra in palavras:
        total += len(palavra)
    return total

print(total_de_letras(["sol", "lua"]))
```

Saída:

```text
6
```

</details>

## Resumo

- Variáveis criadas dentro de uma função (inclusive os parâmetros) são **locais**: desaparecem quando a função termina.
- Variáveis criadas fora das funções são **globais**: as funções podem ler, mas não deveriam mudar.
- Se uma função atribui um valor a um nome, o Python trata esse nome como local, e isso causa `UnboundLocalError` quando você tenta atualizar uma global.
- Construa funções como caixas fechadas: valores entram pelos **parâmetros**, resultados saem pelo **return**.
- Uma função `main()` controla o fluxo chamando as outras na ordem; chame-a uma vez só, no fim do arquivo.

## Se você travar

- **`NameError` numa variável que você criou dentro de uma função**: essa variável é local. Ela só existe dentro da função. Devolva com `return` e guarde o resultado: `resultado = minha_funcao()`.
- **`UnboundLocalError`**: a função tenta mudar uma variável global. Passe o valor para a função como parâmetro e devolva o valor novo.
- **O `main()` não executa nada**: confira se existe uma chamada `main()` bem no fim do arquivo, sem indentação.
- Ainda não deu certo? Siga os passos de [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Você pode seguir para a próxima aula se consegue, sem olhar:

- [ ] Explicar por que uma variável criada dentro de uma função não aparece fora dela
- [ ] Reescrever uma função que muda uma global para que ela receba um parâmetro e devolva um valor
- [ ] Organizar um programinha com uma função `main()` que chama as outras

<!-- nav:start -->

---

[← Anterior: Funções: dando nome a um trabalho](01-funcoes.md) · [Índice](../README.md) · [Próxima: Lendo erros: o Python está tentando ajudar →](03-lendo-erros.md)

<!-- nav:end -->
