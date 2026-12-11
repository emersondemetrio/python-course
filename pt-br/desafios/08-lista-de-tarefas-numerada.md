# 08. Lista de tarefas numerada

Mostre uma lista de tarefas numerada a partir do 1, do jeito que a gente escreve listas no papel.

**Você vai praticar:** listas, `for`, `enumerate` com `start=1`, `len`, f-strings

**Dificuldade:** ★★☆

**Faça depois do:** [módulo 02 · Decisões e repetições](../02-decisoes-e-repeticoes/README.md)

## A tarefa

Crie `tarefas.py`.

1. Crie uma lista `tarefas` com quatro itens: `comprar pão`, `regar as plantas`, `ligar para a mãe`, `estudar Python`.
2. Mostre o título `PARA FAZER HOJE`.
3. Use um `for` com `enumerate` para mostrar cada tarefa com o seu número, **começando do 1**.
4. No final, mostre quantas tarefas existem, usando `len`.

## Como deve ficar

```text
PARA FAZER HOJE
1. comprar pão
2. regar as plantas
3. ligar para a mãe
4. estudar Python
Total: 4 tarefas
```

## Dicas

<details>
<summary>Dica 1</summary>

O `enumerate` entrega duas coisas a cada volta: a posição e o item. Por isso o `for` precisa de dois nomes de variável: `for numero, tarefa in ...`.

</details>

<details>
<summary>Dica 2</summary>

Por padrão, a contagem começa do 0. `enumerate(tarefas, start=1)` começa do 1.

</details>

<details>
<summary>Dica 3</summary>

O último `print` não pode ter recuo, senão ele roda uma vez para cada tarefa.

</details>

## Confira seu trabalho

- [ ] Os números começam do 1.
- [ ] Acrescentar uma quinta tarefa na lista atualiza a lista e o total, sem mudar mais nada.
- [ ] O `Total` aparece uma vez só.

## Vá além

- Acrescente uma tarefa com `tarefas.append(...)` depois de criar a lista, e rode de novo.
- Mostre só a primeira e a última tarefa, usando as posições `[0]` e `[-1]`.

<!-- nav:start -->

---

[← Anterior: 07. Uma função que devolve um valor](07-funcao-que-retorna.md) · [Índice](../README.md) · [Próxima: 09. Convites de festa →](09-convites-de-festa.md)

<!-- nav:end -->
