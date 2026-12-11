# 11. Dias quentes

Percorra as temperaturas de uma semana e conte os dias quentes.

**Você vai praticar:** listas de números, `for`, `if`, comparações, uma variável contadora

**Dificuldade:** ★★☆

**Faça depois do:** [módulo 02 · Decisões e repetições](../02-decisoes-e-repeticoes/README.md)

## A tarefa

Crie `dias_quentes.py`.

1. Crie uma lista `temperaturas` com estes valores: `22, 31, 27, 35, 19, 30, 24`.
2. Crie uma variável contadora `dias_quentes` que começa em `0`.
3. Percorra a lista com um `for`. Um dia é quente quando faz **30 graus ou mais**. Para cada dia quente:
   - mostre `<temperatura> graus: dia quente!`
   - some 1 ao contador
4. Depois do `for`, mostre o total de dias quentes.

## Como deve ficar

```text
31 graus: dia quente!
35 graus: dia quente!
30 graus: dia quente!
Dias quentes nesta semana: 3
```

## Dicas

<details>
<summary>Dica 1</summary>

"30 ou mais" se escreve `>=` no Python. O 30 é quente? Confira se ele aparece na sua saída.

</details>

<details>
<summary>Dica 2</summary>

Um contador cresce quando você reatribui a ele o valor dele mesmo mais um: `contador = contador + 1`.

</details>

<details>
<summary>Dica 3</summary>

Cuidado com o recuo: o `if` fica dentro do `for`, e as duas linhas dos dias quentes ficam dentro do `if`. O `print` final fica fora de tudo.

</details>

## Confira seu trabalho

- [ ] O contador começa em 0 **antes** do `for`.
- [ ] O 30 conta como quente.
- [ ] O total aparece uma vez só.
- [ ] Mude uma temperatura da lista e confira se o total se atualiza sozinho.

## Vá além

- Conte também os dias frios (abaixo de 20), com um segundo contador.
- Mostre `Dia agradável` para os dias que não são quentes, usando `else`.

<!-- nav:start -->

---

[← Anterior: 10. Conserte meu programa](10-conserte-meu-programa.md) · [Índice](../README.md) · [Próxima: 12. Conversor de temperatura →](12-conversor-de-temperatura.md)

<!-- nav:end -->
