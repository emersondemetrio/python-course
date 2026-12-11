# 01. Sobre mim

Guarde algumas informações sobre você em variáveis e mostre tudo em forma de frases.

**Você vai praticar:** variáveis, reatribuição, `print`, concatenação com `+`, `str()`, comentários

**Dificuldade:** ★☆☆

**Faça depois do:** [módulo 01 · Primeiros passos](../01-primeiros-passos/README.md)

## A tarefa

1. Na sua pasta `Projetos/desafios`, crie um arquivo chamado `sobre_mim.py`.
2. Na primeira linha, escreva um comentário dizendo o que o programa faz.
3. Crie quatro variáveis:
   - `nome` com o texto `"Ana"`
   - `cidade` com o texto `"Porto Alegre"`
   - `bebida` com o texto `"café"`
   - `ano` com o número `2026` (um número, não um texto: sem aspas)
4. Mostre quatro frases, juntando texto e variáveis com `+`.
5. Mude o valor de `bebida` para `"chá"` (reatribua a variável) e mostre mais uma frase.
6. Salve (`Ctrl+S`) e rode pelo terminal com `python sobre_mim.py`.

Quando funcionar, troque os valores pelo seu nome, sua cidade e sua bebida.

## Como deve ficar

```text
Meu nome é Ana
Moro em Porto Alegre
Minha bebida favorita é café
Este ano é 2026
Na verdade, hoje eu quero chá
```

## Dicas

<details>
<summary>Dica 1</summary>

Texto vai entre aspas, número não: `cidade = "Porto Alegre"`, mas `ano = 2026`.

</details>

<details>
<summary>Dica 2</summary>

O `+` só junta texto com texto. Se aparecer `TypeError: can only concatenate str (not "int") to str`, transforme o número em texto antes, com `str(ano)`.

</details>

<details>
<summary>Dica 3</summary>

O Python lê o arquivo de cima para baixo. A última frase precisa vir **depois** da linha em que você muda a `bebida`.

</details>

## Confira seu trabalho

- [ ] O arquivo tem um comentário no começo.
- [ ] `ano` é um número, não um texto.
- [ ] A saída bate, linha por linha.
- [ ] Você consegue explicar por que a última linha mostra `chá` e a terceira mostra `café`.

## Vá além

- Crie uma variável `idade` e mostre `Ano que vem vou fazer ...`, calculando o número com `+ 1`.
- Escreva `Nome = "Rui"` (com N maiúsculo) e mostre `nome`. Qual valor aparece? Por quê?

<!-- nav:start -->

---

[← Anterior: Desafios](README.md) · [Índice](../README.md) · [Próxima: 02. O mesmo resultado, de três jeitos →](02-mesmo-resultado-tres-jeitos.md)

<!-- nav:end -->
