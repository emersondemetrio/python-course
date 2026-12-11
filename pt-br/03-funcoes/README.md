# 03 · Funções

No módulo anterior, os seus programas aprenderam a decidir e a repetir. Agora eles aprendem a se **organizar**. Uma função é um pedaço de código com nome, que você escreve uma vez e usa quantas vezes quiser.

Pense numa função como uma receita no caderno do ateliê: você anota os passos uma vez, dá um nome à receita e, dali em diante, só diz o nome. Funções também são o jeito como programadores pensam. Em vez de uma lista comprida de instruções, um programa vira um conjunto de passos pequenos e com nome: `ler_arquivo`, `calcular_total`, `mostrar_menu`. Cada um faz um trabalho só.

Este módulo também ensina a **ler erros**. Todo programador, de qualquer nível, vê erros o dia inteiro. A diferença é que quem tem experiência lê com calma, porque as mensagens de erro dizem exatamente onde olhar.

## O que você vai aprender

- Como definir uma função e como chamar (e por que essas são coisas diferentes)
- A diferença entre **parâmetro** e **argumento**
- A diferença entre `return` e `print`, a ideia mais importante deste módulo
- Onde as variáveis "moram" (escopo), e por que as funções devem receber e devolver valores
- Como organizar um programa com uma função `main()`
- Como ler um traceback e achar a linha que causou o problema
- Como usar o depurador do editor para ver o código executar passo a passo

## Aulas, em ordem

| # | Aula | O que ela cobre | Tempo |
|---|---|---|---|
| 1 | [Funções](01-funcoes.md) | `def`, chamar, parâmetros e argumentos, valores padrão, `return` vs `print`, `None` | 90 a 120 min |
| 2 | [Escopo](02-escopo.md) | Variáveis locais e globais, passar valores para dentro e para fora, `main()` | 60 min |
| 3 | [Lendo erros](03-lendo-erros.md) | Tracebacks, os erros mais comuns, depurar com print, o depurador | 60 a 90 min |

**O módulo inteiro:** cerca de 4 horas. Não tenha pressa na primeira aula: ela é a base de tudo o que vem depois.

## Como estudar este módulo

1. Na primeira aula, não corra na seção **return vs print**. Leia, rode e explique em voz alta (para você, para alguém ou para uma planta). Se você consegue explicar, entendeu.
2. Quando um exercício quebrar, **leia o erro antes de olhar o código**. Praticar esse hábito é metade deste módulo.
3. Como sempre: digite os exemplos, tente os exercícios antes de abrir as respostas, copie o Resumo para as suas anotações e termine cada aula com o Checkpoint.

## Você está pronto para o próximo módulo quando consegue...

- [ ] Explicar a diferença entre definir uma função e chamar
- [ ] Apontar o parâmetro e o argumento em `cumprimentar("Ana")` e no `def` dela
- [ ] Explicar, com as suas palavras, a diferença entre `return` e `print`
- [ ] Explicar por que uma função sem `return` devolve `None`
- [ ] Escrever uma função que recebe dois valores e devolve um resultado, sem olhar um exemplo
- [ ] Organizar um programinha com uma função `main()` que chama as outras
- [ ] Ler um traceback e dizer em qual linha está o problema e que tipo de problema é
- [ ] Colocar um breakpoint no editor e executar uma função passo a passo

<!-- nav:start -->

---

[← Anterior: Repetições: fazendo de novo e de novo](../02-decisoes-e-repeticoes/03-repeticoes.md) · [Índice](../README.md) · [Próxima: Funções: dando nome a um trabalho →](01-funcoes.md)

<!-- nav:end -->
