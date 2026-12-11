# 11 · IA

Toda oficina gostaria de ter um aprendiz que leu todos os livros do mundo, mas nunca pôs a mão no barro. É isso que um modelo de IA é: ele sabe muito sobre palavras, e nada sobre o seu trabalho, a não ser que você mostre.

Neste módulo, os seus programas aprendem a pedir ajuda a um modelo assim. Você vai entender o que um modelo de linguagem grande (LLM) realmente é, chamar um a partir do Python e escrever prompts que dão respostas úteis e previsíveis. No final, você vai saber exatamente o que o modelo recebe, o que ele devolve, quanto custa, e quando um simples `if` é uma escolha melhor do que a IA.

## O que você vai aprender

- O que é um LLM, no que ele é bom e no que é ruim, e o que tokens, custo e privacidade significam na prática.
- Como manter uma chave de API em segredo e chamar um modelo pelo Python.
- Como escrever prompts claros, pedir respostas em JSON e lê-las com segurança.
- Como decidir entre regras simples e IA, e como combinar as duas.

## Aulas, em ordem

| # | Aula | Tempo |
|---|---|---|
| 1 | [O que é um LLM](01-o-que-e-um-llm.md): como esses modelos funcionam, tokens, custo e privacidade | cerca de 45 minutos |
| 2 | [Chamando um LLM](02-chamando-um-llm.md): chaves de API, variáveis de ambiente e a sua primeira chamada | cerca de 60 minutos |
| 3 | [Prompts](03-prompts.md): prompts claros, respostas em JSON, e regras versus IA | cerca de 75 minutos |

O módulo inteiro leva cerca de 3 horas.

## Antes de começar

- Você sabe chamar uma API com o `requests` e ler JSON ([módulo 10](../10-web/02-chamando-apis.md)).
- Você sabe adicionar bibliotecas a um projeto com `uv add` e rodar código com `uv run` ([módulo 7](../07-organizando-o-codigo/03-uv-e-ruff.md)).
- Você conhece `try` e `except` ([módulo 7](../07-organizando-o-codigo/02-excecoes.md)) e funções que devolvem valores com `return` ([módulo 3](../03-funcoes/01-funcoes.md)).
- Para as aulas 2 e 3 você precisa de uma chave de API de um provedor de IA. Como criar uma está explicado passo a passo na aula 2. As chamadas custam um pouco de dinheiro a cada uso, então leia antes a parte de custo da aula 1. A aula 1, e todos os exercícios que não chamam o modelo, dá para fazer sem chave.

## Pode seguir para o projeto final quando conseguir...

- [ ] Explicar, com as suas palavras, o que um LLM faz e por que ele pode errar com toda a confiança.
- [ ] Explicar o que é um token e por que um prompt mais longo custa mais.
- [ ] Manter uma chave de API fora do seu código, usando uma variável de ambiente ou um arquivo `.env`.
- [ ] Chamar um LLM pelo Python e imprimir a resposta dele.
- [ ] Montar um prompt a partir dos seus próprios dados com uma função.
- [ ] Pedir JSON ao modelo e ler a resposta com segurança usando o `json.loads`.
- [ ] Decidir, para uma funcionalidade, se regras simples ou um LLM são a ferramenta melhor.

<!-- nav:start -->

---

[← Anterior: Criando uma API](../10-web/03-criando-uma-api.md) · [Índice](../README.md) · [Próxima: O que é um LLM →](01-o-que-e-um-llm.md)

<!-- nav:end -->
