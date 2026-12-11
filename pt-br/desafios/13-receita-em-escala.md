# 13. Receita em escala

Uma receita de bolo serve 4 pessoas. Escreva uma função que recalcula cada ingrediente para outro número de pessoas.

**Você vai praticar:** `def` com dois parâmetros, `return`, contas, f-strings, reaproveitar uma função

**Dificuldade:** ★★★

**Faça depois do:** [módulo 03 · Funções](../03-funcoes/README.md)

## A tarefa

A receita original (para 4 pessoas) leva: 200 g de farinha, 100 g de açúcar, 2 ovos e 250 ml de leite.

Crie `receita.py`.

1. Defina uma função `escalar(quantidade, pessoas)` que devolve a quantidade necessária para `pessoas` pessoas. Pense na conta: a receita é para 4.
2. Crie uma variável `pessoas` com o valor `6`.
3. Mostre o título e uma linha por ingrediente, chamando `escalar` para cada um.
4. Mude `pessoas` para `2` e rode de novo: todas as quantidades precisam mudar sozinhas.

## Como deve ficar

Com `pessoas = 6`:

```text
Bolo para 6 pessoas:
- 300.0g de farinha
- 150.0g de açúcar
- 3.0 ovos
- 375.0ml de leite
```

## Dicas

<details>
<summary>Dica 1</summary>

Primeiro descubra a quantidade para **uma** pessoa (divida por 4), depois multiplique pelo número de pessoas.

</details>

<details>
<summary>Dica 2</summary>

Dá para chamar uma função dentro de uma f-string: `f"- {escalar(200, pessoas)}g de farinha"`.

</details>

<details>
<summary>Dica 3</summary>

Teste a função antes de montar a receita: `escalar(200, 4)` precisa devolver `200.0`. Se não devolver, a fórmula está errada.

</details>

## Confira seu trabalho

- [ ] Para 4 pessoas, todas as quantidades ficam iguais às da receita original.
- [ ] Para 6 pessoas, a saída bate.
- [ ] Para mudar o número de pessoas, você muda **uma** linha só.

## Vá além

- Coloque os nomes dos ingredientes numa lista e as quantidades em outra, e mostre a receita com um `for` e `enumerate`.
- O que acontece com `pessoas = 3`? Quantos ovos você compraria na vida real?

<!-- nav:start -->

---

[← Anterior: 12. Conversor de temperatura](12-conversor-de-temperatura.md) · [Índice](../README.md) · [Próxima: 14. Contador de letras →](14-contador-de-letras.md)

<!-- nav:end -->
