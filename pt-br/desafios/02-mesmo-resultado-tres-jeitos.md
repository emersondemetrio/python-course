# 02. O mesmo resultado, de três jeitos

Mostre a mesma frase usando três técnicas diferentes e depois brinque com o `sep`.

**Você vai praticar:** concatenação com `+`, `str()`, f-strings, `print` com vírgulas, `sep`

**Dificuldade:** ★☆☆

**Faça depois do:** [módulo 01 · Primeiros passos](../01-primeiros-passos/README.md)

## A tarefa

Crie `tres_jeitos.py` com duas variáveis:

- `planta` com o texto `"manjericão"`
- `dias` com o número `3`

Depois:

1. Mostre `Regue o manjericão a cada 3 dias` usando **concatenação** (`+`).
2. Mostre a mesma frase usando uma **f-string**.
3. Mostre a mesma frase usando **vírgulas** dentro do `print` (vários valores).
4. Mostre as três plantas `manjericão`, `hortelã` e `alecrim` em um único `print`, separadas por ` | `.
5. Mostre as mesmas três plantas em um único `print`, cada uma na sua linha, usando o `sep` de novo.

## Como deve ficar

```text
Regue o manjericão a cada 3 dias
Regue o manjericão a cada 3 dias
Regue o manjericão a cada 3 dias
manjericão | hortelã | alecrim
manjericão
hortelã
alecrim
```

## Dicas

<details>
<summary>Dica 1</summary>

Com `+`, você precisa colocar os espaços dentro das aspas, e `dias` precisa virar texto com `str(dias)`. Com vírgulas, o `print` coloca os espaços para você.

</details>

<details>
<summary>Dica 2</summary>

Uma f-string começa com `f` antes das aspas, e as variáveis vão dentro de chaves: `f"... {planta} ..."`.

</details>

<details>
<summary>Dica 3</summary>

O `sep` decide o que vai entre os valores: `print("a", "b", sep="-")` mostra `a-b`. Uma quebra de linha se escreve `"\n"`.

</details>

## Confira seu trabalho

- [ ] As três primeiras linhas são idênticas.
- [ ] Só a versão com `+` precisou de `str()`.
- [ ] Você usou o `sep` duas vezes, com dois valores diferentes.
- [ ] Você consegue dizer qual dos três jeitos acha mais fácil de ler, e por quê.

## Vá além

- Crie uma variável `minutos = 5` e mostre `Regue o manjericão a cada 3 dias por 5 minutos` dos três jeitos.
- O que acontece com `print("manjericão", "hortelã", sep="")`? Teste e escreva a resposta num comentário.

<!-- nav:start -->

---

[← Anterior: 01. Sobre mim](01-sobre-mim.md) · [Índice](../README.md) · [Próxima: 03. Caça ao tesouro no terminal →](03-caca-ao-tesouro-no-terminal.md)

<!-- nav:end -->
