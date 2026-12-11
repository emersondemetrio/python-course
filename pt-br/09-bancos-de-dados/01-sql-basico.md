# SQL básico

> **Em uma frase:** um banco de dados guarda dados em tabelas, e SQL é a linguagem que você usa para pedir ao banco que crie, encontre, mude e apague esses dados.

**Tempo:** cerca de 75 minutos · **Você precisa de:** [módulo 08](../08-objetos/README.md) e [tuplas](../06-estruturas-de-dados/02-tuplas-e-conjuntos.md) · **Ao final você vai saber:** criar uma tabela e acrescentar, encontrar, ordenar, mudar e apagar linhas com SQL

## Por que importa

Quase todo aplicativo que você usa (banco, loja, rede social, o app de anotações do celular) guarda os dados num banco de dados. Arquivos JSON servem bem para algumas dezenas de itens, mas um banco de dados aguenta milhões de linhas, encontra exatamente as que você pediu numa fração de segundo, muda uma linha sem reescrever tudo e recusa dados que quebram as suas regras. SQL (lê-se "és-quê-éle", ou "síquel" à moda inglesa; vem de *Structured Query Language*, "linguagem estruturada de consulta") existe há uns 50 anos e continua sendo usado em todo lugar, então o que você aprender aqui vai servir por muito tempo.

## Analogia

Imagine uma **planilha** com uma aba chamada `livros`.

- A aba é uma **tabela**.
- A linha de cabeçalho (`id`, `titulo`, `autor`, `ano`) lista as **colunas**. Cada coluna guarda um tipo de informação.
- Cada linha abaixo do cabeçalho é uma **linha** (em inglês, *row*): um livro.

| id | titulo | autor | ano |
|----|--------|-------|-----|
| 1 | Dom Casmurro | Machado de Assis | 1899 |
| 2 | A Hora da Estrela | Clarice Lispector | 1977 |

Agora imagine que, em vez de ficar clicando na planilha, você escreve frases curtas para uma assistente muito rápida: "me dê os títulos de todos os livros de antes de 1970, do mais novo para o mais antigo". Essa assistente é o banco de dados, e essas frases são SQL.

## A ideia, passo a passo

### Como testar SQL nesta aula

SQL é uma linguagem própria, mas vamos rodá-la a partir do Python. Todo exemplo desta aula começa com estas linhas:

<!-- no-verify -->
```python
import sqlite3
banco = sqlite3.connect(":memory:")
```

`sqlite3` é o SQLite, um banco de dados que vem com o Python. `":memory:"` quer dizer "crie um banco temporário, que só existe enquanto este programa roda", o que é perfeito para praticar. Depois, `banco.execute("...")` manda um comando SQL para o banco. Por enquanto, trate essas linhas como o seu laboratório de SQL; a próxima aula explica cada uma em detalhe. Preste atenção no texto entre aspas: aquilo é o SQL.

As palavras-chave do SQL costumam ser escritas em MAIÚSCULAS (`SELECT`, `FROM`). O SQL não obriga, mas assim as palavras-chave se destacam dos nomes de tabelas e colunas.

### `CREATE TABLE`: criando uma tabela

Antes de guardar qualquer coisa, você descreve a tabela: o nome, as colunas e que tipo de dado cada coluna guarda.

```python
import sqlite3
banco = sqlite3.connect(":memory:")

banco.execute("""
    CREATE TABLE livros (
        id INTEGER PRIMARY KEY,
        titulo TEXT NOT NULL,
        autor TEXT,
        ano INTEGER
    )
""")
print("Tabela criada")
```

Saída:

```text
Tabela criada
```

As aspas triplas (`"""`) deixam você escrever um texto longo em várias linhas, o que deixa o SQL mais fácil de ler.

Os principais **tipos** do SQLite são:

| Tipo no SQLite | Guarda | Equivalente no Python |
|---|---|---|
| `INTEGER` | números inteiros | `int` |
| `REAL` | números com casas decimais | `float` |
| `TEXT` | texto | `str` |
| `BLOB` | bytes brutos (imagens, arquivos) | `bytes` |

`NOT NULL` é uma regra: esta coluna sempre precisa ter um valor. Um livro sem título vai ser recusado.

### A chave primária

`id INTEGER PRIMARY KEY` faz do `id` a **chave primária**: um número que identifica cada linha e que duas linhas nunca podem ter igual. Pense nele como o CPF de cada livro. Dois livros podem ter o mesmo título (existem vários livros chamados "Poemas"), mas nunca o mesmo `id`.

No SQLite, se você não informa o `id`, o banco escolhe o próximo número livre: 1, 2, 3...

### `INSERT`: acrescentando linhas

```python
import sqlite3
banco = sqlite3.connect(":memory:")
banco.execute("CREATE TABLE livros (id INTEGER PRIMARY KEY, titulo TEXT NOT NULL, autor TEXT, ano INTEGER)")

banco.execute("INSERT INTO livros (titulo, autor, ano) VALUES ('Dom Casmurro', 'Machado de Assis', 1899)")
banco.execute("INSERT INTO livros (titulo, autor, ano) VALUES ('A Hora da Estrela', 'Clarice Lispector', 1977)")

for linha in banco.execute("SELECT * FROM livros"):
    print(linha)
```

Saída:

```text
(1, 'Dom Casmurro', 'Machado de Assis', 1899)
(2, 'A Hora da Estrela', 'Clarice Lispector', 1977)
```

`INSERT INTO livros (titulo, autor, ano) VALUES (...)` se lê assim: "na tabela livros, nas colunas titulo, autor e ano, coloque estes valores". Os valores seguem a mesma ordem das colunas. Valores de texto vão entre **aspas simples** no SQL. Não informamos o `id`, então o banco numerou as linhas.

Cada linha volta para o Python como uma **tupla** (módulo 06), na mesma ordem das colunas.

### `SELECT`: encontrando linhas

`SELECT` é o comando que você mais vai escrever. Ele lê dados e nunca muda nada.

```python
import sqlite3
banco = sqlite3.connect(":memory:")
banco.executescript("""
    CREATE TABLE livros (id INTEGER PRIMARY KEY, titulo TEXT NOT NULL, autor TEXT, ano INTEGER);
    INSERT INTO livros (titulo, autor, ano) VALUES ('Dom Casmurro', 'Machado de Assis', 1899);
    INSERT INTO livros (titulo, autor, ano) VALUES ('A Hora da Estrela', 'Clarice Lispector', 1977);
    INSERT INTO livros (titulo, autor, ano) VALUES ('Grande Sertão: Veredas', 'Guimarães Rosa', 1956);
""")

for linha in banco.execute("SELECT titulo, ano FROM livros"):
    print(linha)
```

Saída:

```text
('Dom Casmurro', 1899)
('A Hora da Estrela', 1977)
('Grande Sertão: Veredas', 1956)
```

- `banco.executescript(...)` roda vários comandos SQL de uma vez, separados por `;`. Usamos aqui só para encher a tabela rapidinho.
- `SELECT *` quer dizer "todas as colunas". `SELECT titulo, ano` quer dizer "só estas duas colunas".
- `FROM livros` diz de qual tabela ler.

### `WHERE`: filtrando

`WHERE` mantém só as linhas que batem com uma condição, como um `if` para cada linha.

```python
import sqlite3
banco = sqlite3.connect(":memory:")
banco.executescript("""
    CREATE TABLE livros (id INTEGER PRIMARY KEY, titulo TEXT NOT NULL, autor TEXT, ano INTEGER);
    INSERT INTO livros (titulo, autor, ano) VALUES ('Dom Casmurro', 'Machado de Assis', 1899);
    INSERT INTO livros (titulo, autor, ano) VALUES ('A Hora da Estrela', 'Clarice Lispector', 1977);
    INSERT INTO livros (titulo, autor, ano) VALUES ('Grande Sertão: Veredas', 'Guimarães Rosa', 1956);
""")

for linha in banco.execute("SELECT titulo FROM livros WHERE ano < 1970"):
    print(linha)

for linha in banco.execute("SELECT titulo FROM livros WHERE autor = 'Clarice Lispector'"):
    print(linha)
```

Saída:

```text
('Dom Casmurro',)
('Grande Sertão: Veredas',)
('A Hora da Estrela',)
```

As comparações do SQL parecem com as do Python, com uma diferença: **o SQL usa um `=` só para comparar**, e não `==`. Você também pode usar `<`, `>`, `<=`, `>=`, `!=` (ou `<>`), e combinar condições com `AND` e `OR`, como o `and` e o `or` do Python.

A vírgula em `('Dom Casmurro',)` é o jeito do Python mostrar uma tupla com um item só (módulo 06).

### `ORDER BY`: ordenando

Sem `ORDER BY`, o banco devolve as linhas na ordem que for mais cômoda para ele. Se a ordem importa, sempre peça.

```python
import sqlite3
banco = sqlite3.connect(":memory:")
banco.executescript("""
    CREATE TABLE livros (id INTEGER PRIMARY KEY, titulo TEXT NOT NULL, autor TEXT, ano INTEGER);
    INSERT INTO livros (titulo, autor, ano) VALUES ('Dom Casmurro', 'Machado de Assis', 1899);
    INSERT INTO livros (titulo, autor, ano) VALUES ('A Hora da Estrela', 'Clarice Lispector', 1977);
    INSERT INTO livros (titulo, autor, ano) VALUES ('Grande Sertão: Veredas', 'Guimarães Rosa', 1956);
""")

for linha in banco.execute("SELECT titulo, ano FROM livros ORDER BY ano DESC"):
    print(linha)
```

Saída:

```text
('A Hora da Estrela', 1977)
('Grande Sertão: Veredas', 1956)
('Dom Casmurro', 1899)
```

`ORDER BY ano` ordena do menor para o maior (`ASC`, de *ascending*, crescente, é o padrão). `DESC` (de *descending*, decrescente) põe o maior primeiro. Dá para ordenar texto também: `ORDER BY titulo` ordena em ordem alfabética.

As partes de um `SELECT` vêm sempre nesta ordem: `SELECT ... FROM ... WHERE ... ORDER BY ...`.

### `UPDATE`: mudando linhas

```python
import sqlite3
banco = sqlite3.connect(":memory:")
banco.executescript("""
    CREATE TABLE livros (id INTEGER PRIMARY KEY, titulo TEXT NOT NULL, autor TEXT, ano INTEGER);
    INSERT INTO livros (titulo, autor, ano) VALUES ('Dom Casmurro', 'Machado de Assis', 1898);
    INSERT INTO livros (titulo, autor, ano) VALUES ('A Hora da Estrela', 'Clarice Lispector', 1977);
""")

banco.execute("UPDATE livros SET ano = 1899 WHERE id = 1")

for linha in banco.execute("SELECT * FROM livros"):
    print(linha)
```

Saída:

```text
(1, 'Dom Casmurro', 'Machado de Assis', 1899)
(2, 'A Hora da Estrela', 'Clarice Lispector', 1977)
```

`UPDATE livros SET ano = 1899 WHERE id = 1` se lê assim: "em livros, mude o ano para 1899, mas só na linha cujo id é 1". **Tenha muito cuidado com o `WHERE`.** Sem ele, o `UPDATE` muda **todas as linhas** da tabela. É por isso que costumamos atualizar pelo `id`: ele aponta para exatamente uma linha.

### `DELETE`: apagando linhas

```python
import sqlite3
banco = sqlite3.connect(":memory:")
banco.executescript("""
    CREATE TABLE livros (id INTEGER PRIMARY KEY, titulo TEXT NOT NULL, autor TEXT, ano INTEGER);
    INSERT INTO livros (titulo, autor, ano) VALUES ('Dom Casmurro', 'Machado de Assis', 1899);
    INSERT INTO livros (titulo, autor, ano) VALUES ('A Hora da Estrela', 'Clarice Lispector', 1977);
""")

banco.execute("DELETE FROM livros WHERE id = 2")

for linha in banco.execute("SELECT * FROM livros"):
    print(linha)
```

Saída:

```text
(1, 'Dom Casmurro', 'Machado de Assis', 1899)
```

O mesmo aviso do `UPDATE`, ainda mais forte: `DELETE FROM livros` sem `WHERE` esvazia a tabela inteira, e não existe "desfazer".

### `NULL`: o valor vazio

`NULL` quer dizer "sem valor", como uma célula vazia na planilha. É a versão do banco para o `None` do Python. Se você insere uma linha sem informar o valor de uma coluna, aquela coluna fica `NULL` (a menos que ela seja `NOT NULL`; nesse caso, o banco recusa).

Para encontrar valores vazios, você precisa usar `IS NULL` (e `IS NOT NULL` para o contrário), nunca `= NULL`:

```python
import sqlite3
banco = sqlite3.connect(":memory:")
banco.executescript("""
    CREATE TABLE livros (id INTEGER PRIMARY KEY, titulo TEXT NOT NULL, autor TEXT, ano INTEGER);
    INSERT INTO livros (titulo, autor, ano) VALUES ('Dom Casmurro', 'Machado de Assis', 1899);
    INSERT INTO livros (titulo) VALUES ('Anotações sem título');
""")

for linha in banco.execute("SELECT * FROM livros WHERE ano IS NULL"):
    print(linha)
```

Saída:

```text
(2, 'Anotações sem título', None, None)
```

Repare como o `NULL` chega no Python como `None`.

### Contando

Mais uma peça útil: `COUNT(*)` conta linhas.

```python
import sqlite3
banco = sqlite3.connect(":memory:")
banco.executescript("""
    CREATE TABLE livros (id INTEGER PRIMARY KEY, titulo TEXT NOT NULL, autor TEXT, ano INTEGER);
    INSERT INTO livros (titulo, autor, ano) VALUES ('Dom Casmurro', 'Machado de Assis', 1899);
    INSERT INTO livros (titulo, autor, ano) VALUES ('A Hora da Estrela', 'Clarice Lispector', 1977);
    INSERT INTO livros (titulo, autor, ano) VALUES ('Grande Sertão: Veredas', 'Guimarães Rosa', 1956);
""")

for linha in banco.execute("SELECT COUNT(*) FROM livros WHERE ano > 1900"):
    print(linha)
```

Saída:

```text
(2,)
```

### Por que não usar só JSON?

| | Arquivo JSON | Banco de dados |
|---|---|---|
| Mudar um item | carregar tudo, mudar, escrever tudo de volta | `UPDATE ... WHERE id = 3` |
| Encontrar itens | escrever o próprio laço | `SELECT ... WHERE ... ORDER BY ...` |
| Regras (título obrigatório, id único) | você precisa conferir por conta própria | o banco garante |
| Muitos dados | fica lento | continua rápido |
| Dá para ler num editor de texto | sim | não, precisa de uma ferramenta |

O JSON continua ótimo para arquivos de configuração e para mandar dados de um programa para outro. Para os dados principais de um aplicativo, use um banco de dados.

## Erros comuns

### Erro de digitação no nome da tabela

<!-- error -->
```python
import sqlite3
banco = sqlite3.connect(":memory:")
banco.execute("CREATE TABLE livros (id INTEGER PRIMARY KEY, titulo TEXT)")
banco.execute("SELECT * FROM livro")
```

```text
sqlite3.OperationalError: no such table: livro
```

A mensagem diz: "não existe a tabela: livro". A tabela é `livros`, com "s". O banco lê os nomes exatamente como foram escritos. Quando aparecer "no such table" ou "no such column" (não existe essa tabela, ou essa coluna), confira a grafia primeiro.

### Esquecer as aspas em volta do texto

<!-- error -->
```python
import sqlite3
banco = sqlite3.connect(":memory:")
banco.execute("CREATE TABLE livros (id INTEGER PRIMARY KEY, titulo TEXT)")
banco.execute("SELECT * FROM livros WHERE titulo = Iracema")
```

```text
sqlite3.OperationalError: no such column: Iracema
```

Sem aspas, o SQL acha que `Iracema` é o nome de uma coluna. Valores de texto precisam de aspas simples: `WHERE titulo = 'Iracema'`. (Na próxima aula você vai aprender um jeito ainda melhor: os marcadores `?`.)

### Usar uma coluna que não existe

<!-- error -->
```python
import sqlite3
banco = sqlite3.connect(":memory:")
banco.execute("CREATE TABLE livros (id INTEGER PRIMARY KEY, titulo TEXT)")
banco.execute("INSERT INTO livros (titulo, autor) VALUES ('Iracema', 'José de Alencar')")
```

```text
sqlite3.OperationalError: table livros has no column named autor
```

A mensagem diz: "a tabela livros não tem coluna chamada autor". A tabela foi criada só com `id` e `titulo`. Uma tabela não ganha colunas novas sozinha: você decide as colunas no `CREATE TABLE`.

### Quebrar uma regra NOT NULL

<!-- error -->
```python
import sqlite3
banco = sqlite3.connect(":memory:")
banco.execute("CREATE TABLE livros (id INTEGER PRIMARY KEY, titulo TEXT NOT NULL, ano INTEGER)")
banco.execute("INSERT INTO livros (ano) VALUES (1865)")
```

```text
sqlite3.IntegrityError: NOT NULL constraint failed: livros.titulo
```

Esse "erro" é o banco fazendo o trabalho dele: você disse que todo livro precisa de título. Uma **restrição** (em inglês, *constraint*) é uma regra numa coluna. Corrija os dados, não a regra: dê um título ao livro.

### Comparar com `= NULL`

```python
import sqlite3
banco = sqlite3.connect(":memory:")
banco.executescript("""
    CREATE TABLE livros (id INTEGER PRIMARY KEY, titulo TEXT, ano INTEGER);
    INSERT INTO livros (titulo) VALUES ('Anotações sem título');
""")
linhas = banco.execute("SELECT * FROM livros WHERE ano = NULL").fetchall()
print(linhas)
```

```text
[]
```

Nenhum erro, mas também nenhum resultado, mesmo existindo um livro sem ano. No SQL, `NULL` quer dizer "desconhecido", e "esta coisa desconhecida é igual a outra coisa desconhecida?" também é desconhecido, então a linha nunca é encontrada. Escreva sempre `WHERE ano IS NULL`. (`fetchall()` junta todos os resultados numa lista; você vai vê-lo de novo na próxima aula.)

## Exercícios

Todos os exercícios usam esta tabela. Copie esta preparação no começo de cada resposta que você escrever.

<!-- no-verify -->
```python
import sqlite3
banco = sqlite3.connect(":memory:")
banco.executescript("""
    CREATE TABLE filmes (id INTEGER PRIMARY KEY, titulo TEXT NOT NULL, ano INTEGER, nota REAL);
    INSERT INTO filmes (titulo, ano, nota) VALUES ('Amélie', 2001, 8.3);
    INSERT INTO filmes (titulo, ano, nota) VALUES ('A Viagem de Chihiro', 2001, 8.6);
    INSERT INTO filmes (titulo, ano, nota) VALUES ('Central do Brasil', 1998, 8.0);
    INSERT INTO filmes (titulo, ano, nota) VALUES ('Bacurau', 2019, NULL);
""")
```

### Preveja a saída

#### Exercício 1: Um filtro simples

O que este código imprime?

<!-- no-verify -->
```python
for linha in banco.execute("SELECT titulo FROM filmes WHERE ano = 2001 ORDER BY titulo"):
    print(linha)
```

<details>
<summary>Ver resposta</summary>

```python
import sqlite3
banco = sqlite3.connect(":memory:")
banco.executescript("""
    CREATE TABLE filmes (id INTEGER PRIMARY KEY, titulo TEXT NOT NULL, ano INTEGER, nota REAL);
    INSERT INTO filmes (titulo, ano, nota) VALUES ('Amélie', 2001, 8.3);
    INSERT INTO filmes (titulo, ano, nota) VALUES ('A Viagem de Chihiro', 2001, 8.6);
    INSERT INTO filmes (titulo, ano, nota) VALUES ('Central do Brasil', 1998, 8.0);
    INSERT INTO filmes (titulo, ano, nota) VALUES ('Bacurau', 2019, NULL);
""")
for linha in banco.execute("SELECT titulo FROM filmes WHERE ano = 2001 ORDER BY titulo"):
    print(linha)
```

```text
('A Viagem de Chihiro',)
('Amélie',)
```

Dois filmes são de 2001, em ordem alfabética. "A Viagem" vem antes de "Amélie" porque, depois do "A", o espaço vem antes de qualquer letra.

</details>

#### Exercício 2: Qual id?

Depois da preparação, qual `id` tem `Bacurau`? E o que `SELECT COUNT(*) FROM filmes WHERE nota IS NULL` devolve?

<details>
<summary>Ver resposta</summary>

`Bacurau` tem `id` 4, porque foi a quarta linha inserida e o banco numera as linhas automaticamente. A contagem devolve `(1,)`: só Bacurau não tem nota.

</details>

### Conserte o erro

#### Exercício 3: A nota que se espalhou

Alguém queria dar a Bacurau a nota 7.8 e escreveu isto. Rode na cabeça: o que deu errado, e como consertar?

<!-- no-verify -->
```python
banco.execute("UPDATE filmes SET nota = 7.8")
```

<details>
<summary>Ver resposta</summary>

Não tem `WHERE`, então **todos** os filmes agora têm nota 7.8. Sempre limite o `UPDATE` com um `WHERE`, de preferência pelo id:

```python
import sqlite3
banco = sqlite3.connect(":memory:")
banco.executescript("""
    CREATE TABLE filmes (id INTEGER PRIMARY KEY, titulo TEXT NOT NULL, ano INTEGER, nota REAL);
    INSERT INTO filmes (titulo, ano, nota) VALUES ('Amélie', 2001, 8.3);
    INSERT INTO filmes (titulo, ano, nota) VALUES ('A Viagem de Chihiro', 2001, 8.6);
    INSERT INTO filmes (titulo, ano, nota) VALUES ('Central do Brasil', 1998, 8.0);
    INSERT INTO filmes (titulo, ano, nota) VALUES ('Bacurau', 2019, NULL);
""")
banco.execute("UPDATE filmes SET nota = 7.8 WHERE id = 4")
for linha in banco.execute("SELECT titulo, nota FROM filmes ORDER BY id"):
    print(linha)
```

```text
('Amélie', 8.3)
('A Viagem de Chihiro', 8.6)
('Central do Brasil', 8.0)
('Bacurau', 7.8)
```

</details>

#### Exercício 4: Nenhum resultado

Isto deveria listar o filme sem nota, mas não imprime nada. Conserte.

<!-- no-verify -->
```python
for linha in banco.execute("SELECT titulo FROM filmes WHERE nota = NULL"):
    print(linha)
```

<details>
<summary>Ver resposta</summary>

```python
import sqlite3
banco = sqlite3.connect(":memory:")
banco.executescript("""
    CREATE TABLE filmes (id INTEGER PRIMARY KEY, titulo TEXT NOT NULL, ano INTEGER, nota REAL);
    INSERT INTO filmes (titulo, ano, nota) VALUES ('Amélie', 2001, 8.3);
    INSERT INTO filmes (titulo, ano, nota) VALUES ('Bacurau', 2019, NULL);
""")
for linha in banco.execute("SELECT titulo FROM filmes WHERE nota IS NULL"):
    print(linha)
```

```text
('Bacurau',)
```

Use `IS NULL`, nunca `= NULL`.

</details>

### Escreva você

#### Exercício 5: Melhores notas primeiro

Usando a preparação, imprima o título e a nota de todo filme que tem nota, da maior nota para a menor.

<details>
<summary>Dica</summary>

Você precisa de `WHERE nota IS NOT NULL` e de `ORDER BY nota DESC`.

</details>

<details>
<summary>Ver resposta</summary>

```python
import sqlite3
banco = sqlite3.connect(":memory:")
banco.executescript("""
    CREATE TABLE filmes (id INTEGER PRIMARY KEY, titulo TEXT NOT NULL, ano INTEGER, nota REAL);
    INSERT INTO filmes (titulo, ano, nota) VALUES ('Amélie', 2001, 8.3);
    INSERT INTO filmes (titulo, ano, nota) VALUES ('A Viagem de Chihiro', 2001, 8.6);
    INSERT INTO filmes (titulo, ano, nota) VALUES ('Central do Brasil', 1998, 8.0);
    INSERT INTO filmes (titulo, ano, nota) VALUES ('Bacurau', 2019, NULL);
""")
sql = "SELECT titulo, nota FROM filmes WHERE nota IS NOT NULL ORDER BY nota DESC"
for linha in banco.execute(sql):
    print(linha)
```

```text
('A Viagem de Chihiro', 8.6)
('Amélie', 8.3)
('Central do Brasil', 8.0)
```

</details>

#### Exercício 6: A sua própria tabela

Crie uma tabela `ervas` com as colunas `id` (chave primária), `nome` (texto, obrigatório), `regar_a_cada_dias` (inteiro) e `lugar` (texto). Insira três ervas, depois imprima o nome das que precisam de água a cada 3 dias ou menos, em ordem de nome.

<details>
<summary>Ver resposta</summary>

```python
import sqlite3
banco = sqlite3.connect(":memory:")
banco.execute("""
    CREATE TABLE ervas (
        id INTEGER PRIMARY KEY,
        nome TEXT NOT NULL,
        regar_a_cada_dias INTEGER,
        lugar TEXT
    )
""")
banco.execute("INSERT INTO ervas (nome, regar_a_cada_dias, lugar) VALUES ('Manjericão', 2, 'cozinha')")
banco.execute("INSERT INTO ervas (nome, regar_a_cada_dias, lugar) VALUES ('Alecrim', 7, 'janela')")
banco.execute("INSERT INTO ervas (nome, regar_a_cada_dias, lugar) VALUES ('Hortelã', 1, 'quintal')")

for linha in banco.execute("SELECT nome FROM ervas WHERE regar_a_cada_dias <= 3 ORDER BY nome"):
    print(linha)
```

```text
('Hortelã',)
('Manjericão',)
```

</details>

#### Exercício 7: Apagar e contar

Usando a preparação, apague todos os filmes lançados antes de 2000, depois conte quantos filmes sobraram.

<details>
<summary>Ver resposta</summary>

```python
import sqlite3
banco = sqlite3.connect(":memory:")
banco.executescript("""
    CREATE TABLE filmes (id INTEGER PRIMARY KEY, titulo TEXT NOT NULL, ano INTEGER, nota REAL);
    INSERT INTO filmes (titulo, ano, nota) VALUES ('Amélie', 2001, 8.3);
    INSERT INTO filmes (titulo, ano, nota) VALUES ('A Viagem de Chihiro', 2001, 8.6);
    INSERT INTO filmes (titulo, ano, nota) VALUES ('Central do Brasil', 1998, 8.0);
    INSERT INTO filmes (titulo, ano, nota) VALUES ('Bacurau', 2019, NULL);
""")
banco.execute("DELETE FROM filmes WHERE ano < 2000")
for linha in banco.execute("SELECT COUNT(*) FROM filmes"):
    print(linha)
```

```text
(3,)
```

`Central do Brasil` (1998) foi apagado.

</details>

## Revisão

#### Revisão 1: Classes (módulo 08)

Escreva uma classe `Filme` com `titulo` e `ano`, e um `__str__` que devolve `Bacurau (2019)`. Crie um filme e imprima.

<details>
<summary>Ver resposta</summary>

```python
class Filme:
    def __init__(self, titulo, ano):
        self.titulo = titulo
        self.ano = ano

    def __str__(self):
        return f"{self.titulo} ({self.ano})"

print(Filme("Bacurau", 2019))
```

```text
Bacurau (2019)
```

</details>

#### Revisão 2: Tuplas (módulo 06)

Cada linha do banco chega como uma tupla. O que este código imprime?

```python
linha = (3, "Central do Brasil", 1998)
id_filme, titulo, ano = linha
print(titulo, "saiu em", ano)
```

<details>
<summary>Ver resposta</summary>

```text
Central do Brasil saiu em 1998
```

Isso é desempacotar uma tupla: cada nome à esquerda recebe o valor que está na mesma posição à direita.

</details>

## Resumo

- Uma **tabela** tem **colunas** (tipos de informação) e **linhas** (um item cada), como a aba de uma planilha.
- O `CREATE TABLE` descreve colunas e tipos; `id INTEGER PRIMARY KEY` dá a cada linha um número único.
- `INSERT` acrescenta, `SELECT ... FROM ... WHERE ... ORDER BY ...` encontra, `UPDATE ... SET ... WHERE` muda, `DELETE FROM ... WHERE` apaga.
- Nunca rode `UPDATE` ou `DELETE` sem `WHERE`, a menos que queira mesmo dizer "todas as linhas".
- `NULL` é "sem valor" (o `None` do Python); encontre com `IS NULL`, nunca com `= NULL`.

## Se você travar

- **`no such table`** ou **`no such column`**: confira a grafia primeiro. Os nomes precisam bater exatamente com o `CREATE TABLE`.
- **`no such column: Iracema`** quando você queria dizer um valor: valores de texto precisam de aspas simples no SQL (`'Iracema'`).
- **Uma consulta não devolve nada quando você esperava linhas:** você está comparando com `= NULL`? Use `IS NULL`.
- **Tudo mudou quando você queria mudar uma linha só:** o seu `UPDATE` ou `DELETE` estava sem `WHERE`. Nestes exemplos o banco fica na memória, então é só rodar o programa de novo. Depois veja [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Você pode seguir para a próxima aula se consegue:

- [ ] Escrever um `CREATE TABLE` com uma chave primária `id` e três colunas
- [ ] Escrever um `SELECT` com `WHERE` e `ORDER BY` sem consultar
- [ ] Explicar por que `WHERE ano = NULL` não encontra nada e o que escrever no lugar

<!-- nav:start -->

---

[← Anterior: 09 · Bancos de dados](README.md) · [Índice](../README.md) · [Próxima: SQLite com Python →](02-sqlite.md)

<!-- nav:end -->
