# 06. Leia o código primeiro

Explique um programa linha por linha em comentários, preveja o que ele mostra e só depois rode.

**Você vai praticar:** ler código, comentários, listas, `for`, funções, `return`, chamar vs só mencionar uma função

**Dificuldade:** ★★☆

**Faça depois do:** [módulo 03 · Funções](../03-funcoes/README.md)

## A tarefa

1. Crie `leia_o_codigo.py` e copie o programa abaixo para dentro dele. **Não rode ainda.**
2. Em cima de **cada** linha, escreva um comentário com as suas palavras dizendo o que aquela linha faz.
3. No final do arquivo, escreva um comentário com a sua previsão: exatamente o que vai aparecer no terminal, linha por linha.
4. Salve e rode. Compare com a sua previsão.
5. Para cada linha que você errou, acrescente um comentário explicando o que aconteceu de verdade.

<!-- no-verify -->
```python
precos = [10, 25, 5]
total = 0
for preco in precos:
    total = total + preco
mensagem = f"Total: {total}"
print(mensagem)

def dobro(numero):
    return numero * 2

print(dobro(total))
print(dobro)
```

## Como deve ficar

Seu arquivo vai ter um comentário em cima de cada linha, assim (aqui, para uma linha de código diferente):

```text
# Cria uma variável chamada cidade e guarda nela o texto "Lisboa"
cidade = "Lisboa"
```

E, no final, a sua previsão:

```text
# Minha previsão:
# linha 1: ...
# linha 2: ...
# linha 3: ...
```

A saída de verdade aparece quando você roda. É esse o momento de comparar.

## Dicas

<details>
<summary>Dica 1</summary>

No `for`, faça o papel do computador: anote num papel o valor de `total` depois de cada volta.

</details>

<details>
<summary>Dica 2</summary>

Nada do que está dentro do `def` roda quando o Python lê a definição. Só roda quando a função é chamada.

</details>

<details>
<summary>Dica 3</summary>

Olhe com atenção para a última linha: `dobro` está sem parênteses. Sem `()`, a função é só mencionada, não chamada. A aula [Funções prontas](../01-primeiros-passos/03-funcoes-prontas.md) mostra o que o Python mostra nesse caso.

</details>

## Confira seu trabalho

- [ ] Todas as linhas têm um comentário escrito **antes** de rodar.
- [ ] Você escreveu uma previsão para cada linha da saída.
- [ ] Você explicou num comentário a diferença entre `dobro(total)` e `dobro`.

## Vá além

- Coloque o `20` na lista e preveja a nova saída antes de rodar.
- Troque `return numero * 2` por `print(numero * 2)`. Preveja, rode e explique o que mudou na saída.

<!-- nav:start -->

---

[← Anterior: 05. Função de saudação](05-funcao-de-saudacao.md) · [Índice](../README.md) · [Próxima: 07. Uma função que devolve um valor →](07-funcao-que-retorna.md)

<!-- nav:end -->
