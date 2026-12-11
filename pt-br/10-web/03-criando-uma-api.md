# Criando uma API

> **Em uma frase:** Com a biblioteca **Flask**, poucas linhas de Python transformam as suas funções em um servidor web que navegadores, JavaScript e outros programas podem chamar.

**Tempo:** cerca de 90 minutos · **Você precisa de:** [Chamando APIs](02-chamando-apis.md) · **Ao final você vai saber:** rodar um servidor Flask, escrever rotas que devolvem JSON, receber JSON com `POST` e chamar a sua API de uma página web com `fetch()`.

## Por que importa

Na aula anterior, o seu programa era o cliente. Agora ele vira o **servidor**. É assim que os aplicativos de verdade são feitos: um servidor em Python guarda os dados e as regras, e uma página web (HTML, CSS e JavaScript) mostra tudo de um jeito bonito e conversa com o servidor. Você já conhece as duas metades; esta aula junta as duas.

## Analogia

Criar uma API é como abrir o seu próprio restaurante pequeno. Você escreve o **cardápio** (as rotas: quais URLs existem e o que cada uma faz), contrata um **cozinheiro** para cada prato (uma função em Python para cada rota) e decide o que responder quando alguém pede algo que não está no cardápio (`404`) ou pede do jeito errado (`400`).

O Flask é o prédio e os garçons: ele recebe os pedidos, encontra o cozinheiro certo e leva a resposta de volta. Você só escreve as receitas.

## A ideia, passo a passo

### Preparando o projeto

Crie um novo projeto uv para os exemplos desta aula e adicione o Flask nele (módulo 7):

```powershell
cd ~\Projetos
uv init api-de-tarefas
cd api-de-tarefas
uv add flask
```

Os mesmos comandos funcionam no macOS e no Linux (com `~/Projetos`).

### Olá, servidor

Crie um arquivo chamado `app.py`:

<!-- no-verify -->
```python
from flask import Flask

app = Flask(__name__)

@app.route("/")
def inicio():
    return "Olá do meu primeiro servidor!"
```

Linha por linha:

- `Flask(__name__)` cria o seu app. O `__name__` diz ao Flask onde está o seu arquivo (você conheceu o `__name__` no módulo 7).
- `@app.route("/")` é um **decorador**: ele diz "quando alguém pedir o caminho `/`, chame a função logo abaixo". Você não precisa saber como os decoradores funcionam por dentro para usá-los.
- `inicio()` é uma função normal. O que ela devolver é enviado de volta como o corpo da resposta.

Rode pelo terminal, dentro da pasta do projeto:

```powershell
uv run flask --app app run --debug
```

```console
PS C:\Users\voce\Projetos\api-de-tarefas> uv run flask --app app run --debug
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
Press CTRL+C to quit
```

Abra `http://localhost:5000/` no navegador. Você deve ver a sua mensagem. No terminal, aparece uma linha nova a cada requisição, com o método, o caminho e o código de status:

```console
127.0.0.1 - - [08/Nov/2026 15:30:12] "GET / HTTP/1.1" 200 -
```

- `--app app` diz ao Flask que o seu app está no `app.py`.
- `--debug` reinicia o servidor toda vez que você salva o arquivo e mostra páginas de erro úteis. Use enquanto aprende, nunca em um servidor público de verdade.
- O servidor continua rodando até você apertar `Ctrl+C`. Enquanto ele roda, aquele terminal fica ocupado: abra um segundo terminal se precisar digitar outros comandos.

### Devolvendo JSON

Uma página web devolve HTML. Uma API devolve JSON. O `jsonify` do Flask transforma um dicionário ou uma lista em uma resposta JSON, com o cabeçalho `Content-Type` certo:

<!-- no-verify -->
```python
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/sobre")
def sobre():
    return jsonify({"nome": "API de tarefas", "versao": 1})
```

Abra `http://localhost:5000/sobre` e você vai ver:

```text
{"nome": "API de tarefas", "versao": 1}
```

Dica: nas versões recentes do Flask, devolver um dicionário direto também funciona. Usar o `jsonify` deixa claro que a resposta é JSON.

### Parâmetros na URL

Muitas vezes o caminho traz um valor, como o número em `/tarefas/3`. Escreva-o na rota entre `< >`, e o Flask passa esse valor para a sua função como parâmetro:

<!-- no-verify -->
```python
@app.route("/ola/<nome>")
def ola(nome):
    return jsonify({"mensagem": f"Olá, {nome}!"})

@app.route("/quadrado/<int:numero>")
def quadrado(numero):
    return jsonify({"numero": numero, "quadrado": numero * numero})
```

- `http://localhost:5000/ola/Ana` devolve `{"mensagem": "Olá, Ana!"}`.
- `http://localhost:5000/quadrado/7` devolve `{"numero": 7, "quadrado": 49}`.
- `<int:numero>` diz ao Flask para converter o valor em `int`. Se alguém visitar `/quadrado/abc`, o Flask responde `404` sozinho, porque `abc` não é um número.

### Query strings com request.args

As opções depois do `?` ficam em `request.args`, que funciona como um dicionário:

<!-- no-verify -->
```python
from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/cumprimentar")
def cumprimentar():
    nome = request.args.get("nome", "visitante")
    vezes = request.args.get("vezes", 1, type=int)
    return jsonify({"mensagem": " ".join([f"Oi, {nome}!"] * vezes)})
```

- `/cumprimentar` devolve `{"mensagem": "Oi, visitante!"}`.
- `/cumprimentar?nome=Ana&vezes=2` devolve `{"mensagem": "Oi, Ana! Oi, Ana!"}`.

O `.get` com um valor padrão funciona igualzinho ao `dict.get`. O `type=int` converte o texto em número.

### Uma pequena API de tarefas

Agora vamos construir algo de verdade: uma API para cuidar de uma lista de tarefas. Por enquanto os dados ficam em uma lista do Python, na memória (no módulo 9 você aprendeu a guardá-los em um banco de dados; vai juntar as duas coisas no projeto final).

O plano, o nosso "cardápio":

| Método | Caminho | O que faz | Código de sucesso |
|---|---|---|---|
| `GET` | `/tarefas` | Lista todas as tarefas | `200` |
| `GET` | `/tarefas/<id>` | Mostra uma tarefa | `200` |
| `POST` | `/tarefas` | Cria uma tarefa | `201` |
| `DELETE` | `/tarefas/<id>` | Apaga uma tarefa | `200` |

Troque tudo o que está em `app.py` por:

<!-- no-verify -->
```python
from flask import Flask, jsonify, request

app = Flask(__name__)

tarefas = [
    {"id": 1, "titulo": "Comprar café", "feita": False},
    {"id": 2, "titulo": "Regar as plantas", "feita": True},
]
proximo_id = 3


def buscar_tarefa(id_tarefa):
    for tarefa in tarefas:
        if tarefa["id"] == id_tarefa:
            return tarefa
    return None


@app.route("/tarefas", methods=["GET"])
def listar_tarefas():
    return jsonify(tarefas)


@app.route("/tarefas/<int:id_tarefa>", methods=["GET"])
def mostrar_tarefa(id_tarefa):
    tarefa = buscar_tarefa(id_tarefa)
    if tarefa is None:
        return jsonify({"erro": "Tarefa não encontrada"}), 404
    return jsonify(tarefa)


@app.route("/tarefas", methods=["POST"])
def criar_tarefa():
    global proximo_id
    dados = request.get_json(silent=True)
    if not dados or not dados.get("titulo"):
        return jsonify({"erro": "O campo 'titulo' é obrigatório"}), 400

    tarefa = {"id": proximo_id, "titulo": dados["titulo"], "feita": False}
    tarefas.append(tarefa)
    proximo_id += 1
    return jsonify(tarefa), 201


@app.route("/tarefas/<int:id_tarefa>", methods=["DELETE"])
def apagar_tarefa(id_tarefa):
    tarefa = buscar_tarefa(id_tarefa)
    if tarefa is None:
        return jsonify({"erro": "Tarefa não encontrada"}), 404
    tarefas.remove(tarefa)
    return jsonify({"apagada": id_tarefa})
```

O que há de novo aqui:

- `methods=["POST"]` diz qual método HTTP uma rota aceita. Duas rotas podem dividir o caminho `/tarefas` se usarem métodos diferentes.
- `return jsonify(...), 404` devolve uma **tupla**: o corpo e o código de status. Sem o número, o Flask usa `200`.
- `request.get_json(silent=True)` lê o corpo JSON da requisição como um dicionário. O `silent=True` faz ele devolver `None` em vez de quebrar quando o corpo não é um JSON válido, para que a gente possa responder `400` por conta própria.
- `global proximo_id` deixa a função mudar a variável `proximo_id`, que mora fora dela. Normalmente você evita o `global`, mas ele deixa este primeiro exemplo curto. No projeto final, o banco de dados vai criar os números para você.

As regras da API (buscar, validar, criar) são Python comum, que você já conhece. Aqui está a mesma lógica sem o Flask, para você ver rodando:

```python
tarefas = [
    {"id": 1, "titulo": "Comprar café", "feita": False},
    {"id": 2, "titulo": "Regar as plantas", "feita": True},
]

def buscar_tarefa(id_tarefa):
    for tarefa in tarefas:
        if tarefa["id"] == id_tarefa:
            return tarefa
    return None

def validar(dados):
    if not dados or not dados.get("titulo"):
        return "O campo 'titulo' é obrigatório", 400
    return "ok", 201

print(buscar_tarefa(2))
print(buscar_tarefa(99))
print(validar({"titulo": "Ligar para a mãe"}))
print(validar({}))
```

Saída:

```text
{'id': 2, 'titulo': 'Regar as plantas', 'feita': True}
None
('ok', 201)
("O campo 'titulo' é obrigatório", 400)
```

Repare que a chave é `"titulo"`, sem acento. Em nomes que viajam entre programas (chaves de JSON, endereços, nomes de arquivos), é mais seguro evitar acentos. Nos textos que as pessoas leem, use acentos à vontade.

### Testando a sua API

**Requisições GET** podem ser testadas direto no navegador: abra `http://localhost:5000/tarefas` e `http://localhost:5000/tarefas/1`.

**POST e DELETE** precisam de uma ferramenta. Abra um **segundo terminal** (o primeiro está rodando o servidor).

No PowerShell do Windows, use o `Invoke-RestMethod`:

```powershell
# listar
Invoke-RestMethod http://localhost:5000/tarefas

# criar
Invoke-RestMethod -Method Post -Uri http://localhost:5000/tarefas -ContentType "application/json" -Body '{"titulo": "Ligar para o dentista"}'

# apagar
Invoke-RestMethod -Method Delete -Uri http://localhost:5000/tarefas/1
```

No macOS e no Linux (e também no Windows recente, como `curl.exe`), use o `curl`:

```bash
# listar
curl http://localhost:5000/tarefas

# criar
curl -X POST http://localhost:5000/tarefas -H "Content-Type: application/json" -d '{"titulo": "Ligar para o dentista"}'

# apagar
curl -X DELETE http://localhost:5000/tarefas/1
```

Você também pode testar pelo Python com o `requests`, que aprendeu na aula anterior:

<!-- no-verify -->
```python
import requests

base = "http://localhost:5000"
criada = requests.post(f"{base}/tarefas", json={"titulo": "Ler um capítulo"}, timeout=5)
print(criada.status_code, criada.json())
print(requests.get(f"{base}/tarefas", timeout=5).json())
```

```console
PS C:\Users\voce\Projetos\api-de-tarefas> uv run testar_api.py
201 {'feita': False, 'id': 3, 'titulo': 'Ler um capítulo'}
[{'feita': False, 'id': 1, 'titulo': 'Comprar café'}, {'feita': True, 'id': 2, 'titulo': 'Regar as plantas'}, {'feita': False, 'id': 3, 'titulo': 'Ler um capítulo'}]
```

Repare em duas coisas: o Flask coloca as chaves em ordem alfabética no JSON, e quando você reinicia o servidor, as tarefas novas somem. Elas só existiam na memória. É exatamente esse o problema que um banco de dados resolve.

### Uma página web que conversa com a sua API

Agora entra a parte do HTML e do JavaScript. O Flask serve arquivos HTML de uma pasta chamada `templates`. Crie esta estrutura:

```text
api-de-tarefas/
├── app.py
└── templates/
    └── index.html
```

Adicione esta rota ao `app.py` (e importe o `render_template` lá em cima). Ela substitui a rota `/` do "Olá, servidor", se você ainda tiver aquela:

<!-- no-verify -->
```python
from flask import Flask, jsonify, request, render_template

@app.route("/")
def inicio():
    return render_template("index.html")
```

E crie o `templates/index.html`:

```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <title>Minhas tarefas</title>
</head>
<body>
  <h1>Minhas tarefas</h1>

  <form id="nova-tarefa">
    <input id="titulo" placeholder="O que você precisa fazer?" required>
    <button type="submit">Adicionar</button>
  </form>

  <ul id="lista"></ul>

  <script>
    async function carregarTarefas() {
      const resposta = await fetch("/tarefas");
      const tarefas = await resposta.json();

      const lista = document.querySelector("#lista");
      lista.innerHTML = "";
      for (const tarefa of tarefas) {
        const item = document.createElement("li");
        item.textContent = tarefa.titulo + (tarefa.feita ? " (feita)" : "");
        lista.appendChild(item);
      }
    }

    document.querySelector("#nova-tarefa").addEventListener("submit", async (evento) => {
      evento.preventDefault();
      const campo = document.querySelector("#titulo");

      await fetch("/tarefas", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ titulo: campo.value }),
      });

      campo.value = "";
      carregarTarefas();
    });

    carregarTarefas();
  </script>
</body>
</html>
```

Abra `http://localhost:5000/` e adicione algumas tarefas. Depois abra o DevTools (`F12`), vá até a aba **Network** e adicione mais uma: você vai ver a requisição `POST /tarefas` com o status `201`, seguida de um `GET /tarefas`.

Como as peças se encaixam:

1. O navegador pede `/` ao servidor. O Flask responde com o `index.html`.
2. O JavaScript da página chama `fetch("/tarefas")`. O Flask roda o `listar_tarefas()` e responde com JSON.
3. O JavaScript transforma o JSON em itens `<li>`. O servidor nunca monta o HTML da lista: ele só envia os dados.
4. Quando você envia o formulário, o JavaScript manda um `POST` com um corpo JSON. O Flask roda o `criar_tarefa()`.

O `fetch` do JavaScript faz o mesmo papel do `requests` do Python: os dois são clientes.

### Uma palavra sobre CORS

No exemplo acima, a página e a API vêm do mesmo endereço (`localhost:5000`), então tudo simplesmente funciona. Se você abrir um arquivo HTML de um endereço **diferente** (por exemplo, com dois cliques no arquivo, ou de outra porta) e ele chamar a sua API, o navegador bloqueia a requisição com um erro de **CORS** no console. CORS (Cross-Origin Resource Sharing, "compartilhamento de recursos entre origens") é uma regra de segurança do navegador: uma página só pode chamar outros endereços se esses endereços permitirem.

O jeito mais simples de evitar isso enquanto aprende: sirva as suas páginas pelo próprio Flask, como fizemos. Se você realmente precisar permitir outro endereço, o pacote `flask-cors` faz isso.

## Erros comuns

### "Address already in use"

```text
Address already in use
Port 5000 is in use by another program.
```

A mensagem diz "endereço já em uso". Outro servidor (talvez o seu, em outro terminal) já está usando a porta 5000. Pare ele com `Ctrl+C`, ou rode em outra porta: `uv run flask --app app run --debug --port 5001`.

### 405 Method Not Allowed

Você mandou um `POST` para uma rota que só aceita `GET` (o padrão). Adicione o método à rota: `@app.route("/tarefas", methods=["POST"])`.

### Esquecer o return

<!-- no-verify -->
```python
@app.route("/sobre")
def sobre():
    jsonify({"nome": "API de tarefas"})
```

```text
TypeError: The view function for 'sobre' did not return a valid response. The function either returned None or ended without a return statement.
```

A mensagem diz que a função da rota não devolveu uma resposta válida: ela devolveu `None` ou terminou sem um `return`. Toda função de rota precisa devolver alguma coisa com `return`. Aqui, o `jsonify(...)` cria a resposta, mas ninguém a devolve. Adicione o `return`.

### A página mostra dados velhos ou não muda

Confira se você salvou o arquivo (`Ctrl+S`) e se o servidor está rodando com `--debug`. Para mudanças no HTML, recarregue a página com `Ctrl+F5`, que ignora o cache do navegador.

### Enviar JSON sem o cabeçalho Content-Type

Se o `fetch` ou o `curl` envia um corpo sem `Content-Type: application/json`, o `request.get_json(silent=True)` devolve `None` e a sua API responde `400`. Envie sempre esse cabeçalho junto com corpos em JSON.

## Exercícios

### Preveja a saída

#### Exercício 1: Qual função roda?

Com a API de tarefas acima, qual função roda em cada requisição, e qual código de status volta? (Suponha que as tarefas 1 e 2 existem.)

1. `GET /tarefas/2`
2. `GET /tarefas/42`
3. `POST /tarefas` com o corpo `{"titulo": ""}`
4. `DELETE /tarefas/1`
5. `GET /tarefas/abc`

<details>
<summary>Ver resposta</summary>

1. `mostrar_tarefa(2)`, status `200`.
2. `mostrar_tarefa(42)`, status `404`, porque o `buscar_tarefa` devolve `None`.
3. `criar_tarefa()`, status `400`, porque um título vazio conta como ausente (`not ""` é `True`).
4. `apagar_tarefa(1)`, status `200`.
5. Nenhuma função roda. O `<int:id_tarefa>` não aceita `abc`, então o Flask responde `404` sozinho.

</details>

### Conserte o erro

#### Exercício 2: A rota que nunca cria

Esta rota devolve `405 Method Not Allowed` quando a página envia um `POST`. Encontre os dois problemas.

<!-- no-verify -->
```python
@app.route("/notas")
def criar_nota():
    dados = request.get_json(silent=True)
    nota = {"texto": dados["texto"]}
    notas.append(nota)
    jsonify(nota), 201
```

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
@app.route("/notas", methods=["POST"])
def criar_nota():
    dados = request.get_json(silent=True)
    nota = {"texto": dados["texto"]}
    notas.append(nota)
    return jsonify(nota), 201
```

1. A rota só aceitava `GET` (o padrão). Ela precisa de `methods=["POST"]`.
2. Faltava o `return` na última linha.

Bônus: ela ainda quebraria se o corpo não tivesse `"texto"`. Adicione uma verificação e responda `400`, como no `criar_tarefa`.

</details>

### Escreva você

#### Exercício 3: Marcar como feita

Adicione à API de tarefas uma rota `PUT /tarefas/<id>/feita` que muda `feita` para `True` e devolve a tarefa atualizada. Se a tarefa não existir, devolva `404`. Teste com `Invoke-RestMethod -Method Put` ou `curl -X PUT`.

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
@app.route("/tarefas/<int:id_tarefa>/feita", methods=["PUT"])
def marcar_feita(id_tarefa):
    tarefa = buscar_tarefa(id_tarefa)
    if tarefa is None:
        return jsonify({"erro": "Tarefa não encontrada"}), 404
    tarefa["feita"] = True
    return jsonify(tarefa)
```

```powershell
Invoke-RestMethod -Method Put -Uri http://localhost:5000/tarefas/1/feita
```

Como `tarefa` é o mesmo dicionário que mora dentro da lista `tarefas`, mudar a tarefa muda a lista.

</details>

#### Exercício 4: Filtrar com uma query string

Mude o `listar_tarefas` para que `/tarefas?feita=sim` devolva só as tarefas feitas, `/tarefas?feita=nao` só as que faltam, e `/tarefas` todas. Primeiro escreva o filtro como uma função normal e teste sem o Flask.

<details>
<summary>Dica</summary>

`request.args.get("feita")` devolve o texto `"sim"`, `"nao"` ou `None`. Compare textos, não booleanos.

</details>

<details>
<summary>Ver resposta</summary>

A lógica do filtro, testada sem o Flask:

```python
def filtrar_tarefas(tarefas, feita):
    if feita is None:
        return tarefas
    desejado = feita == "sim"
    return [tarefa for tarefa in tarefas if tarefa["feita"] == desejado]

tarefas = [
    {"id": 1, "titulo": "Comprar café", "feita": False},
    {"id": 2, "titulo": "Regar as plantas", "feita": True},
]
print(filtrar_tarefas(tarefas, None))
print(filtrar_tarefas(tarefas, "sim"))
print(filtrar_tarefas(tarefas, "nao"))
```

Saída:

```text
[{'id': 1, 'titulo': 'Comprar café', 'feita': False}, {'id': 2, 'titulo': 'Regar as plantas', 'feita': True}]
[{'id': 2, 'titulo': 'Regar as plantas', 'feita': True}]
[{'id': 1, 'titulo': 'Comprar café', 'feita': False}]
```

E a rota que usa essa função:

<!-- no-verify -->
```python
@app.route("/tarefas", methods=["GET"])
def listar_tarefas():
    feita = request.args.get("feita")
    return jsonify(filtrar_tarefas(tarefas, feita))
```

Deixar a lógica em uma função separada facilita testar (módulo 7) e mantém a rota curta.

</details>

#### Exercício 5: Mostrar as tarefas feitas na página

Mude o JavaScript do `index.html` para que cada tarefa tenha um botão "Feita" que chama a sua nova rota `PUT /tarefas/<id>/feita` e depois recarrega a lista.

<details>
<summary>Ver resposta</summary>

Troque o laço `for` dentro do `carregarTarefas` por:

```javascript
for (const tarefa of tarefas) {
  const item = document.createElement("li");
  item.textContent = tarefa.titulo + (tarefa.feita ? " (feita)" : "");

  if (!tarefa.feita) {
    const botao = document.createElement("button");
    botao.textContent = "Feita";
    botao.addEventListener("click", async () => {
      await fetch(`/tarefas/${tarefa.id}/feita`, { method: "PUT" });
      carregarTarefas();
    });
    item.appendChild(botao);
  }

  lista.appendChild(item);
}
```

</details>

## Revisão

#### Revisão 1: Salvando no SQLite em vez da memória (módulo 9)

Escreva uma função `adicionar_tarefa(conexao, titulo)` que insere uma tarefa em uma tabela SQLite `tarefas (id INTEGER PRIMARY KEY, titulo TEXT, feita INTEGER)` e devolve o novo número de id. Teste com um banco de dados em memória.

<details>
<summary>Ver resposta</summary>

```python
import sqlite3

def adicionar_tarefa(conexao, titulo):
    cursor = conexao.execute(
        "INSERT INTO tarefas (titulo, feita) VALUES (?, 0)", (titulo,)
    )
    conexao.commit()
    return cursor.lastrowid

conexao = sqlite3.connect(":memory:")
conexao.execute("CREATE TABLE tarefas (id INTEGER PRIMARY KEY, titulo TEXT, feita INTEGER)")

print(adicionar_tarefa(conexao, "Comprar café"))
print(adicionar_tarefa(conexao, "Regar as plantas"))
print(conexao.execute("SELECT id, titulo FROM tarefas").fetchall())
```

Saída:

```text
1
2
[(1, 'Comprar café'), (2, 'Regar as plantas')]
```

Troque a lista `tarefas` da sua API por chamadas assim, e as suas tarefas sobrevivem a um reinício. É exatamente isso que você vai fazer no projeto final.

</details>

#### Revisão 2: Uma classe para a tarefa (módulo 8)

Escreva uma classe `Tarefa` com `titulo` e `feita` (começando como `False`), um método `concluir()` e um método `para_dict()` que devolve um dicionário pronto para o `jsonify`.

<details>
<summary>Ver resposta</summary>

```python
class Tarefa:
    def __init__(self, titulo):
        self.titulo = titulo
        self.feita = False

    def concluir(self):
        self.feita = True

    def para_dict(self):
        return {"titulo": self.titulo, "feita": self.feita}

tarefa = Tarefa("Comprar café")
tarefa.concluir()
print(tarefa.para_dict())
```

Saída:

```text
{'titulo': 'Comprar café', 'feita': True}
```

O `jsonify` não consegue enviar um objeto direto, mas consegue enviar o dicionário que o `para_dict()` devolve.

</details>

## Resumo

- O Flask transforma funções em rotas: `@app.route("/caminho", methods=["GET"])` em cima de uma função que devolve a resposta.
- Rode com `uv run flask --app app run --debug` e abra `http://localhost:5000`.
- Devolva JSON com `jsonify(...)`; devolva outro código de status com `return jsonify(...), 404`.
- Leia valores do caminho com `<int:id>`, da query string com `request.args` e de um corpo JSON com `request.get_json()`.
- Uma página web servida pelo Flask pode chamar a sua API com `fetch()`: o servidor envia os dados, e o JavaScript da página os mostra.

## Se você travar

- `Address already in use`: outro servidor está usando a porta 5000. Pare ele com `Ctrl+C`, ou adicione `--port 5001`.
- `405 Method Not Allowed`: falta o `methods=["POST"]` na rota (ou `PUT`, ou `DELETE`).
- A página não muda: salve o arquivo, procure um erro no terminal que está rodando o Flask e recarregue com `Ctrl+F5`.
- Um erro de CORS no console do navegador: abra a página pelo Flask (`http://localhost:5000/`), e não com dois cliques no arquivo HTML.
- Ainda sem saída? Siga os passos de [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Você pode seguir para a próxima aula se consegue, sem olhar:

- [ ] Iniciar um app Flask com `uv run flask --app app run --debug` e abri-lo no navegador.
- [ ] Escrever uma rota que recebe um id na URL e responde `404` quando esse id não existe.
- [ ] Criar uma tarefa pela sua página web e ver a requisição `POST` na aba Network.

<!-- nav:start -->

---

[← Anterior: Chamando APIs](02-chamando-apis.md) · [Índice](../README.md) · [Próxima: 11 · IA →](../11-ia/README.md)

<!-- nav:end -->
