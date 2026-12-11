# 14. Contador de letras

Conte os caracteres, uma letra específica e as palavras de uma frase, usando um `for` sobre um texto.

**Você vai praticar:** percorrer um texto, `if`, contadores, `len`, f-strings

**Dificuldade:** ★★★

**Faça depois do:** [módulo 02 · Decisões e repetições](../02-decisoes-e-repeticoes/README.md)

## A tarefa

Crie `contador.py`.

1. Crie uma variável `frase` com o texto `o gato sentou no tapete`.
2. Crie uma variável `letra` com o texto `a`.
3. Mostre quantos caracteres a frase tem (os espaços também contam).
4. Percorra a frase um caractere por vez e conte quantas vezes a `letra` aparece. Mostre o resultado.
5. Conte as palavras. Ainda não existe uma ferramenta pronta para isso: pense no que separa as palavras na frase.

## Como deve ficar

```text
A frase tem 23 caracteres.
A letra 'a' aparece 2 vezes.
Ela tem 5 palavras.
```

## Dicas

<details>
<summary>Dica 1</summary>

O `for` também funciona com texto: `for caractere in frase:` entrega um caractere por volta.

</details>

<details>
<summary>Dica 2</summary>

Aspas simples podem ficar dentro de aspas duplas sem problema: `f"A letra '{letra}' ..."`.

</details>

<details>
<summary>Dica 3</summary>

Conte os espaços. Quantas palavras existem para cada espaço? Teste no papel com uma frase curta, como `bom dia`.

</details>

## Confira seu trabalho

- [ ] O número de caracteres vem do `len`, não de uma contagem feita à mão.
- [ ] Mudar a `letra` para `o` dá uma contagem diferente, sem mudar mais nada.
- [ ] A sua contagem de palavras funciona para outra frase também (teste com uma sua).

## Vá além

- Transforme a contagem de letras numa função `contar_letra(texto, letra)` que devolve o número.
- Conte `O` em `O gato` e depois `o`. Dá o mesmo resultado? Por quê?

<!-- nav:start -->

---

[← Anterior: 13. Receita em escala](13-receita-em-escala.md) · [Índice](../README.md) · [Próxima: 15. Diário de humor →](15-diario-de-humor.md)

<!-- nav:end -->
