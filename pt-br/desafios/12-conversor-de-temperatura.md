# 12. Conversor de temperatura

Escreva uma função que converte Celsius para Fahrenheit e use ela numa lista de temperaturas.

**Você vai praticar:** `def`, `return`, contas, `for`, f-strings

**Dificuldade:** ★★☆

**Faça depois do:** [módulo 03 · Funções](../03-funcoes/README.md)

## A tarefa

Crie `conversor.py`.

1. Defina uma função `celsius_para_fahrenheit` com um parâmetro, `celsius`. Ela **devolve** a temperatura em Fahrenheit. A fórmula é: multiplique por 9, divida por 5 e some 32.
2. Crie uma lista com os valores `0, 25, 37, 100`.
3. Com um `for`, converta cada valor e mostre uma linha por temperatura.

## Como deve ficar

```text
0 C é 32.0 F
25 C é 77.0 F
37 C é 98.6 F
100 C é 212.0 F
```

## Dicas

<details>
<summary>Dica 1</summary>

Escreva a fórmula exatamente na ordem dada: `celsius * 9 / 5 + 32`. O Python faz `*` e `/` antes do `+`, igualzinho à matemática da escola.

</details>

<details>
<summary>Dica 2</summary>

Os resultados têm `.0` porque a divisão com `/` sempre dá um `float`. Isso é esperado.

</details>

<details>
<summary>Dica 3</summary>

Dentro do `for`: primeiro chame a função e guarde o resultado, depois mostre na tela.

</details>

## Confira seu trabalho

- [ ] A função usa `return`, não `print`.
- [ ] A água ferve a 212 F e congela a 32 F: sua saída concorda.
- [ ] Você chama a função em um lugar só (dentro do `for`).

## Vá além

- Escreva a função contrária, `fahrenheit_para_celsius` (subtraia 32, multiplique por 5 e divida por 9), e teste com 212.
- Use `round(valor, 1)` para mostrar só uma casa decimal.

<!-- nav:start -->

---

[← Anterior: 11. Dias quentes](11-dias-quentes.md) · [Índice](../README.md) · [Próxima: 13. Receita em escala →](13-receita-em-escala.md)

<!-- nav:end -->
