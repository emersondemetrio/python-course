# SQLite com Python

> **Em uma frase:** o módulo `sqlite3` permite que o seu programa Python abra um arquivo de banco de dados, mande SQL para ele, passe valores com segurança e receba os resultados de volta como dados do Python.

**Tempo:** cerca de 90 minutos · **Você precisa de:** [SQL básico](01-sql-basico.md) · **Ao final você vai saber:** usar um banco de dados a partir do Python com segurança, salvar as mudanças e manter o SQL dentro de funções pequenas

## Por que importa

Na aula anterior você escreveu SQL. Agora vai transformá-lo em parte de um programa de verdade: um programa que lembra dos dados entre uma execução e outra, que acrescenta, encontra, muda e apaga itens, e que faz tudo isso com segurança. É exatamente disso que o projeto final precisa para guardar as peças de cerâmica, e é assim que a maioria dos aplicativos pequenos (inclusive muitos apps de celular) guarda os dados.

## Analogia

Pense numa **biblioteca com uma bibliotecária**.

- O **arquivo do banco de dados** é o prédio da biblioteca, com suas estantes (tabelas).
- **Conectar** é entrar na biblioteca.
- **`execute`** é entregar à bibliotecária uma ficha de pedido ("encontre todos os livros da Clarice Lispector").
- Os resultados que a bibliotecária traz são as **linhas**.
- **`commit`** é a bibliotecária carimbar as suas mudanças no registro oficial. Se você põe um livro na estante mas ninguém registra, no dia seguinte ele sumiu.
- Os **marcadores** (`?`) são os espaços em branco de um formulário impresso. Você preenche os espaços; nunca reescreve o formulário. É isso que mantém o pedido seguro.

## A ideia, passo a passo

### Conectando

<!-- no-verify -->
```python
import sqlite3

banco = sqlite3.connect("biblioteca.db")
```

`sqlite3.connect("biblioteca.db")` abre o arquivo de banco de dados `biblioteca.db` na pasta atual. Se o arquivo não existe, o SQLite cria. O resultado (`banco`) é uma **conexão**: a sua linha aberta com o banco de dados.

Nesta aula, os exemplos conferidos usam `":memory:"` em vez de um nome de arquivo, o que cria um banco temporário que some quando o programa termina. Os seus programas de verdade vão usar um nome de arquivo.

### Rodando SQL e lendo os resultados

`banco.execute(sql)` manda um comando e devolve um **cursor**: um objeto que guarda os resultados e entrega quando você pede. Há três jeitos comuns de ler:

```python
import sqlite3
banco = sqlite3.connect(":memory:")
banco.executescript("""
    CREATE TABLE livros (id INTEGER PRIMARY KEY, titulo TEXT NOT NULL, ano INTEGER);
    INSERT INTO livros (titulo, ano) VALUES ('Dom Casmurro', 1899);
    INSERT INTO livros (titulo, ano) VALUES ('A Hora da Estrela', 1977);
""")

linhas = banco.execute("SELECT * FROM livros").fetchall()
print(linhas)

primeiro = banco.execute("SELECT * FROM livros WHERE id = 1").fetchone()
print(primeiro)

inexistente = banco.execute("SELECT * FROM livros WHERE id = 99").fetchone()
print(inexistente)

for linha in banco.execute("SELECT titulo FROM livros"):
    print(linha[0])
```

Saída:

```text
[(1, 'Dom Casmurro', 1899), (2, 'A Hora da Estrela', 1977)]
(1, 'Dom Casmurro', 1899)
None
Dom Casmurro
A Hora da Estrela
```

- `.fetchall()` entrega **uma lista com todas as linhas**. Cada linha é uma tupla.
- `.fetchone()` entrega **só a próxima linha**, ou `None` se não houver linhas. Perfeito para buscar um item pelo id.
- Um `for` sobre o cursor entrega as linhas uma de cada vez.
- `linha[0]` é a primeira coluna da linha, como em qualquer tupla.

### Linhas que você lê pelo nome: `sqlite3.Row`

`linha[1]` é difícil de ler: a coluna 1 era o título ou o ano? Configure o `row_factory` uma vez, logo depois de conectar, e você passa a usar os nomes das colunas:

```python
import sqlite3
banco = sqlite3.connect(":memory:")
banco.row_factory = sqlite3.Row
banco.executescript("""
    CREATE TABLE livros (id INTEGER PRIMARY KEY, titulo TEXT NOT NULL, ano INTEGER);
    INSERT INTO livros (titulo, ano) VALUES ('Dom Casmurro', 1899);
""")

linha = banco.execute("SELECT * FROM livros WHERE id = 1").fetchone()
print(linha["titulo"], linha["ano"])
print(dict(linha))
```

Saída:

```text
Dom Casmurro 1899
{'id': 1, 'titulo': 'Dom Casmurro', 'ano': 1899}
```

`dict(linha)` transforma a linha num dicionário comum, o que ajuda na hora de imprimir, de gerar JSON e de montar objetos (módulo 08).

### Passando valores: use sempre os marcadores `?`

O seu programa normalmente recebe valores de outro lugar: a pessoa digitou, vieram de um arquivo, de um formulário. Para colocá-los no SQL, escreva um `?` onde cada valor vai, e passe os valores como uma **tupla** no segundo argumento do `execute`:

```python
import sqlite3
banco = sqlite3.connect(":memory:")
banco.execute("CREATE TABLE livros (id INTEGER PRIMARY KEY, titulo TEXT NOT NULL, ano INTEGER)")

titulo = "A Hora da Estrela"
ano = 1977
banco.execute("INSERT INTO livros (titulo, ano) VALUES (?, ?)", (titulo, ano))

linha = banco.execute("SELECT * FROM livros WHERE titulo = ?", (titulo,)).fetchone()
print(linha)
```

Saída:

```text
(1, 'A Hora da Estrela', 1977)
```

- Cada `?` é preenchido por um valor, na ordem.
- Nada de aspas em volta do `?`: o SQLite cuida das aspas, dos números, do `None` (que vira `NULL`) e de caracteres especiais como o apóstrofo.
- Com um valor só, lembre da vírgula: `(titulo,)`. Sem a vírgula, `(titulo)` é só `titulo` entre parênteses, não uma tupla.

### Por que nunca montar SQL com f-strings

Dá vontade de escrever `f"SELECT * FROM livros WHERE titulo = '{titulo}'"`. Não faça isso. Veja o que acontece quando o valor tem uma aspa:

```python
import sqlite3
banco = sqlite3.connect(":memory:")
banco.executescript("""
    CREATE TABLE usuarios (id INTEGER PRIMARY KEY, nome TEXT, segredo TEXT);
    INSERT INTO usuarios (nome, segredo) VALUES ('ana', 'senha-da-ana');
    INSERT INTO usuarios (nome, segredo) VALUES ('bruno', 'senha-do-bruno');
""")

digitado = "ninguem' OR '1'='1"

inseguro = f"SELECT nome, segredo FROM usuarios WHERE nome = '{digitado}'"
print(inseguro)
print(banco.execute(inseguro).fetchall())

seguro = banco.execute("SELECT nome, segredo FROM usuarios WHERE nome = ?", (digitado,)).fetchall()
print(seguro)
```

Saída:

```text
SELECT nome, segredo FROM usuarios WHERE nome = 'ninguem' OR '1'='1'
[('ana', 'senha-da-ana'), ('bruno', 'senha-do-bruno')]
[]
```

A pessoa digitou um texto escolhido a dedo. Com a f-string, esse texto virou **parte do comando SQL**: `OR '1'='1'` é sempre verdadeiro, então o banco devolveu o segredo de todo mundo. Esse ataque se chama **injeção de SQL** (em inglês, *SQL injection*) e é um dos jeitos mais comuns de sites de verdade serem invadidos.

Com o `?`, o banco sabe que o texto inteiro é só um valor, nunca um comando. Ele procurou um usuário chamado literalmente `ninguem' OR '1'='1`, não achou nenhum e devolveu uma lista vazia. Os marcadores também evitam o problema mais simples de nomes como `D'Ávila`, cujo apóstrofo quebraria uma consulta feita com f-string.

**Regra:** valores vão sempre no `?`. F-strings servem para mensagens que você imprime, nunca para SQL com valores.

### Salvando as mudanças: `commit`

Quando você muda dados (`INSERT`, `UPDATE`, `DELETE`), o SQLite deixa as mudanças pendentes até você chamar `banco.commit()`. Se o programa termina sem o commit, as mudanças são jogadas fora.

<!-- no-verify -->
```python
import sqlite3

banco = sqlite3.connect("biblioteca.db")
banco.execute("CREATE TABLE IF NOT EXISTS livros (id INTEGER PRIMARY KEY, titulo TEXT NOT NULL, ano INTEGER)")
banco.execute("INSERT INTO livros (titulo, ano) VALUES (?, ?)", ("Dom Casmurro", 1899))
banco.commit()
banco.close()
```

- `CREATE TABLE IF NOT EXISTS` cria a tabela só na primeira vez. Rode o programa de novo e ele não reclama que a tabela já existe.
- `banco.commit()` salva.
- `banco.close()` fecha a conexão quando você terminou, como fechar um arquivo.

Rode este programa duas vezes e depois conte os livros: vão ser dois, porque cada execução acrescentou um e salvou.

### Abrindo e fechando com segurança

Se algo quebra entre o `connect` e o `close`, a conexão pode ficar aberta. Um jeito organizado de sempre fechar é o `contextlib.closing` com `with`, a mesma ideia do `with open(...)` do módulo 04:

<!-- no-verify -->
```python
import sqlite3
from contextlib import closing

with closing(sqlite3.connect("biblioteca.db")) as banco:
    banco.execute("INSERT INTO livros (titulo, ano) VALUES (?, ?)", ("Iracema", 1865))
    banco.commit()
# aqui a conexão já está fechada
```

Você também pode encontrar `with sqlite3.connect(...) as banco:` em outros tutoriais. Cuidado: essa versão faz o commit automaticamente quando o bloco termina sem erros, mas **não** fecha a conexão. Por isso usamos o `closing`.

### Organizando o código do banco em funções

Em vez de espalhar SQL pelo programa inteiro, coloque cada operação numa função pequena. Assim, o resto do programa diz `adicionar_livro(banco, "Dom Casmurro", 1899)` e nunca precisa saber SQL. Um grupo de funções assim costuma ser chamado de **repositório**.

```python
import sqlite3

def criar_tabela(banco):
    banco.execute("""
        CREATE TABLE IF NOT EXISTS livros (
            id INTEGER PRIMARY KEY,
            titulo TEXT NOT NULL,
            ano INTEGER
        )
    """)

def adicionar_livro(banco, titulo, ano):
    cursor = banco.execute("INSERT INTO livros (titulo, ano) VALUES (?, ?)", (titulo, ano))
    banco.commit()
    return cursor.lastrowid

def listar_livros(banco):
    return banco.execute("SELECT * FROM livros ORDER BY titulo").fetchall()

def buscar_livro(banco, id_livro):
    return banco.execute("SELECT * FROM livros WHERE id = ?", (id_livro,)).fetchone()

def atualizar_ano(banco, id_livro, ano):
    banco.execute("UPDATE livros SET ano = ? WHERE id = ?", (ano, id_livro))
    banco.commit()

def apagar_livro(banco, id_livro):
    banco.execute("DELETE FROM livros WHERE id = ?", (id_livro,))
    banco.commit()

banco = sqlite3.connect(":memory:")
banco.row_factory = sqlite3.Row
criar_tabela(banco)

dom = adicionar_livro(banco, "Dom Casmurro", 1898)
adicionar_livro(banco, "A Hora da Estrela", 1977)
print("Novo id:", dom)

atualizar_ano(banco, dom, 1899)
print(dict(buscar_livro(banco, dom)))

apagar_livro(banco, 2)
for livro in listar_livros(banco):
    print(livro["titulo"], livro["ano"])

print(buscar_livro(banco, 2))
```

Saída:

```text
Novo id: 1
{'id': 1, 'titulo': 'Dom Casmurro', 'ano': 1899}
Dom Casmurro 1899
None
```

- `cursor.lastrowid` é o `id` que o banco acabou de dar para a linha nova. Devolver esse valor permite que quem chamou encontre a linha depois.
- Toda função recebe `banco` como parâmetro, então as mesmas funções funcionam com um banco em arquivo ou com um banco `":memory:"` (muito útil para testes, módulo 07).
- `buscar_livro` devolve `None` quando o id não existe, o que quem chamou pode conferir com `if livro is None:`.

### Levando dados do JSON para uma tabela

Quando você troca um aplicativo de JSON para banco de dados, precisa copiar os dados antigos uma vez. Isso se chama **migração**. Aqui o texto JSON está escrito direto no código para o exemplo rodar em qualquer lugar; na vida real, você leria do arquivo com `json.load` (módulo 06).

```python
import json
import sqlite3

dados_antigos = """
[
    {"titulo": "Dom Casmurro", "ano": 1899},
    {"titulo": "A Hora da Estrela", "ano": 1977},
    {"titulo": "Iracema", "ano": 1865}
]
"""
livros = json.loads(dados_antigos)

banco = sqlite3.connect(":memory:")
banco.execute("CREATE TABLE livros (id INTEGER PRIMARY KEY, titulo TEXT NOT NULL, ano INTEGER)")

for livro in livros:
    banco.execute("INSERT INTO livros (titulo, ano) VALUES (?, ?)", (livro["titulo"], livro["ano"]))
banco.commit()

quantidade = banco.execute("SELECT COUNT(*) FROM livros").fetchone()[0]
print(f"{quantidade} livros migrados")
print(banco.execute("SELECT titulo FROM livros WHERE ano < 1890").fetchall())
```

Saída:

```text
3 livros migrados
[('Iracema',)]
```

O `for` manda um `INSERT` por item, sempre com marcadores. Um único `commit()` no final salva todos juntos.

Um programa de migração de verdade, lendo o arquivo antigo e escrevendo um arquivo de banco:

<!-- no-verify -->
```python
import json
import sqlite3
from contextlib import closing

with open("livros.json", encoding="utf-8") as arquivo:
    livros = json.load(arquivo)

with closing(sqlite3.connect("biblioteca.db")) as banco:
    banco.execute("CREATE TABLE IF NOT EXISTS livros (id INTEGER PRIMARY KEY, titulo TEXT NOT NULL, ano INTEGER)")
    for livro in livros:
        banco.execute("INSERT INTO livros (titulo, ano) VALUES (?, ?)", (livro["titulo"], livro["ano"]))
    banco.commit()
    print(f"{len(livros)} livros migrados")
```

Rode uma migração uma vez só, ou você vai copiar os mesmos livros duas vezes.

## Erros comuns

### Esquecer a vírgula numa tupla de um valor só

<!-- error -->
```python
import sqlite3
banco = sqlite3.connect(":memory:")
banco.execute("CREATE TABLE livros (id INTEGER PRIMARY KEY, titulo TEXT)")
banco.execute("INSERT INTO livros (titulo) VALUES (?)", ("Iracema"))
```

```text
sqlite3.ProgrammingError: Incorrect number of bindings supplied. The current statement uses 1, and there are 7 supplied.
```

A mensagem diz: "número errado de valores; o comando usa 1, e foram passados 7". `("Iracema")` é só o texto `"Iracema"` entre parênteses. O SQLite então trata cada letra como um valor separado: I, r, a, c, e, m, a. São 7 valores para 1 marcador. Em inglês, cada valor ligado a um `?` se chama *binding*. Correção: `("Iracema",)`.

### Quantidade diferente de `?` e de valores

<!-- error -->
```python
import sqlite3
banco = sqlite3.connect(":memory:")
banco.execute("CREATE TABLE livros (id INTEGER PRIMARY KEY, titulo TEXT, ano INTEGER)")
banco.execute("INSERT INTO livros (titulo, ano) VALUES (?, ?)", ("Iracema",))
```

```text
sqlite3.ProgrammingError: Incorrect number of bindings supplied. The current statement uses 2, and there are 1 supplied.
```

Dois `?` precisam de dois valores. Conte: `("Iracema", 1865)`.

### Colocar aspas em volta do `?`

```python
import sqlite3
banco = sqlite3.connect(":memory:")
banco.execute("CREATE TABLE livros (id INTEGER PRIMARY KEY, titulo TEXT)")
banco.execute("INSERT INTO livros (titulo) VALUES ('Iracema')")
linha = banco.execute("SELECT * FROM livros WHERE titulo = '?'", ()).fetchone()
print(linha)
```

```text
None
```

Com aspas, `'?'` deixa de ser um marcador: vira o texto "um ponto de interrogação". A consulta procura um livro chamado literalmente `?`. Escreva o `?` sem aspas e passe o valor: `banco.execute("SELECT * FROM livros WHERE titulo = ?", ("Iracema",))`.

### Esquecer o commit

<!-- no-verify -->
```python
import sqlite3

banco = sqlite3.connect("biblioteca.db")
banco.execute("INSERT INTO livros (titulo, ano) VALUES (?, ?)", ("Iracema", 1865))
banco.close()
```

Nenhum erro aparece, mas na próxima vez que você abrir o `biblioteca.db`, Iracema não está lá. A mudança estava pendente e o `close()` jogou fora. Depois de `INSERT`, `UPDATE` ou `DELETE`, chame `banco.commit()`. Colocar o `commit()` dentro das funções do repositório (como no `adicionar_livro` acima) faz com que você não consiga esquecer.

### Criar uma tabela que já existe

<!-- error -->
```python
import sqlite3
banco = sqlite3.connect(":memory:")
banco.execute("CREATE TABLE livros (id INTEGER PRIMARY KEY, titulo TEXT)")
banco.execute("CREATE TABLE livros (id INTEGER PRIMARY KEY, titulo TEXT)")
```

```text
sqlite3.OperationalError: table livros already exists
```

A mensagem diz: "a tabela livros já existe". Com um banco em arquivo, isso acontece na segunda vez que você roda o programa. Correção: `CREATE TABLE IF NOT EXISTS livros (...)`.

## Exercícios

### Preveja a saída

#### Exercício 1: fetchone e fetchall

```python
import sqlite3
banco = sqlite3.connect(":memory:")
banco.executescript("""
    CREATE TABLE notas (id INTEGER PRIMARY KEY, texto TEXT);
    INSERT INTO notas (texto) VALUES ('comprar leite');
    INSERT INTO notas (texto) VALUES ('ligar para a mãe');
""")
print(len(banco.execute("SELECT * FROM notas").fetchall()))
print(banco.execute("SELECT texto FROM notas WHERE id = 2").fetchone())
print(banco.execute("SELECT texto FROM notas WHERE id = 3").fetchone())
```

<details>
<summary>Ver resposta</summary>

```text
2
('ligar para a mãe',)
None
```

`fetchall` devolve uma lista com 2 linhas. `fetchone` devolve uma tupla, ou `None` quando nada bate.

</details>

#### Exercício 2: O nome traiçoeiro

```python
import sqlite3
banco = sqlite3.connect(":memory:")
banco.execute("CREATE TABLE pessoas (id INTEGER PRIMARY KEY, nome TEXT)")
nome = "D'Ávila"
banco.execute("INSERT INTO pessoas (nome) VALUES (?)", (nome,))
print(banco.execute("SELECT nome FROM pessoas").fetchone()[0])
```

<details>
<summary>Ver resposta</summary>

```text
D'Ávila
```

Com um marcador, o apóstrofo é só parte do valor. Com uma f-string, o apóstrofo teria fechado o texto do SQL antes da hora e causado um erro.

</details>

### Conserte o erro

#### Exercício 3: A busca que quebra

Esta busca deveria imprimir `('Iracema', 1865)`. Ela quebra. Conserte.

<!-- error -->
```python
import sqlite3
banco = sqlite3.connect(":memory:")
banco.execute("CREATE TABLE livros (id INTEGER PRIMARY KEY, titulo TEXT, ano INTEGER)")
banco.execute("INSERT INTO livros (titulo, ano) VALUES (?, ?)", ("Iracema", 1865))
print(banco.execute("SELECT titulo, ano FROM livros WHERE titulo = ?", ("Iracema")).fetchone())
```

```text
sqlite3.ProgrammingError: Incorrect number of bindings supplied. The current statement uses 1, and there are 7 supplied.
```

<details>
<summary>Ver resposta</summary>

```python
import sqlite3
banco = sqlite3.connect(":memory:")
banco.execute("CREATE TABLE livros (id INTEGER PRIMARY KEY, titulo TEXT, ano INTEGER)")
banco.execute("INSERT INTO livros (titulo, ano) VALUES (?, ?)", ("Iracema", 1865))
print(banco.execute("SELECT titulo, ano FROM livros WHERE titulo = ?", ("Iracema",)).fetchone())
```

```text
('Iracema', 1865)
```

`("Iracema")` não é uma tupla. A vírgula em `("Iracema",)` é que transforma em tupla.

</details>

#### Exercício 4: A busca insegura

Este código funciona, mas tem um problema de segurança. Qual é, e como consertar?

<!-- no-verify -->
```python
def buscar_por_autor(banco, autor):
    return banco.execute(f"SELECT titulo FROM livros WHERE autor = '{autor}'").fetchall()
```

<details>
<summary>Ver resposta</summary>

Ele monta o SQL com uma f-string, então está aberto a **injeção de SQL**: alguém poderia passar um texto como `x' OR '1'='1` e receber todas as linhas. Ele também quebra com nomes que têm apóstrofo. Use um marcador:

<!-- no-verify -->
```python
def buscar_por_autor(banco, autor):
    return banco.execute("SELECT titulo FROM livros WHERE autor = ?", (autor,)).fetchall()
```

</details>

### Escreva você

#### Exercício 5: Um repositório de tarefas

Escreva estas funções para uma tabela `tarefas` (`id`, `titulo` texto obrigatório, `feita` inteiro, 0 para não feita e 1 para feita):

- `criar_tabela(banco)`
- `adicionar_tarefa(banco, titulo)`: insere com `feita = 0` e devolve o id novo
- `concluir_tarefa(banco, id_tarefa)`: muda para `feita = 1`
- `tarefas_pendentes(banco)`: devolve os títulos das tarefas não feitas, em ordem de título

Teste com `":memory:"`: acrescente "Regar as plantas", "Comprar café" e "Pagar o aluguel", conclua "Comprar café" e imprima os títulos pendentes.

<details>
<summary>Dica</summary>

O SQLite não tem um tipo Verdadeiro/Falso, então 0 e 1 são o jeito comum de guardar sim/não. Lembre do `banco.commit()` nas funções que mudam dados.

</details>

<details>
<summary>Ver resposta</summary>

```python
import sqlite3

def criar_tabela(banco):
    banco.execute("""
        CREATE TABLE IF NOT EXISTS tarefas (
            id INTEGER PRIMARY KEY,
            titulo TEXT NOT NULL,
            feita INTEGER
        )
    """)

def adicionar_tarefa(banco, titulo):
    cursor = banco.execute("INSERT INTO tarefas (titulo, feita) VALUES (?, 0)", (titulo,))
    banco.commit()
    return cursor.lastrowid

def concluir_tarefa(banco, id_tarefa):
    banco.execute("UPDATE tarefas SET feita = 1 WHERE id = ?", (id_tarefa,))
    banco.commit()

def tarefas_pendentes(banco):
    linhas = banco.execute("SELECT titulo FROM tarefas WHERE feita = 0 ORDER BY titulo").fetchall()
    return [linha[0] for linha in linhas]

banco = sqlite3.connect(":memory:")
criar_tabela(banco)
adicionar_tarefa(banco, "Regar as plantas")
cafe = adicionar_tarefa(banco, "Comprar café")
adicionar_tarefa(banco, "Pagar o aluguel")
concluir_tarefa(banco, cafe)
print(tarefas_pendentes(banco))
```

```text
['Pagar o aluguel', 'Regar as plantas']
```

</details>

#### Exercício 6: Migrar uma lista de compras

Você tem este texto JSON de uma versão antiga do seu aplicativo. Crie uma tabela `itens` (`id`, `nome`, `quantidade`), copie cada item para ela com marcadores, depois imprima cada item como `3 x maçãs`, em ordem de nome. Use `sqlite3.Row` para ler as colunas pelo nome.

<!-- no-verify -->
```python
antigo = '[{"nome": "maçãs", "quantidade": 3}, {"nome": "pão", "quantidade": 1}, {"nome": "leite", "quantidade": 2}]'
```

<details>
<summary>Ver resposta</summary>

```python
import json
import sqlite3

antigo = '[{"nome": "maçãs", "quantidade": 3}, {"nome": "pão", "quantidade": 1}, {"nome": "leite", "quantidade": 2}]'
itens = json.loads(antigo)

banco = sqlite3.connect(":memory:")
banco.row_factory = sqlite3.Row
banco.execute("CREATE TABLE itens (id INTEGER PRIMARY KEY, nome TEXT NOT NULL, quantidade INTEGER)")
for item in itens:
    banco.execute("INSERT INTO itens (nome, quantidade) VALUES (?, ?)", (item["nome"], item["quantidade"]))
banco.commit()

for linha in banco.execute("SELECT * FROM itens ORDER BY nome"):
    print(f"{linha['quantidade']} x {linha['nome']}")
```

```text
2 x leite
3 x maçãs
1 x pão
```

</details>

#### Exercício 7: Das linhas para objetos

Junte esta aula com o módulo 08. Escreva uma classe `Livro` com `id`, `titulo` e `ano`, e um `@classmethod` `de_linha(cls, linha)` que monta um `Livro` a partir de um `sqlite3.Row`. Carregue todos os livros de uma tabela e imprima cada um com um `__str__` como `#1 Dom Casmurro (1899)`.

<details>
<summary>Ver resposta</summary>

```python
import sqlite3

class Livro:
    def __init__(self, id, titulo, ano):
        self.id = id
        self.titulo = titulo
        self.ano = ano

    @classmethod
    def de_linha(cls, linha):
        return cls(linha["id"], linha["titulo"], linha["ano"])

    def __str__(self):
        return f"#{self.id} {self.titulo} ({self.ano})"

banco = sqlite3.connect(":memory:")
banco.row_factory = sqlite3.Row
banco.executescript("""
    CREATE TABLE livros (id INTEGER PRIMARY KEY, titulo TEXT NOT NULL, ano INTEGER);
    INSERT INTO livros (titulo, ano) VALUES ('Dom Casmurro', 1899);
    INSERT INTO livros (titulo, ano) VALUES ('A Hora da Estrela', 1977);
""")

livros = [Livro.de_linha(linha) for linha in banco.execute("SELECT * FROM livros")]
for livro in livros:
    print(livro)
```

```text
#1 Dom Casmurro (1899)
#2 A Hora da Estrela (1977)
```

Esse padrão (linhas do banco entrando, objetos saindo) é o que o projeto final usa para as peças de cerâmica.

</details>

## Revisão

#### Revisão 1: SQL (aula anterior)

Escreva o SQL (só o texto) para mostrar o `nome` de toda linha de uma tabela `plantas` cujo `lugar` é `'cozinha'`, em ordem de nome.

<details>
<summary>Ver resposta</summary>

```sql
SELECT nome FROM plantas WHERE lugar = 'cozinha' ORDER BY nome
```

A partir do Python, com marcador: `banco.execute("SELECT nome FROM plantas WHERE lugar = ? ORDER BY nome", ("cozinha",))`.

</details>

#### Revisão 2: with e arquivos (módulo 04)

O que o `with` faz por você em `with open("notas.txt") as arquivo:`, e qual ferramenta desta aula dá o mesmo benefício para um banco de dados?

<details>
<summary>Ver resposta</summary>

O `with` fecha o arquivo automaticamente quando o bloco termina, mesmo que aconteça um erro dentro dele. Para uma conexão com o banco, `with closing(sqlite3.connect("app.db")) as banco:` (do `contextlib`) faz o mesmo: fecha a conexão no fim do bloco.

</details>

#### Revisão 3: Classes com regras (módulo 08)

O que este código imprime?

```python
class Estoque:
    def __init__(self, quantidade):
        self.quantidade = quantidade

    def retirar(self, porcao):
        if porcao > self.quantidade:
            raise ValueError("estoque insuficiente")
        self.quantidade = self.quantidade - porcao

estoque = Estoque(5)
estoque.retirar(2)
try:
    estoque.retirar(10)
except ValueError as erro:
    print(erro, estoque.quantidade)
```

<details>
<summary>Ver resposta</summary>

```text
estoque insuficiente 3
```

O primeiro `retirar(2)` funciona (5 - 2 = 3). O segundo gera o erro antes de mudar qualquer coisa, então a quantidade continua 3.

</details>

## Resumo

- `sqlite3.connect("arquivo.db")` abre (ou cria) um banco; `banco.execute(sql)` roda SQL; `fetchall()` devolve todas as linhas, `fetchone()` devolve uma linha ou `None`.
- `banco.row_factory = sqlite3.Row` permite ler as colunas pelo nome: `linha["titulo"]`.
- Passe sempre os valores com marcadores `?` e uma tupla (`(valor,)` para um valor só). Nunca coloque valores no SQL com f-strings: isso abre a porta para a injeção de SQL.
- Depois de `INSERT`, `UPDATE` ou `DELETE`, chame `banco.commit()`, e feche a conexão quando terminar.
- Mantenha o SQL dentro de funções pequenas (um repositório), para o resto do programa nunca precisar saber SQL.

## Se você travar

- **`Incorrect number of bindings supplied`** ("número errado de valores"): conte os seus `?` e os seus valores. Com um valor só, a tupla precisa de vírgula: `(titulo,)`.
- **Os dados somem na próxima vez que você roda o programa:** faltou o `banco.commit()` depois de `INSERT`, `UPDATE` ou `DELETE`.
- **`table ... already exists`** na segunda execução: use `CREATE TABLE IF NOT EXISTS`.
- **Uma busca não encontra nada:** você colocou aspas em volta do `?` (`'?'`)? Tire. Depois veja [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Você pode seguir para a próxima aula se consegue:

- [ ] Inserir uma linha a partir do Python usando `?`, e explicar por que não usar uma f-string
- [ ] Usar `fetchone()` para buscar uma linha pelo id e tratar o caso `None`
- [ ] Lembrar de chamar `commit()` depois de mudar dados

<!-- nav:start -->

---

[← Anterior: SQL básico](01-sql-basico.md) · [Índice](../README.md) · [Próxima: 10 · HTTP e a web →](../10-web/README.md)

<!-- nav:end -->
