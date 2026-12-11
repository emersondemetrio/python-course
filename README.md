# Curso de Python

**Português (padrão)** · [English](README.en.md)

**Leia no site:** https://emersondemetrio.github.io/python-course/

Um curso gratuito de Python para quem nunca programou e quer aprender **sozinho**, no próprio ritmo.

Você começa entendendo o seu computador (arquivos, pastas, terminal) e termina construindo o **Atanor**: um programa de verdade para organizar um ateliê de cerâmica, com banco de dados, uma interface na web e sugestões feitas por inteligência artificial. O nome vem do forno dos antigos alquimistas, onde a matéria-prima era transformada pelo fogo. Aprender a programar é parecido: um ofício que se aprende com as mãos, um passo de cada vez.

## Para quem é

- Para quem **nunca programou** e não tem formação em computação.
- Para quem vai estudar **sem professor**: tudo o que você precisa está nas páginas, inclusive o que fazer quando travar.
- Saber um pouco de HTML, CSS ou JavaScript ajuda no módulo 10, mas não é obrigatório.

## Como usar

1. Comece pelo [índice do curso](docs/pt-br/README.md) e siga na ordem. Cada página termina com um link para a próxima.
2. **Digite os exemplos** em vez de copiar. É digitando que os dedos e a cabeça aprendem.
3. **Tente os exercícios antes de abrir a resposta.** As respostas ficam escondidas: clique em "Ver resposta" só depois de tentar de verdade.
4. Não pule o **Checkpoint** no fim de cada aula. Se não conseguir fazer o que ele pede sem olhar, releia a aula antes de seguir.
5. Travou? A aula [Quando você travar](docs/pt-br/00-conheca-seu-computador/06-quando-voce-travar.md) ensina um método para se destravar sozinho.
6. Entre um módulo e outro, faça os [desafios](docs/pt-br/desafios/README.md): exercícios sem resposta pronta, para você ganhar confiança.

## Módulos

| Módulo | O que você aprende | Tempo aproximado |
|---|---|---|
| [00 · Conheça seu computador](docs/pt-br/00-conheca-seu-computador/README.md) | Arquivos, pastas, terminal, instalar o Python e o editor | 3 a 4 horas |
| [01 · Primeiros passos](docs/pt-br/01-primeiros-passos/README.md) | Variáveis, tipos, textos, funções prontas do Python | 4 a 5 horas |
| [02 · Decisões e repetições](docs/pt-br/02-decisoes-e-repeticoes/README.md) | `if`, listas, `for` e `while` | 4 a 5 horas |
| [03 · Funções](docs/pt-br/03-funcoes/README.md) | Criar suas próprias funções, escopo, ler erros | 4 horas |
| [04 · Arquivos](docs/pt-br/04-arquivos/README.md) | Ler e escrever arquivos, um primeiro projeto | 3 horas |
| [05 · Git e GitHub](docs/pt-br/05-git-e-github/README.md) | Guardar o histórico do seu código e publicá-lo | 3 horas |
| [06 · Estruturas de dados](docs/pt-br/06-estruturas-de-dados/README.md) | Dicionários, tuplas, conjuntos, JSON | 4 horas |
| [07 · Organizando o código](docs/pt-br/07-organizando-o-codigo/README.md) | Módulos, exceções, uv, ruff, testes | 5 horas |
| [08 · Objetos](docs/pt-br/08-objetos/README.md) | Classes e herança | 3 horas |
| [09 · Bancos de dados](docs/pt-br/09-bancos-de-dados/README.md) | SQL e SQLite | 3 horas |
| [10 · Web](docs/pt-br/10-web/README.md) | Como a web funciona, APIs, Flask | 5 horas |
| [11 · IA](docs/pt-br/11-ia/README.md) | O que é um LLM, como chamar um, prompts | 3 horas |
| [12 · Projeto final: Atanor](docs/pt-br/12-projeto-final/README.md) | Tudo junto, em oito etapas | 15 a 20 horas |
| [Desafios](docs/pt-br/desafios/README.md) | Exercícios avulsos, sem resposta pronta | quando quiser |

Os tempos são estimativas para quem está começando. Levar mais tempo é normal e não é problema.

## O que você precisa

- Um computador com Windows, macOS ou Linux.
- Conexão com a internet para instalar as ferramentas. O módulo 00 explica a instalação passo a passo.
- Nenhum programa pago.

## Para quem quer contribuir

Todo exemplo de Python que mostra uma saída é conferido automaticamente: [`tools/verify.py`](tools/verify.py) roda cada exemplo e compara o que ele imprime com o que está escrito na aula. Os links de "Anterior" e "Próxima" e os índices são gerados por [`tools/nav.py`](tools/nav.py).

```bash
uv run tools/verify.py
uv run tools/nav.py
uv run ruff check
```

Para ver o site no seu computador enquanto edita: `uv run --group docs mkdocs serve`.

## Licença

[MIT](LICENSE): use, copie, adapte e compartilhe à vontade.
