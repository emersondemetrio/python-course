# 07 · Organizando o código

Numa oficina que cresce, chega a hora de organizar a bancada: cada ferramenta no seu lugar, um caderno com as receitas que deram certo, e o hábito de testar cada material antes de usar numa peça importante. Este módulo é essa arrumação, só que no código.

Seus programas estão ficando maiores. Quando tudo mora num arquivo comprido, fica difícil achar as coisas, difícil mudar uma parte sem quebrar outra, e difícil saber se ainda funciona. Este módulo é sobre os hábitos que programadores profissionais usam para manter o código sob controle: dividir em arquivos, lidar com erros de propósito, testar automaticamente e instalar código de outras pessoas com segurança.

Nenhum desses assuntos dá um "poder" novo aos seus programas. Eles deixam seus programas mais fáceis de crescer, e é isso que separa um script de um projeto.

## O que você vai aprender

- Como dividir seu código em vários arquivos (**módulos**) e pastas (**pacotes**), e importar de um para o outro.
- Como lidar com erros de propósito com `try` e `except`, e como avisar sobre erros com `raise`.
- Como criar um projeto, instalar bibliotecas e rodar seu código com o **uv**, e manter o código limpo com o **ruff**.
- Como escrever pequenos programas que conferem seus outros programas (**testes**), e rodar com o `pytest`.

## Lições, em ordem

| # | Lição | Tempo |
|---|---|---|
| 1 | [Módulos](01-modulos.md) | cerca de 50 min |
| 2 | [Exceções](02-excecoes.md) | cerca de 50 min |
| 3 | [uv e ruff](03-uv-e-ruff.md) | cerca de 60 min |
| 4 | [Testes](04-testes.md) | cerca de 60 min |

O módulo todo leva cerca de **4 horas**. A lição de uv e ruff tem bastante coisa para fazer no terminal: reserve um tempo sem pressa para ela.

A lição de uv e ruff vem antes da de testes de propósito: o `pytest` é uma biblioteca, e o uv é como você instala ele.

## Pode seguir para o próximo módulo quando você

- [ ] consegue mover uma função para outro arquivo e importar com `from arquivo import funcao`.
- [ ] consegue explicar para que serve o `if __name__ == "__main__":`.
- [ ] consegue capturar um erro específico, como `ValueError`, sem esconder todos os outros.
- [ ] consegue usar `raise` na sua própria função e explicar por que é melhor do que devolver um valor falso.
- [ ] consegue escrever um arquivo de testes com dois ou três testes e rodar com `pytest`.
- [ ] consegue criar um projeto com `uv init`, adicionar uma biblioteca com `uv add`, rodar código com `uv run`, e conferir e formatar com o ruff.

<!-- nav:start -->

---

[← Anterior: Compreensões](../06-estruturas-de-dados/04-compreensoes.md) · [Índice](../README.md) · [Próxima: Módulos →](01-modulos.md)

<!-- nav:end -->
