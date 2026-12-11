# 12 · Projeto final: Atanor

> **Em uma frase:** o Atanor é um gerenciador de ateliê de cerâmica que você constrói aos pouquinhos durante o curso: ele registra as suas peças de cerâmica, acompanha cada uma pela vida inteira, da argila molhada ao esmalte pronto, e sugere o que fazer a seguir.

O nome vem do *atanor*, o forno que os antigos alquimistas mantinham aceso por dias. O forno de cerâmica é a versão moderna dele. Durante o curso todo você aprendeu um ofício numa bancada; é aqui que tudo o que você aprendeu vai para o fogo e sai como uma peça só, pronta.

**Tempo:** cerca de 20 horas no total, espalhadas pelo curso · **Você precisa de:** o módulo [04 · Arquivos](../04-arquivos/README.md) para começar; cada marco diz de qual módulo precisa

## Por que este projeto

Aprender uma linguagem com exercícios pequenos é bom, mas as coisas só grudam quando você usa para construir algo que importa para você. O Atanor cresce junto com você:

- Depois do módulo 04, ele é um script minúsculo que escreve linhas num arquivo de texto.
- Depois do módulo 11, ele é um programa de verdade, com banco de dados, página web e sugestões de IA.

Cada marco usa **só** o que você já aprendeu até ali. Você vai reescrever partes dele mais de uma vez. Isso é normal: programadores profissionais reescrevem código o tempo todo quando aprendem um jeito melhor.

## O que o sistema pronto faz

- **Cataloga as peças.** Cada peça tem nome, argila, técnica, esmalte, temperatura de queima, notas e a data em que foi criada.
- **Acompanha o ciclo de vida.** Toda peça passa pelas mesmas etapas, sempre nesta ordem:

  ```text
  modelada → secando → biscoito → esmaltada → queima final
  ```

  | Etapa | O que quer dizer |
  |---|---|
  | `modelada` | A peça acabou de ser modelada na argila molhada. |
  | `secando` | Ela está secando devagar, em temperatura ambiente. |
  | `biscoito` | Passou pela primeira queima, a "queima de biscoito". Está dura, mas ainda porosa. |
  | `esmaltada` | Recebeu esmalte. Está esperando a segunda queima. |
  | `queima final` | A última queima terminou. A peça está pronta. |

- **Sugere o que fazer a seguir.** Primeiro com regras simples ("esta peça está secando há 8 dias, já pode ir para a queima de biscoito"), depois com um modelo de IA que lê o seu histórico e propõe ideias.

## Os marcos

Faça na ordem. Cada um diz de quais módulos você precisa antes.

| # | Marco | Precisa de | Tempo | O que você constrói |
|---|---|---|---|---|
| 1 | [Um arquivo de texto](01-arquivo-de-texto.md) | Módulos 00 a 04 | ~1,5 h | O `atanor.py` pede uma peça e guarda como uma linha no `pecas.txt` |
| 2 | [Um repositório](02-repositorio.md) | Módulo 05 | ~1 h | O projeto vai para o Git e para o seu GitHub |
| 3 | [Registros em JSON](03-registros-em-json.md) | Módulo 06 | ~2 h | Cada peça vira um dicionário guardado no `pecas.json`, com uma etapa |
| 4 | [Módulos e testes](04-modulos-e-testes.md) | Módulo 07 | ~2,5 h | O código é dividido num pacote, com erros tratados e testes |
| 5 | [A classe Peca](05-classe-peca.md) | Módulo 08 | ~2 h | Um objeto `Peca` que conhece o histórico das suas etapas |
| 6 | [SQLite](06-sqlite.md) | Módulo 09 | ~2,5 h | Os dados saem do JSON e vão para um banco de dados de verdade |
| 7 | [Uma API web](07-api-web.md) | Módulo 10 | ~3,5 h | Uma API com Flask e uma página feita com HTML, CSS e JavaScript |
| 8 | [Sugestões](08-sugestoes.md) | Módulo 11 | ~3,5 h | Sugestões por regras, depois sugestões de IA |

Você não precisa esperar o fim do curso: faça o marco 1 logo depois do módulo 04, o marco 2 logo depois do módulo 05, e assim por diante.

## O programa pronto, pasta por pasta

É aqui que você vai chegar no fim. Não crie isso agora: o projeto cresce um marco de cada vez.

```text
atanor/
├── README.md              # o que é o programa e como rodar
├── pyproject.toml         # dados do projeto e bibliotecas (flask, anthropic; pytest e ruff para desenvolvimento)
├── uv.lock                # versões exatas das bibliotecas, escrito pelo uv
├── .gitignore             # arquivos que o Git deve ignorar (banco de dados, ambiente virtual...)
├── main.py                # o menu no terminal (marco 4)
├── app.py                 # o servidor web (marco 7)
├── atanor/                # o pacote com a lógica de verdade
│   ├── __init__.py
│   ├── peca.py            # a classe Peca (marco 5)
│   ├── armazenamento.py   # guardar e carregar (JSON, depois SQLite)
│   └── sugestoes.py       # regras e IA (marco 8)
├── static/
│   ├── index.html         # a página que você abre no navegador
│   ├── style.css
│   └── app.js
└── tests/
    ├── test_peca.py
    └── test_sugestoes.py
```

## Como trabalhar

1. **Um marco de cada vez.** Leia o guia inteiro antes de escrever código.
2. **Tente cada passo antes de abrir a resposta.** As respostas estão escondidas de propósito. Ficar travado 10 minutos faz parte do aprendizado. Ficar travado uma hora é sinal para fazer uma pausa e seguir [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).
3. **Rode o programa depois de cada passo.** Passos pequenos deixam os erros fáceis de achar.
4. **Do marco 2 em diante, tudo mora no seu próprio repositório no GitHub.** No fim de cada marco, faça um commit. O seu histórico de commits vira um diário de tudo o que você aprendeu.
5. **Os desafios extras são opcionais.** Faça se tiver energia. Pule se não tiver.

## Você terminou o curso quando

- [ ] O Atanor roda no seu navegador com `uv run app.py`, e as suas peças sobrevivem quando você desliga e liga de novo.
- [ ] `uv run pytest` passa.
- [ ] O seu repositório no GitHub tem um commit (ou mais) por marco, e nenhum dado pessoal ou chave de API.
- [ ] Você consegue explicar, com as suas palavras, o que cada arquivo do projeto faz.

<!-- nav:start -->

---

[← Anterior: Prompts](../11-ia/03-prompts.md) · [Índice](../README.md) · [Próxima: Marco 1: Um arquivo de texto →](01-arquivo-de-texto.md)

<!-- nav:end -->
