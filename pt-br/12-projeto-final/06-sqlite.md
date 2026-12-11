# Marco 6: SQLite

> **Em uma frase:** as peças saem de um arquivo JSON e vão para um banco de dados de verdade, para você achar e mudar uma peça sem reescrever todas as outras.

**Tempo:** cerca de 2 a 3 horas · **Você precisa de:** [Marco 5](05-classe-peca.md) e [09 · Bancos de dados](../09-bancos-de-dados/README.md) · **Ao final você vai saber:** desenhar uma tabela, ler e escrever nela pelo Python com segurança usando `?`, migrar dados antigos e testar com um banco na memória

## Objetivo

Levar os dados do `pecas.json` para um banco de dados de verdade, o **SQLite**, para buscar e atualizar uma peça sem reescrever o arquivo inteiro toda vez.

## Pré-requisitos

Módulo 09: [SQL básico](../09-bancos-de-dados/01-sql-basico.md) (`CREATE TABLE`, `INSERT`, `SELECT`, `UPDATE`, `WHERE`) e [o módulo `sqlite3`](../09-bancos-de-dados/02-sqlite.md).

## O que você vai construir

- Um arquivo de banco de dados `atanor.db`, com uma tabela `pecas`.
- O `atanor/armazenamento.py` reescrito com funções pequenas, uma para cada operação (isso costuma ser chamado de **repositório**: o único lugar do programa que conversa com o banco).
- Um script, rodado uma vez só, que copia o seu `pecas.json` para dentro do banco.

Por que mudar? Com JSON, para avançar **uma** peça você carrega **todas**, muda uma e escreve **todas** de volta. Com um banco, você manda um `UPDATE` para uma linha só. Isso também deixa o servidor web do marco 7 atender vários pedidos com segurança.

O SQLite já vem com o Python: não precisa instalar nada. O banco inteiro é um arquivo só.

Os comandos de SQL (`SELECT`, `WHERE`...) são em inglês, porque fazem parte da linguagem. Os nomes da tabela e das colunas são escolha nossa, então ficam em português.

## Passo a passo

### Passo 1: A tabela

Escreva o `CREATE TABLE` da tabela `pecas`. Cada coluna é um atributo da `Peca`, mais um `id`. O `historico` é um dicionário, então guardamos esse dicionário como texto JSON.

<details>
<summary>Ver resposta</summary>

```python
import sqlite3

ESQUEMA = """
CREATE TABLE IF NOT EXISTS pecas (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    nome        TEXT NOT NULL,
    argila      TEXT NOT NULL,
    tecnica     TEXT NOT NULL,
    esmalte     TEXT NOT NULL DEFAULT '',
    temperatura INTEGER NOT NULL DEFAULT 0,
    notas       TEXT NOT NULL DEFAULT '',
    criada      TEXT NOT NULL,
    etapa       TEXT NOT NULL,
    historico   TEXT NOT NULL
)
"""

conn = sqlite3.connect(":memory:")
conn.execute(ESQUEMA)
colunas = [linha[1] for linha in conn.execute("PRAGMA table_info(pecas)")]
print(colunas)
```

Saída:

```text
['id', 'nome', 'argila', 'tecnica', 'esmalte', 'temperatura', 'notas', 'criada', 'etapa', 'historico']
```

- `":memory:"` cria um banco que vive só na memória, perfeito para experimentos e testes. No programa você vai usar `"atanor.db"`.
- `INTEGER PRIMARY KEY AUTOINCREMENT` dá a cada peça um número único, escolhido pelo banco.
- `IF NOT EXISTS` deixa você rodar isso toda vez que o programa começa, sem erro.

</details>

### Passo 2: Insira uma peça

Escreva `inserir_peca(conn, peca)`, que insere uma `Peca` e devolve o `id` novo. Use `?` para colocar os valores no SQL, nunca f-strings.

<details>
<summary>Ver resposta</summary>

```python
import json
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("""CREATE TABLE pecas (id INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT, argila TEXT,
    tecnica TEXT, esmalte TEXT, temperatura INTEGER, notas TEXT, criada TEXT, etapa TEXT, historico TEXT)""")


class Peca:
    def __init__(self, nome, argila, tecnica, esmalte="", temperatura=0, notas="", criada="2026-11-08"):
        self.id = None
        self.nome, self.argila, self.tecnica = nome, argila, tecnica
        self.esmalte, self.temperatura, self.notas = esmalte, temperatura, notas
        self.criada = criada
        self.etapa = "modelada"
        self.historico = {"modelada": criada}


def inserir_peca(conn, peca):
    cursor = conn.execute(
        """INSERT INTO pecas (nome, argila, tecnica, esmalte, temperatura, notas, criada, etapa, historico)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
        (peca.nome, peca.argila, peca.tecnica, peca.esmalte, peca.temperatura,
         peca.notas, peca.criada, peca.etapa, json.dumps(peca.historico)),
    )
    conn.commit()
    peca.id = cursor.lastrowid
    return peca.id


print(inserir_peca(conn, Peca("Tigela azul", "grés", "torno")))
print(inserir_peca(conn, Peca("Vaso pequeno", "porcelana", "modelagem manual")))
```

Saída:

```text
1
2
```

Por que `?` e não uma f-string? Se uma peça se chamasse `Caneca d'água`, o apóstrofo quebraria o SQL. Pior: um nome mal-intencionado poderia rodar qualquer comando no seu banco (esse ataque se chama **injeção de SQL**). Com `?`, o `sqlite3` passa os valores separados, com segurança.

`conn.commit()` torna a mudança permanente. Sem ele, a inserção se perde quando o programa fecha.

</details>

### Passo 3: Leia as peças de volta

Escreva `linha_para_peca(linha)` e `todas_as_pecas(conn)`. Use `conn.row_factory = sqlite3.Row` para ler as colunas pelo nome, como num dicionário.

<details>
<summary>Ver resposta</summary>

```python
import json
import sqlite3


class Peca:
    def __init__(self, nome, argila, tecnica, criada="2026-11-08"):
        self.id = None
        self.nome, self.argila, self.tecnica = nome, argila, tecnica
        self.criada = criada
        self.etapa = "modelada"
        self.historico = {"modelada": criada}

    def __str__(self):
        return f"{self.nome} ({self.argila}, {self.tecnica}) - {self.etapa}"


conn = sqlite3.connect(":memory:")
conn.row_factory = sqlite3.Row
conn.execute("CREATE TABLE pecas (id INTEGER PRIMARY KEY, nome TEXT, argila TEXT, tecnica TEXT, criada TEXT, etapa TEXT, historico TEXT)")
conn.execute("INSERT INTO pecas (nome, argila, tecnica, criada, etapa, historico) VALUES ('Tigela azul', 'grés', 'torno', '2026-11-01', 'secando', '{\"modelada\": \"2026-11-01\", \"secando\": \"2026-11-02\"}')")


def linha_para_peca(linha):
    peca = Peca(linha["nome"], linha["argila"], linha["tecnica"], linha["criada"])
    peca.id = linha["id"]
    peca.etapa = linha["etapa"]
    peca.historico = json.loads(linha["historico"])
    return peca


def todas_as_pecas(conn):
    linhas = conn.execute("SELECT * FROM pecas ORDER BY id")
    return [linha_para_peca(linha) for linha in linhas]


for peca in todas_as_pecas(conn):
    print(peca.id, peca, peca.historico)
```

Saída:

```text
1 Tigela azul (grés, torno) - secando {'modelada': '2026-11-01', 'secando': '2026-11-02'}
```

`json.dumps` transforma um dicionário em texto (para guardar). `json.loads` transforma o texto de volta em dicionário (para ler). O `s` do final vem de "string", texto em inglês.

</details>

### Passo 4: Ache uma peça e atualize

Escreva:

- `obter_peca(conn, peca_id)`: devolve uma `Peca` ou `None`.
- `buscar_por_nome(conn, nome)`: busca sem diferenciar maiúsculas de minúsculas.
- `atualizar_etapa(conn, peca)`: guarda a nova `etapa` e o `historico` de uma peça.

<details>
<summary>Ver resposta</summary>

```python
import json
import sqlite3

conn = sqlite3.connect(":memory:")
conn.row_factory = sqlite3.Row
conn.execute("CREATE TABLE pecas (id INTEGER PRIMARY KEY, nome TEXT, etapa TEXT, historico TEXT)")
conn.execute("INSERT INTO pecas (nome, etapa, historico) VALUES ('Tigela azul', 'modelada', '{\"modelada\": \"2026-11-01\"}')")


def obter_peca(conn, peca_id):
    linha = conn.execute("SELECT * FROM pecas WHERE id = ?", (peca_id,)).fetchone()
    return dict(linha) if linha else None


def buscar_por_nome(conn, nome):
    linha = conn.execute("SELECT * FROM pecas WHERE lower(nome) = lower(?)", (nome,)).fetchone()
    return dict(linha) if linha else None


def atualizar_etapa(conn, peca_id, etapa, historico):
    conn.execute("UPDATE pecas SET etapa = ?, historico = ? WHERE id = ?",
                 (etapa, json.dumps(historico), peca_id))
    conn.commit()


peca = buscar_por_nome(conn, "TIGELA AZUL")
historico = json.loads(peca["historico"])
historico["secando"] = "2026-11-02"
atualizar_etapa(conn, peca["id"], "secando", historico)

print(obter_peca(conn, 1)["etapa"])
print(obter_peca(conn, 99))
```

Saída:

```text
secando
None
```

Para o exemplo ficar curto, ele usa dicionários. No seu `armazenamento.py`, `obter_peca` e `buscar_por_nome` devolvem `linha_para_peca(linha)`, e `atualizar_etapa(conn, peca)` lê `peca.etapa`, `peca.historico` e `peca.id`.

`(peca_id,)` com vírgula é uma tupla com um item só. Sem a vírgula, o Python enxerga só um número entre parênteses, e o `sqlite3` reclama.

Um detalhe: o `lower()` do SQLite só transforma letras sem acento. `"ÁGUA"` não vira `"água"` lá dentro. Para os nomes de peças do dia a dia, isso raramente atrapalha.

</details>

### Passo 5: O novo `armazenamento.py`

Junte tudo em `atanor/armazenamento.py`, com uma função `conectar(caminho="atanor.db")` que abre o banco e cria a tabela se precisar.

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
# atanor/armazenamento.py
import json
import sqlite3

from atanor.peca import Peca

ESQUEMA = """
CREATE TABLE IF NOT EXISTS pecas (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    nome        TEXT NOT NULL,
    argila      TEXT NOT NULL,
    tecnica     TEXT NOT NULL,
    esmalte     TEXT NOT NULL DEFAULT '',
    temperatura INTEGER NOT NULL DEFAULT 0,
    notas       TEXT NOT NULL DEFAULT '',
    criada      TEXT NOT NULL,
    etapa       TEXT NOT NULL,
    historico   TEXT NOT NULL
)
"""


def conectar(caminho="atanor.db"):
    conn = sqlite3.connect(caminho)
    conn.row_factory = sqlite3.Row
    conn.execute(ESQUEMA)
    return conn


def linha_para_peca(linha):
    peca = Peca(linha["nome"], linha["argila"], linha["tecnica"], linha["esmalte"],
                linha["temperatura"], linha["notas"], linha["criada"])
    peca.id = linha["id"]
    peca.etapa = linha["etapa"]
    peca.historico = json.loads(linha["historico"])
    return peca


def inserir_peca(conn, peca):
    cursor = conn.execute(
        """INSERT INTO pecas (nome, argila, tecnica, esmalte, temperatura, notas, criada, etapa, historico)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
        (peca.nome, peca.argila, peca.tecnica, peca.esmalte, peca.temperatura,
         peca.notas, peca.criada, peca.etapa, json.dumps(peca.historico)),
    )
    conn.commit()
    peca.id = cursor.lastrowid
    return peca.id


def todas_as_pecas(conn):
    return [linha_para_peca(linha) for linha in conn.execute("SELECT * FROM pecas ORDER BY id")]


def obter_peca(conn, peca_id):
    linha = conn.execute("SELECT * FROM pecas WHERE id = ?", (peca_id,)).fetchone()
    return linha_para_peca(linha) if linha else None


def buscar_por_nome(conn, nome):
    linha = conn.execute("SELECT * FROM pecas WHERE lower(nome) = lower(?)", (nome,)).fetchone()
    return linha_para_peca(linha) if linha else None


def atualizar_etapa(conn, peca):
    conn.execute("UPDATE pecas SET etapa = ?, historico = ? WHERE id = ?",
                 (peca.etapa, json.dumps(peca.historico), peca.id))
    conn.commit()
```

Acrescente também `self.id = None` no `Peca.__init__` e inclua `"id"` no `para_dict`.

No `main.py`, abra a conexão uma vez só (`conn = conectar()`) e chame essas funções em vez de carregar e guardar a lista inteira.

</details>

### Passo 6: Migre os dados antigos

Escreva o `migrar.py`, um script para rodar **uma vez só**: ele lê o `pecas.json` com a lógica antiga de carregar e insere cada peça no banco.

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
# migrar.py
import json
from pathlib import Path

from atanor.armazenamento import conectar, inserir_peca
from atanor.peca import Peca

origem = Path("pecas.json")
if not origem.exists():
    print("Nada para migrar.")
else:
    conn = conectar()
    with open(origem, "r", encoding="utf-8") as f:
        dados = json.load(f)
    for item in dados:
        inserir_peca(conn, Peca.de_dict(item))
    print(f"{len(dados)} peças migradas para o atanor.db.")
```

```console
PS C:\Users\voce\Projetos\atanor> uv run migrar.py
3 peças migradas para o atanor.db.
```

Rode só uma vez, senão cada peça é inserida duas vezes. Guarde o `pecas.json` como cópia de segurança até ter certeza de que está tudo no banco.

</details>

### Passo 7: Testes com um banco na memória

Atualize o `tests/test_armazenamento.py` para usar `conectar(":memory:")`. Cada teste ganha um banco novinho e vazio.

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
# tests/test_armazenamento.py
import pytest

from atanor.armazenamento import atualizar_etapa, buscar_por_nome, conectar, inserir_peca, obter_peca
from atanor.peca import Peca


@pytest.fixture
def conn():
    return conectar(":memory:")


def test_inserir_e_obter(conn):
    peca_id = inserir_peca(conn, Peca("Tigela", "grés", "torno", criada="2026-11-01"))
    assert obter_peca(conn, peca_id).nome == "Tigela"


def test_atualizar_etapa_mantem_historico(conn):
    peca = Peca("Tigela", "grés", "torno", criada="2026-11-01")
    inserir_peca(conn, peca)
    peca.avancar("2026-11-02")
    atualizar_etapa(conn, peca)
    salva = buscar_por_nome(conn, "tigela")
    assert salva.etapa == "secando"
    assert salva.historico == {"modelada": "2026-11-01", "secando": "2026-11-02"}


def test_peca_que_nao_existe_e_none(conn):
    assert obter_peca(conn, 42) is None
```

Uma **fixture** é uma função que o pytest roda antes de cada teste que pede por ela pelo nome. Aqui, todo teste que tem um parâmetro `conn` recebe um banco novinho.

</details>

## Confira se funciona

```console
PS C:\Users\voce\Projetos\atanor> uv run pytest
.......                                                     [100%]
7 passed in 0.05s
PS C:\Users\voce\Projetos\atanor> uv run main.py
...
> 2
1. Tigela azul (grés, torno) - biscoito
2. Vaso pequeno (porcelana, modelagem manual) - secando
```

Se você tiver o programa gratuito **DB Browser for SQLite**, abra o `atanor.db` com ele e olhe a tabela.

## Commit

```powershell
git add .
git commit -m "Guarda as peças no SQLite e migra do JSON"
git push
```

O `*.db` já está no `.gitignore`.

## Desafios extras

#### Extra 1: Conte por etapa em SQL

Use `GROUP BY` para contar as peças de cada etapa numa consulta só.

<details>
<summary>Ver resposta</summary>

```python
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE pecas (nome TEXT, etapa TEXT)")
conn.executemany("INSERT INTO pecas VALUES (?, ?)",
                 [("Tigela", "secando"), ("Vaso", "modelada"), ("Caneca", "secando")])

for etapa, total in conn.execute("SELECT etapa, COUNT(*) FROM pecas GROUP BY etapa ORDER BY etapa"):
    print(etapa, total)
```

Saída:

```text
modelada 1
secando 2
```

</details>

#### Extra 2: Busque por parte do nome

Devolva todas as peças cujo nome **contém** uma palavra, por exemplo todas as peças com "tigela".

<details>
<summary>Ver resposta</summary>

```python
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE pecas (nome TEXT)")
conn.executemany("INSERT INTO pecas VALUES (?)", [("Tigela azul",), ("Tigela de arroz",), ("Vaso",)])

palavra = "tigela"
linhas = conn.execute("SELECT nome FROM pecas WHERE lower(nome) LIKE ?", (f"%{palavra.lower()}%",))
print([nome for (nome,) in linhas])
```

Saída:

```text
['Tigela azul', 'Tigela de arroz']
```

No `LIKE`, `%` quer dizer "qualquer coisa". Repare que a f-string monta só o **valor** (`%tigela%`), que continua indo pelo `?`. O texto do SQL nunca recebe o que a pessoa digitou.

</details>

## Se você travar

- `sqlite3.OperationalError: no such table: pecas`: a tabela nunca foi criada naquele banco. Confira se `conectar()` roda o `CREATE TABLE IF NOT EXISTS` e se você não está abrindo um arquivo com outro nome.
- `sqlite3.OperationalError: near "...": syntax error`: um erro de digitação no SQL. Leia o texto do SQL devagar; o culpado mais comum é uma vírgula faltando entre as colunas.
- `sqlite3.ProgrammingError: Incorrect number of bindings supplied`: a quantidade de `?` é diferente da quantidade de valores na tupla, ou você passou `(peca_id)` sem a vírgula.
- As mudanças somem quando o programa fecha: falta um `conn.commit()` depois do `INSERT` ou do `UPDATE`.
- Cada peça aparece duas vezes: o `migrar.py` rodou duas vezes. Apague o `atanor.db` e rode uma vez só.
- Continua sem saída? Siga os passos de [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Você pode seguir para o próximo marco se consegue:

- [ ] Explicar por que atualizar uma peça é mais simples com um banco do que com um arquivo JSON.
- [ ] Explicar por que os valores entram no SQL com `?` e nunca com f-string.
- [ ] Rodar os testes com `conectar(":memory:")` e explicar por que cada teste ganha um banco vazio.

<!-- nav:start -->

---

[← Anterior: Marco 5: A classe Peca](05-classe-peca.md) · [Índice](../README.md) · [Próxima: Marco 7: Uma API web →](07-api-web.md)

<!-- nav:end -->
