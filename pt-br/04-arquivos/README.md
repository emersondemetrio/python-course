# 04 · Arquivos

Todo ateliê tem um caderno: que argila foi usada, o que entrou no forno, o que saiu dele. Até agora, tudo o que os seus programas sabiam sumia no momento em que eles terminavam. Neste módulo, os seus programas ganham o próprio caderno: eles vão guardar texto em arquivos e ler de volta depois, mesmo depois de você fechar o terminal ou desligar o computador.

## O que você vai aprender

- A diferença entre o **nome** de um arquivo (um texto) e o **arquivo em si**
- Como abrir um arquivo com `open` e `with`
- Os três modos principais: ler (`"r"`), escrever (`"w"`) e acrescentar (`"a"`)
- Como ler um arquivo inteiro, ou uma linha de cada vez
- Como escrever texto e por que você precisa do `"\n"`
- O que fazer quando o arquivo ainda não existe
- Como montar um programa completo a partir de funções pequenas e uma `main()`

## Aulas (nesta ordem)

| # | Aula | Tempo |
|---|---|---|
| 1 | [Arquivos](01-arquivos.md): abrir, ler e escrever arquivos | cerca de 60 min |
| 2 | [Projeto: Notas Rápidas](02-projeto-caderno.md): um programa que guarda as suas notas num arquivo | cerca de 60 a 90 min |

O módulo inteiro leva de 2 a 3 sessões de estudo de mais ou menos 1 hora. Faça uma pausa entre as duas aulas: o projeto fica mais fácil com a primeira aula fresca na cabeça, mas com a cabeça descansada.

## Antes de começar

Você precisa estar à vontade com:

- variáveis e f-strings ([Primeiros passos](../01-primeiros-passos/README.md))
- listas e laços `for` ([Decisões e repetições](../02-decisoes-e-repeticoes/README.md))
- escrever e chamar funções com parâmetros e `return` ([Funções](../03-funcoes/README.md))

Se algum desses ainda parece frágil, volte nele antes. Arquivos usam todos eles.

## Você pode seguir para o próximo módulo quando consegue...

- [ ] Explicar, com suas palavras, por que `nome = "notas.txt"` não abre nada
- [ ] Abrir um arquivo com `with open(...) as arquivo:` sem consultar
- [ ] Dizer qual modo usar para **acrescentar** uma linha sem apagar o que já existe
- [ ] Ler um arquivo e mostrar cada linha numerada, começando do 1
- [ ] Explicar por que as linhas ficam "grudadas" quando você esquece o `"\n"`
- [ ] Terminar o programa de notas do [Projeto: Notas Rápidas](02-projeto-caderno.md) e explicar o que a `main()` faz

<!-- nav:start -->

---

[← Anterior: Lendo erros: o Python está tentando ajudar](../03-funcoes/03-lendo-erros.md) · [Índice](../README.md) · [Próxima: Arquivos →](01-arquivos.md)

<!-- nav:end -->
