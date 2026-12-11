# 07. Uma função que devolve um valor

Escreva uma função que calcula algo e devolve o resultado, e depois use esse resultado em frases.

**Você vai praticar:** `def`, parâmetros, `return`, usar o valor devolvido, f-strings

**Dificuldade:** ★★☆

**Faça depois do:** [módulo 03 · Funções](../03-funcoes/README.md)

## A tarefa

Crie `precos.py`.

1. Defina uma função `preco_total` com dois parâmetros, `preco` e `quantidade`. Ela precisa **devolver** com `return` (e não mostrar na tela) o preço multiplicado pela quantidade.
2. Chame a função para calcular quanto custam 3 xícaras de 12 reais cada. Guarde o resultado numa variável `xicaras`.
3. Chame de novo para 2 pratos de 25 reais cada. Guarde o resultado em `pratos`.
4. Mostre as três frases abaixo. O último número é a soma dos dois resultados.

A função em si não pode ter nenhum `print`.

## Como deve ficar

```text
3 xícaras custam R$ 36
2 pratos custam R$ 50
Tudo custa R$ 86
```

## Dicas

<details>
<summary>Dica 1</summary>

O `return` entrega o valor de volta para quem chamou a função. Pegue esse valor numa variável: `resultado = minha_funcao(...)`.

</details>

<details>
<summary>Dica 2</summary>

Se aparecer `None` na sua saída, está faltando um `return` na função.

</details>

<details>
<summary>Dica 3</summary>

Como `xicaras` e `pratos` são números, você pode somar os dois direto dentro da f-string.

</details>

## Confira seu trabalho

- [ ] Não existe nenhum `print` dentro de `preco_total`.
- [ ] `36`, `50` e `86` foram calculados pelo Python.
- [ ] Você consegue explicar por que um `print` dentro da função não deixaria você somar os dois resultados.

## Vá além

- Escreva uma função `com_desconto(valor)` que devolve o valor menos 10. Use ela no total final.
- Chame uma função dentro da outra: `com_desconto(preco_total(12, 3))`. Qual é o resultado?

<!-- nav:start -->

---

[← Anterior: 06. Leia o código primeiro](06-leia-o-codigo.md) · [Índice](../README.md) · [Próxima: 08. Lista de tarefas numerada →](08-lista-de-tarefas-numerada.md)

<!-- nav:end -->
