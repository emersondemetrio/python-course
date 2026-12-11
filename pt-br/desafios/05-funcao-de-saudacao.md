# 05. Função de saudação

Escreva uma função uma vez e chame ela várias vezes, com nomes diferentes.

**Você vai praticar:** `def`, parâmetros, chamar uma função, f-strings

**Dificuldade:** ★☆☆

**Faça depois do:** [módulo 03 · Funções](../03-funcoes/README.md)

## A tarefa

Crie `saudacoes.py`.

1. Defina uma função `saudar` com um parâmetro, `nome`. Ela mostra `Bom dia, <nome>! Tenha um ótimo dia.`
2. **Chame** a função três vezes, com `"Ana"`, `"Rui"` e `"Lia"`.
3. Defina uma segunda função, `saudar_periodo`, com **dois** parâmetros: `nome` e `periodo`. Ela mostra `Boa <periodo>, <nome>!`
4. Chame essa função duas vezes: Ana de tarde e Rui de noite.

## Como deve ficar

```text
Bom dia, Ana! Tenha um ótimo dia.
Bom dia, Rui! Tenha um ótimo dia.
Bom dia, Lia! Tenha um ótimo dia.
Boa tarde, Ana!
Boa noite, Rui!
```

## Dicas

<details>
<summary>Dica 1</summary>

Definir não é chamar. O bloco do `def` só ensina a função ao Python. Nada aparece na tela até você escrever `saudar("Ana")` numa linha só dela, fora da função (sem recuo).

</details>

<details>
<summary>Dica 2</summary>

`nome` é o **parâmetro** (o espaço vazio na definição). `"Ana"` é o **argumento** (o valor que você coloca nesse espaço quando chama a função).

</details>

<details>
<summary>Dica 3</summary>

Com dois parâmetros, a ordem dos argumentos importa: o primeiro valor vai para o primeiro parâmetro.

</details>

## Confira seu trabalho

- [ ] Cada função tem um único `print` dentro, mas aparecem várias linhas na tela.
- [ ] As chamadas não têm recuo.
- [ ] Você consegue apontar um parâmetro e um argumento no seu código.
- [ ] Troque os argumentos de lugar numa chamada: `saudar_periodo("noite", "Rui")`. O que acontece? Depois desfaça.

## Vá além

- Faça uma lista com cinco nomes e chame `saudar` para cada um, usando um `for`.
- Escreva uma função `despedir(nome)` e chame ela depois de cada saudação.

<!-- nav:start -->

---

[← Anterior: 04. Cupom de compras](04-cupom-de-compras.md) · [Índice](../README.md) · [Próxima: 06. Leia o código primeiro →](06-leia-o-codigo.md)

<!-- nav:end -->
