# 09 · Bancos de dados

No módulo 06 você salvou dados em arquivos JSON. Isso funciona para poucos dados, mas tem limites: para mudar um item, você precisa carregar o arquivo inteiro, mudar e escrever o arquivo inteiro de volta. Para achar "todos os livros de antes de 1970, do mais novo para o mais antigo", você precisa escrever o laço por conta própria.

Um **banco de dados** é um programa feito para guardar e encontrar dados. Neste módulo você aprende a língua que os bancos de dados falam, **SQL**, e como usá-la a partir do Python com o **SQLite**, um banco de dados pequeno que já vem com o Python. Sem instalação, sem servidor: o banco inteiro é um arquivo só.

Toda oficina precisa de um livro de registros de verdade, e não de anotações soltas. Este é o módulo em que o projeto final tira as peças de cerâmica de um arquivo JSON e passa para um banco de dados de verdade.

## O que você vai aprender

- O que são tabelas, linhas e colunas
- Os cinco comandos SQL que você vai usar quase todo dia: `CREATE TABLE`, `INSERT`, `SELECT`, `UPDATE`, `DELETE`
- Como filtrar (`WHERE`) e ordenar (`ORDER BY`) os resultados
- O que é uma chave primária e o que quer dizer `NULL`
- Como rodar SQL a partir do Python com o módulo `sqlite3`
- Como passar valores com segurança usando `?`, e por que f-strings em SQL são perigosas
- Como organizar o código do banco em funções pequenas
- Como levar dados de um arquivo JSON para uma tabela

## Aulas, em ordem

| # | Aula | Tempo |
|---|---|---|
| 1 | [SQL básico](01-sql-basico.md): tabelas e a linguagem SQL | cerca de 75 min |
| 2 | [SQLite com Python](02-sqlite.md): usando o SQLite a partir do Python, com segurança | cerca de 90 min |

O módulo inteiro leva cerca de **2 horas e 45 minutos**. Um bom lugar para fazer uma pausa é entre as duas aulas.

## Você pode seguir para o próximo módulo quando consegue...

- [ ] Explicar tabela, linha e coluna usando uma planilha como exemplo
- [ ] Escrever um `CREATE TABLE` com uma chave primária `id` e três colunas
- [ ] Escrever um `SELECT` com `WHERE` e `ORDER BY` sem consultar
- [ ] Explicar por que `WHERE nota = NULL` não encontra nada e o que escrever no lugar
- [ ] Inserir uma linha a partir do Python usando `?`, e explicar por que não usar uma f-string
- [ ] Lembrar de chamar `commit()` depois de mudar dados

<!-- nav:start -->

---

[← Anterior: Herança](../08-objetos/02-heranca.md) · [Índice](../README.md) · [Próxima: SQL básico →](01-sql-basico.md)

<!-- nav:end -->
