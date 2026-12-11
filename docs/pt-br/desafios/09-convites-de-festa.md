# 09. Convites de festa

Escreva um convite personalizado para cada pessoa de uma lista e depois mude a lista.

**Você vai praticar:** listas, `for`, f-strings, `append`, `len`, as posições `[0]` e `[-1]`

**Dificuldade:** ★★☆

**Faça depois do:** [módulo 02 · Decisões e repetições](../02-decisoes-e-repeticoes/README.md)

## A tarefa

Crie `convites.py`.

1. Crie uma lista `convidados` com `Ana`, `Rui`, `Lia` e `Bia`.
2. Com um `for`, mostre um convite por pessoa (veja abaixo).
3. Depois do `for`, coloque o `Caio` na lista.
4. Mostre quantas pessoas estão convidadas agora.
5. Mostre a primeira e a última pessoa da lista.

## Como deve ficar

```text
Ana, venha ao meu aniversário no sábado às 20h!
Rui, venha ao meu aniversário no sábado às 20h!
Lia, venha ao meu aniversário no sábado às 20h!
Bia, venha ao meu aniversário no sábado às 20h!
Agora são 5 convidados.
O primeiro convidado é Ana e o último é Caio.
```

## Dicas

<details>
<summary>Dica 1</summary>

O texto do convite é o mesmo para todo mundo; só o nome muda. Um único `print` dentro do `for` resolve.

</details>

<details>
<summary>Dica 2</summary>

`convidados.append("Caio")` coloca um item no fim da lista.

</details>

<details>
<summary>Dica 3</summary>

A posição `0` é o primeiro item. A posição `-1` é sempre o último, não importa o tamanho da lista.

</details>

## Confira seu trabalho

- [ ] O Caio não recebeu convite (ele entrou na lista depois do `for`). Você consegue explicar por quê?
- [ ] Você usou `[-1]` em vez de contar a posição do último convidado.
- [ ] O número 5 vem do `len`.

## Vá além

- Passe o `append` para **antes** do `for`. O que muda?
- Transforme o convite numa função `convidar(nome)` e chame ela dentro do `for`.

<!-- nav:start -->

---

[← Anterior: 08. Lista de tarefas numerada](08-lista-de-tarefas-numerada.md) · [Índice](../README.md) · [Próxima: 10. Conserte meu programa →](10-conserte-meu-programa.md)

<!-- nav:end -->
