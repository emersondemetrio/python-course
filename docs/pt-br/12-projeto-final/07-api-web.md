# Marco 7: Uma API web

> **Em uma frase:** o Atanor ganha uma página web: o Python vira um servidor que responde com dados, e HTML, CSS e JavaScript mostram as peças no navegador.

**Tempo:** cerca de 3 a 4 horas · **Você precisa de:** [Marco 6](06-sqlite.md) e [10 · Web](../10-web/README.md) · **Ao final você vai saber:** criar uma API com Flask, validar o que chega do navegador, chamar a API pelo JavaScript com `fetch` e testar tudo sem abrir o navegador

## Objetivo

Dar ao Atanor uma interface web. O Python vira um **servidor** com uma API (a parte que responde aos pedidos com dados), e uma página feita com HTML, CSS e JavaScript mostra as peças e deixa você cadastrar novas.

## Pré-requisitos

Módulo 10: [como a web funciona](../10-web/01-como-a-web-funciona.md) (cliente, servidor, métodos HTTP, códigos de status, JSON), [chamando APIs](../10-web/02-chamando-apis.md) e [criando uma API com Flask](../10-web/03-criando-uma-api.md).

## O que você vai construir

| Método | Endereço | O que faz |
|---|---|---|
| `GET` | `/pecas` | Devolve todas as peças em JSON |
| `POST` | `/pecas` | Cria uma peça a partir do JSON enviado |
| `GET` | `/pecas/<id>` | Devolve uma peça |
| `POST` | `/pecas/<id>/avancar` | Passa uma peça para a próxima etapa |
| `GET` | `/` | Entrega a página web |

O caminho de um clique:

```text
Você clica em "Adicionar" → JavaScript (fetch) → HTTP POST /pecas → Flask → armazenamento.py → atanor.db
                                                                                              ↓
A página se atualiza ← o JavaScript lê o JSON ← resposta HTTP ← Flask ←───────────────────────┘
```

Tudo roda no seu próprio computador. O navegador e o servidor conversam pelo endereço `http://127.0.0.1:5000`, que quer dizer "esta máquina".

## Passo a passo

### Passo 1: Instale o Flask

Adicione o Flask ao projeto.

<details>
<summary>Ver resposta</summary>

```powershell
uv add flask
```

O uv instala o Flask na `.venv` e anota a biblioteca no `pyproject.toml` e no `uv.lock`. Faça commit dos dois arquivos.

</details>

### Passo 2: Valide o que chega

Antes de mexer no Flask, escreva uma função pura `validar_peca_nova(dados)`, que recebe um dicionário (o que o navegador manda) e devolve uma lista de mensagens de erro. Lista vazia quer dizer que os dados estão certos.

Regras: `nome`, `argila` e `tecnica` são obrigatórios e não podem estar vazios. A `temperatura`, se vier, tem que ser um número inteiro entre 0 e 1400.

<details>
<summary>Ver resposta</summary>

```python
def validar_peca_nova(dados):
    erros = []
    for campo in ["nome", "argila", "tecnica"]:
        if not str(dados.get(campo, "")).strip():
            erros.append(f"o campo {campo} é obrigatório")
    temperatura = dados.get("temperatura", 0)
    if not isinstance(temperatura, int) or not 0 <= temperatura <= 1400:
        erros.append("a temperatura tem que ser um número inteiro entre 0 e 1400")
    return erros


print(validar_peca_nova({"nome": "Tigela", "argila": "grés", "tecnica": "torno", "temperatura": 1240}))
print(validar_peca_nova({"nome": " ", "argila": "grés", "temperatura": 5000}))
```

Saída:

```text
[]
['o campo nome é obrigatório', 'o campo tecnica é obrigatório', 'a temperatura tem que ser um número inteiro entre 0 e 1400']
```

O servidor **nunca** pode confiar no que o navegador manda. Qualquer pessoa pode mandar qualquer pedido, até sem a sua página. Deixar essa conferência numa função separada facilita testar sem servidor nenhum.

</details>

### Passo 3: A primeira rota

Crie o `app.py` na raiz do projeto com uma rota só, `GET /pecas`, que devolve todas as peças em JSON. Abra `http://127.0.0.1:5000/pecas` no navegador.

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
# app.py
from flask import Flask, jsonify

from atanor.armazenamento import conectar, todas_as_pecas

app = Flask(__name__)


@app.get("/pecas")
def listar_pecas():
    conn = conectar()
    return jsonify([peca.para_dict() for peca in todas_as_pecas(conn)])


if __name__ == "__main__":
    app.run(debug=True)
```

```powershell
uv run app.py
```

O navegador mostra as suas peças em JSON. É isso que uma API devolve: dados, e não uma página.

- `@app.get("/pecas")` liga o endereço `/pecas`, com o método GET, à função logo abaixo.
- A gente abre a conexão **dentro** da função. O Flask pode atender pedidos em linhas de execução (threads) diferentes, e uma conexão do SQLite tem que ficar na thread que a criou.
- `debug=True` reinicia o servidor quando você salva um arquivo e mostra os erros em detalhe. Nunca use isso num servidor aberto para a internet.

</details>

### Passo 4: As outras rotas

Acrescente `POST /pecas`, `GET /pecas/<id>` e `POST /pecas/<id>/avancar`. Devolva os códigos de status certos:

- `201` quando uma peça é criada
- `400` quando os dados estão errados ou a peça já está pronta
- `404` quando a peça não existe

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
# app.py
from datetime import date

from flask import Flask, jsonify, request

from atanor.armazenamento import atualizar_etapa, conectar, inserir_peca, obter_peca, todas_as_pecas
from atanor.peca import ErroDeEtapa, Peca
from atanor.validacao import validar_peca_nova

app = Flask(__name__, static_folder="static", static_url_path="")


@app.get("/")
def inicio():
    return app.send_static_file("index.html")


@app.get("/pecas")
def listar_pecas():
    return jsonify([peca.para_dict() for peca in todas_as_pecas(conectar())])


@app.post("/pecas")
def criar_peca():
    dados = request.get_json(silent=True) or {}
    erros = validar_peca_nova(dados)
    if erros:
        return jsonify(erros=erros), 400
    peca = Peca(
        dados["nome"].strip(), dados["argila"].strip(), dados["tecnica"].strip(),
        dados.get("esmalte", ""), dados.get("temperatura", 0), dados.get("notas", ""),
        date.today().isoformat(),
    )
    inserir_peca(conectar(), peca)
    return jsonify(peca.para_dict()), 201


@app.get("/pecas/<int:peca_id>")
def mostrar_peca(peca_id):
    peca = obter_peca(conectar(), peca_id)
    if peca is None:
        return jsonify(erro="peça não encontrada"), 404
    return jsonify(peca.para_dict())


@app.post("/pecas/<int:peca_id>/avancar")
def avancar_peca(peca_id):
    conn = conectar()
    peca = obter_peca(conn, peca_id)
    if peca is None:
        return jsonify(erro="peça não encontrada"), 404
    try:
        peca.avancar(date.today().isoformat())
    except ErroDeEtapa as erro:
        return jsonify(erro=str(erro)), 400
    atualizar_etapa(conn, peca)
    return jsonify(peca.para_dict())


if __name__ == "__main__":
    app.run(debug=True)
```

Coloque a `validar_peca_nova` em `atanor/validacao.py`.

- `<int:peca_id>` captura o número do endereço e passa para a função. `/pecas/abc` dá 404 automaticamente.
- `request.get_json(silent=True)` lê o JSON enviado. `silent=True` devolve `None` em vez de quebrar se o corpo não for um JSON válido, e o `or {}` transforma isso num dicionário vazio.
- `return jsonify(...), 201` devolve os dados **e** o código de status.

</details>

### Passo 5: Experimente a API pelo terminal

Antes de escrever a página, teste a API com pedidos enviados pelo Python, num segundo terminal, com o servidor rodando.

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
# testar_api.py
import json
from urllib.request import Request, urlopen

BASE = "http://127.0.0.1:5000"

corpo = json.dumps({"nome": "Tigela de arroz", "argila": "grés", "tecnica": "torno"}).encode()
pedido = Request(f"{BASE}/pecas", data=corpo, headers={"Content-Type": "application/json"}, method="POST")
with urlopen(pedido) as resposta:
    print(resposta.status, json.load(resposta))

with urlopen(f"{BASE}/pecas") as resposta:
    for peca in json.load(resposta):
        print(peca["id"], peca["nome"], peca["etapa"])
```

```console
PS C:\Users\voce\Projetos\atanor> uv run testar_api.py
201 {'argila': 'grés', 'criada': '2026-11-08', 'etapa': 'modelada', 'id': 3, 'nome': 'Tigela de arroz', ...}
1 Tigela azul biscoito
2 Vaso pequeno secando
3 Tigela de arroz modelada
```

O `urllib` já vem com o Python. No módulo 10 você talvez tenha usado a biblioteca `requests`, que é mais curta. As duas funcionam.

</details>

### Passo 6: A página

Crie `static/index.html`, `static/style.css` e `static/app.js`. A página tem um formulário (nome, argila, técnica) e uma lista de peças, cada uma com um botão "Avançar". Use `fetch` para chamar a API.

<details>
<summary>Ver resposta</summary>

`static/index.html`:

```html
<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Atanor</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <h1>Atanor</h1>

  <form id="nova-peca">
    <input name="nome" placeholder="Nome" required>
    <input name="argila" placeholder="Argila" required>
    <input name="tecnica" placeholder="Técnica" required>
    <button type="submit">Adicionar</button>
  </form>
  <p id="mensagem"></p>

  <ul id="pecas"></ul>

  <script src="app.js"></script>
</body>
</html>
```

`static/style.css`:

```css
body { font-family: system-ui, sans-serif; max-width: 640px; margin: 2rem auto; padding: 0 1rem; }
form { display: flex; flex-wrap: wrap; gap: 0.5rem; }
input { flex: 1 1 8rem; padding: 0.4rem; }
#pecas { list-style: none; padding: 0; }
#pecas li { display: flex; justify-content: space-between; align-items: center;
            padding: 0.6rem 0; border-bottom: 1px solid #ddd; }
.etapa { color: #666; font-size: 0.9rem; }
#mensagem { color: #b00; }
```

`static/app.js`:

```javascript
const lista = document.querySelector("#pecas");
const formulario = document.querySelector("#nova-peca");
const mensagem = document.querySelector("#mensagem");

async function carregarPecas() {
  const resposta = await fetch("/pecas");
  const pecas = await resposta.json();
  lista.innerHTML = "";
  for (const peca of pecas) {
    const item = document.createElement("li");
    item.innerHTML = `<span>${peca.nome} <span class="etapa">(${peca.etapa})</span></span>`;
    if (peca.etapa !== "queima final") {
      const botao = document.createElement("button");
      botao.textContent = "Avançar";
      botao.addEventListener("click", () => avancar(peca.id));
      item.appendChild(botao);
    }
    lista.appendChild(item);
  }
}

async function avancar(id) {
  const resposta = await fetch(`/pecas/${id}/avancar`, { method: "POST" });
  if (!resposta.ok) {
    mensagem.textContent = (await resposta.json()).erro;
  }
  carregarPecas();
}

formulario.addEventListener("submit", async (evento) => {
  evento.preventDefault();
  const dados = Object.fromEntries(new FormData(formulario));
  const resposta = await fetch("/pecas", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(dados),
  });
  if (resposta.ok) {
    formulario.reset();
    mensagem.textContent = "";
    carregarPecas();
  } else {
    mensagem.textContent = (await resposta.json()).erros.join(", ");
  }
});

carregarPecas();
```

- `evento.preventDefault()` impede o navegador de enviar o formulário do jeito antigo (recarregando a página). Quem envia somos nós, com o `fetch`.
- `Object.fromEntries(new FormData(formulario))` transforma o formulário num objeto como `{nome: "...", argila: "...", tecnica: "..."}`, usando o `name` de cada campo.
- `await` espera o servidor responder antes de rodar a próxima linha.

</details>

### Passo 7: Teste a API sem navegador

O Flask tem um **cliente de teste** que manda pedidos de mentira direto para o seu programa. Escreva testes para criar uma peça e para uma peça que não existe.

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
# tests/test_api.py
import pytest

import app as atanor_app


@pytest.fixture
def cliente(tmp_path, monkeypatch):
    banco = tmp_path / "teste.db"
    conectar_de_verdade = atanor_app.conectar
    monkeypatch.setattr(atanor_app, "conectar", lambda: conectar_de_verdade(banco))
    return atanor_app.app.test_client()


def test_criar_e_listar(cliente):
    resposta = cliente.post("/pecas", json={"nome": "Tigela", "argila": "grés", "tecnica": "torno"})
    assert resposta.status_code == 201
    nomes = [peca["nome"] for peca in cliente.get("/pecas").get_json()]
    assert nomes == ["Tigela"]


def test_peca_invalida(cliente):
    resposta = cliente.post("/pecas", json={"nome": ""})
    assert resposta.status_code == 400


def test_peca_que_nao_existe(cliente):
    assert cliente.get("/pecas/999").status_code == 404
```

`monkeypatch.setattr` troca temporariamente o `conectar` dentro do `app.py`, para os testes usarem um arquivo de banco temporário em vez do seu `atanor.db` de verdade. Depois do teste, tudo volta ao normal.

</details>

## Confira se funciona

```console
PS C:\Users\voce\Projetos\atanor> uv run app.py
 * Running on http://127.0.0.1:5000
```

Abra `http://127.0.0.1:5000` no navegador:

1. Adicione uma peça: ela aparece na lista como `modelada`.
2. Clique em "Avançar" algumas vezes: a etapa muda, e o botão some na `queima final`.
3. Pare o servidor (`Ctrl+C`), ligue de novo e recarregue a página: as peças continuam lá.
4. `uv run pytest` passa.

## Commit

```powershell
git add .
git commit -m "Cria a API com Flask e a página web"
git push
```

## Desafios extras

#### Extra 1: Mostre as peças agrupadas por etapa

No `app.js`, mostre uma seção para cada etapa, na ordem do ciclo de vida. Escreva antes a lógica de agrupar em Python, para ter certeza da ideia.

<details>
<summary>Ver resposta</summary>

```python
ETAPAS = ["modelada", "secando", "biscoito", "esmaltada", "queima final"]
pecas = [
    {"nome": "Tigela", "etapa": "secando"},
    {"nome": "Vaso", "etapa": "modelada"},
    {"nome": "Caneca", "etapa": "secando"},
]

grupos = {etapa: [] for etapa in ETAPAS}
for peca in pecas:
    grupos[peca["etapa"]].append(peca["nome"])

for etapa, nomes in grupos.items():
    if nomes:
        print(f"{etapa}: {', '.join(nomes)}")
```

Saída:

```text
modelada: Vaso
secando: Tigela, Caneca
```

A mesma ideia em JavaScript: crie um objeto com uma lista vazia para cada etapa, coloque cada peça na lista da sua etapa e depois desenhe um `<h2>` e um `<ul>` para cada etapa que não estiver vazia.

</details>

#### Extra 2: Proteja os nomes

Se alguém der a uma peça o nome `<b>Tigela</b>`, a página mostra em negrito, porque o `innerHTML` interpreta HTML. Conserte a `carregarPecas` para que os nomes apareçam sempre como texto puro.

<details>
<summary>Ver resposta</summary>

```javascript
const nome = document.createElement("span");
nome.textContent = `${peca.nome} `;
const etapa = document.createElement("span");
etapa.className = "etapa";
etapa.textContent = `(${peca.etapa})`;
nome.appendChild(etapa);
item.appendChild(nome);
```

O `textContent` nunca interpreta HTML. Aqui é só um negrito, mas o mesmo buraco deixa alguém enfiar um `<script>` na sua página (um ataque chamado **XSS**).

</details>

## Se você travar

- `ModuleNotFoundError: No module named 'flask'`: o Flask não está no projeto. Rode `uv add flask` na pasta do projeto e ligue o servidor com `uv run app.py`, e não com `python app.py`.
- O navegador diz que não consegue conectar: o servidor não está rodando, ou parou com algum erro. Olhe o terminal onde você ligou o servidor.
- `Address already in use` (porta 5000 ocupada): outro servidor (talvez um antigo) continua ligado. Feche com `Ctrl+C`, ou use `app.run(debug=True, port=5001)` e abra `http://127.0.0.1:5001`.
- A página carrega mas a lista fica vazia: abra as ferramentas de desenvolvedor do navegador (`F12`), veja a aba **Console** para erros de JavaScript e a aba **Network** (Rede) para ver o pedido para `/pecas` e a resposta.
- Um pedido devolve `500`: o erro está no Python. Leia o traceback no terminal do servidor, começando pela última linha.
- Continua sem saída? Siga os passos de [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Você pode seguir para o último marco se consegue:

- [ ] Explicar o caminho de um clique em "Adicionar", do navegador até o `atanor.db` e de volta.
- [ ] Explicar por que o servidor confere os dados mesmo o formulário já tendo `required`.
- [ ] Dizer qual código de status a API devolve para uma peça nova, para dados errados e para uma peça que não existe.

<!-- nav:start -->

---

[← Anterior: Marco 6: SQLite](06-sqlite.md) · [Índice](../README.md) · [Próxima: Marco 8: Sugestões →](08-sugestoes.md)

<!-- nav:end -->
