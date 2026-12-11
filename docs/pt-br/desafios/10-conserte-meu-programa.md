# 10. Conserte meu programa

Este programa tem quatro erros. O Python vai mostrar um erro de cada vez. Conserte um por um até ele rodar.

**Você vai praticar:** ler mensagens de erro, `:` e recuo, `str()`, nomes, posições de lista

**Dificuldade:** ★★☆

**Faça depois do:** [módulo 03 · Funções](../03-funcoes/README.md)

## A tarefa

1. Crie `conserte_me.py` e copie o programa abaixo exatamente como está.
2. Rode. Leia a mensagem de erro: em qual linha, e que tipo de erro?
3. Conserte **só esse** erro, salve e rode de novo.
4. Repita até o programa rodar. Você vai encontrar estes quatro erros, nesta ordem (as mensagens aparecem em inglês, porque é assim que o Python escreve):
   - `SyntaxError: expected ':'`
   - `TypeError: can only concatenate str (not "int") to str`
   - `NameError: name 'Mostrar_primeiro' is not defined. Did you mean: 'mostrar_primeiro'?`
   - `IndexError: list index out of range`
5. Em cima de cada linha que você consertou, escreva um comentário explicando o erro com as suas palavras.

<!-- no-verify -->
```python
# Este programa mostra uma pequena lista de compras.
itens = ["arroz", "feijão", "café"]
total_itens = len(itens)

print("Você tem " + total_itens + " itens")

for item in itens
    print(item)

def mostrar_primeiro(lista_de_itens):
    print("Primeiro: " + lista_de_itens[0])

Mostrar_primeiro(itens)

print(f"Último: {itens[3]}")
```

## Como deve ficar

Depois de consertar os quatro erros:

```text
Você tem 3 itens
arroz
feijão
café
Primeiro: arroz
Último: café
```

## Dicas

<details>
<summary>Dica 1</summary>

Leia o erro de baixo para cima. A última linha diz **o que** deu errado; uma linha acima dela diz **onde** (o número da linha).

</details>

<details>
<summary>Dica 2</summary>

Um `SyntaxError` faz o Python parar antes de rodar qualquer coisa. Por isso ele aparece primeiro, mesmo não estando na primeira linha.

</details>

<details>
<summary>Dica 3</summary>

O Python diferencia maiúsculas de minúsculas, e uma lista de 3 itens tem as posições 0, 1 e 2.

</details>

## Confira seu trabalho

- [ ] Você consertou um erro de cada vez, rodando depois de cada conserto.
- [ ] Cada linha consertada tem um comentário explicando o erro.
- [ ] No último erro, você conhece dois jeitos diferentes de pegar o último item.

## Vá além

- Quebre o programa de novo, de propósito, de um jeito diferente (apague uma aspa, tire um recuo) e leia o erro novo.
- Anote nas suas anotações os quatro tipos de erro e o que cada um costuma querer dizer.

<!-- nav:start -->

---

[← Anterior: 09. Convites de festa](09-convites-de-festa.md) · [Índice](../README.md) · [Próxima: 11. Dias quentes →](11-dias-quentes.md)

<!-- nav:end -->
