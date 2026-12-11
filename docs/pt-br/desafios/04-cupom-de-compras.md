# 04. Cupom de compras

Mostre um pequeno cupom de loja, com os preços, o total e o troco.

**Você vai praticar:** `float`, contas, f-strings, variáveis

**Dificuldade:** ★☆☆

**Faça depois do:** [módulo 01 · Primeiros passos](../01-primeiros-passos/README.md)

## A tarefa

Crie `cupom.py`.

1. Crie três variáveis com preços: o pão custa `8.5`, o leite custa `4.75` e o café custa `22.0`.
2. Crie uma variável `total` que soma os três preços. Deixe o Python fazer a conta: não digite `35.25` à mão.
3. Mostre o cupom abaixo usando f-strings.
4. A pessoa pagou com `50.0`. Mostre o troco, calculado pelo Python.

Use nomes de variável sem acento: `pao` e `cafe`.

## Como deve ficar

```text
CUPOM
Pão:   R$ 8.5
Leite: R$ 4.75
Café:  R$ 22.0
Total: R$ 35.25
Pago com R$ 50.0, troco: R$ 14.75
```

## Dicas

<details>
<summary>Dica 1</summary>

Números com casa decimal são do tipo `float`. No Python, o separador decimal é o ponto: `4.75`, nunca `4,75`.

</details>

<details>
<summary>Dica 2</summary>

Você pode fazer contas direto dentro das chaves de uma f-string: `f"{a - b}"`.

</details>

<details>
<summary>Dica 3</summary>

Os espaços depois de `Pão:`, `Leite:` e `Café:` são só texto dentro das aspas, para alinhar os preços.

</details>

## Confira seu trabalho

- [ ] `35.25` e `14.75` foram calculados pelo Python, não digitados.
- [ ] Os preços ficam alinhados numa coluna.
- [ ] Mudar o preço do leite muda o total e o troco sozinhos.

## Vá além

- Coloque um quarto item no cupom.
- Acrescente uma linha `Itens: 3`, em que o 3 vem de uma variável que você criou, e não está digitado no texto.

<!-- nav:start -->

---

[← Anterior: 03. Caça ao tesouro no terminal](03-caca-ao-tesouro-no-terminal.md) · [Índice](../README.md) · [Próxima: 05. Função de saudação →](05-funcao-de-saudacao.md)

<!-- nav:end -->
