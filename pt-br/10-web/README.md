# 10 · HTTP e a web

Até agora, tudo o que você fez ficou na sua própria bancada. Neste módulo, o seu trabalho sai pela porta: os seus programas começam a conversar com outros programas pela rede.

Primeiro você entende como a web funciona. Depois, faz o Python pedir dados a outros serviços. Por fim, cria o seu próprio pequeno serviço web, com o qual o seu HTML e o seu JavaScript podem conversar. É aqui que dois mundos se encontram: o Python que você aprendeu neste curso e o HTML, o CSS e o JavaScript das páginas da web.

## O que você vai aprender

- O que são clientes, servidores, requisições e respostas, e como ler uma URL.
- O que significam os métodos e os códigos de status do HTTP.
- Como buscar dados em uma API com a biblioteca `requests`.
- Como criar a sua própria API com Flask e chamá-la de uma página web.

## Aulas, em ordem

| # | Aula | Tempo |
|---|---|---|
| 1 | [Como a web funciona](01-como-a-web-funciona.md): clientes, servidores, URLs, requisições, respostas, códigos de status e JSON | cerca de 60 minutos |
| 2 | [Chamando APIs](02-chamando-apis.md): pedindo dados a outros serviços com `requests` | cerca de 60 minutos |
| 3 | [Criando uma API](03-criando-uma-api.md): o seu próprio serviço web com Flask, chamado de uma página web | cerca de 90 minutos |

O módulo inteiro leva de 3 a 4 horas. Divida em sessões de mais ou menos uma hora. A última aula é a mais longa: vá com calma e digite cada exemplo por conta própria.

## Antes de começar

- Você conhece dicionários, listas e JSON ([módulo 6](../06-estruturas-de-dados/README.md)).
- Você sabe criar um projeto e adicionar bibliotecas com o uv: `uv init`, `uv add`, `uv run` ([módulo 7](../07-organizando-o-codigo/03-uv-e-ruff.md)).
- Você sabe tratar erros com `try` e `except` ([módulo 7](../07-organizando-o-codigo/02-excecoes.md)).
- Um pouco de HTML e JavaScript ajuda na última aula. Se você nunca viu, ainda dá para copiar a página e acompanhar.

## Pode seguir para o próximo módulo quando conseguir...

- [ ] Explicar, com as suas palavras, o que são um cliente e um servidor.
- [ ] Apontar o esquema, o host, o caminho e a query string de uma URL.
- [ ] Dizer o que significam os códigos de status 200, 201, 400, 404 e 500.
- [ ] Usar `requests.get` para buscar JSON em uma API pública e ler um valor dele.
- [ ] Rodar um app Flask no seu computador e abri-lo no navegador.
- [ ] Escrever uma rota Flask que devolve JSON e outra que recebe JSON com `POST`.
- [ ] Chamar a sua própria API de uma página web usando `fetch()`.

<!-- nav:start -->

---

[← Anterior: SQLite com Python](../09-bancos-de-dados/02-sqlite.md) · [Índice](../README.md) · [Próxima: Como a web funciona →](01-como-a-web-funciona.md)

<!-- nav:end -->
