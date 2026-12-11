# Chamando APIs

> **Em uma frase:** Uma **API** é uma porta que um programa abre para outros programas, e com a biblioteca `requests` o seu código em Python consegue bater nessa porta e receber dados de volta.

**Tempo:** cerca de 60 minutos · **Você precisa de:** [Como a web funciona](01-como-a-web-funciona.md) · **Ao final você vai saber:** buscar JSON em uma API com `requests`, enviar opções com `params` e lidar com erros e tempos de espera.

## Por que importa

Previsão do tempo, cotação do dólar, mapas, catálogos de música, modelos de IA: boa parte dos dados úteis do mundo é oferecida por meio de APIs. Se o seu programa sabe chamar uma API, ele pode usar tudo isso sem você copiar nada à mão.

## Analogia

Um site é o salão de um restaurante, feito para pessoas: pratos bonitos, decoração, música. Uma **API** é o balcão de retirada nos fundos, feito para outros programas: nada de decoração, só a comida na embalagem. Você diz exatamente o que quer, de um jeito padronizado, e recebe uma embalagem padronizada de volta (quase sempre JSON).

## A ideia, passo a passo

### O que é uma API?

**API** é a sigla de Application Programming Interface, "interface de programação de aplicações". Para nós, uma **API web** é um servidor que responde às requisições com dados (quase sempre JSON) em vez de páginas. Cada URL que a API oferece se chama **endpoint**.

Por exemplo, o GitHub tem uma API pública. O endpoint `https://api.github.com/users/octocat` devolve informações sobre o usuário `octocat`. Abra esse endereço no seu navegador agora: você vai ver JSON em vez de uma página bonita.

### Instalando o requests

O Python tem uma ferramenta para HTTP na biblioteca padrão (`urllib`), mas quase todo mundo usa uma biblioteca mais amigável chamada `requests`. Crie um projeto uv para os exemplos desta aula e adicione o `requests` nele (módulo 7):

```powershell
cd ~\Projetos
uv init apis
cd apis
uv add requests
```

Depois, rode cada exemplo com `uv run`, por exemplo `uv run primeira_requisicao.py`.

### A sua primeira requisição

<!-- no-verify -->
```python
import requests

resposta = requests.get("https://api.github.com/users/octocat", timeout=10)

print(resposta.status_code)
print(resposta.headers["Content-Type"])
```

```console
PS C:\Users\voce\Projetos\apis> uv run primeira_requisicao.py
200
application/json; charset=utf-8
```

- `requests.get(url)` envia uma requisição `GET` e espera a resposta.
- O resultado é um **objeto de resposta**. Ele tem o código de status, os cabeçalhos e o corpo.
- `timeout=10` quer dizer "desista se o servidor não responder em 10 segundos". Use sempre um timeout: sem ele, o seu programa pode ficar esperando para sempre.

### Lendo o corpo em JSON

O `resposta.json()` lê o corpo e o transforma em dicionários e listas do Python, como o `json.loads` fez na aula anterior:

<!-- no-verify -->
```python
import requests

resposta = requests.get("https://api.github.com/users/octocat", timeout=10)
usuario = resposta.json()

print(usuario["login"])
print(usuario["name"])
print(f"Repositórios públicos: {usuario['public_repos']}")
```

```console
PS C:\Users\voce\Projetos\apis> uv run ler_usuario.py
octocat
The Octocat
Repositórios públicos: 8
```

Os números podem ser diferentes quando você rodar, porque os dados no GitHub mudam. Isso é normal: uma API entrega dados **ao vivo**. Repare também que as chaves (`login`, `name`, `public_repos`) estão em inglês: quem escolhe os nomes é a API, e você precisa usar exatamente os nomes que ela usa.

Depois que você tem o dicionário, tudo o que aprendeu no módulo 6 vale. Aqui está a mesma ideia com o JSON colado no código, para você praticar sem internet:

```python
import json

corpo = """
{
  "login": "octocat",
  "name": "The Octocat",
  "public_repos": 8,
  "followers": 4000
}
"""
usuario = json.loads(corpo)
print(f"{usuario['name']} (@{usuario['login']}) tem {usuario['followers']} seguidores")
```

Saída:

```text
The Octocat (@octocat) tem 4000 seguidores
```

### Enviando opções com params

Muitas APIs aceitam opções na query string. Você poderia escrevê-las na URL à mão, mas o `requests` consegue montar a query string para você a partir de um dicionário:

<!-- no-verify -->
```python
import requests

resposta = requests.get(
    "https://api.github.com/users/octocat/repos",
    params={"sort": "updated", "per_page": 3},
    timeout=10,
)

print(resposta.url)
for repositorio in resposta.json():
    print("-", repositorio["name"])
```

```console
PS C:\Users\voce\Projetos\apis> uv run repositorios.py
https://api.github.com/users/octocat/repos?sort=updated&per_page=3
- Hello-World
- Spoon-Knife
- octocat.github.io
```

O `resposta.url` mostra a URL final que o `requests` montou. Repare na parte `?sort=updated&per_page=3`.

Se você tiver curiosidade de ver como isso é montado, a biblioteca padrão faz o mesmo:

```python
from urllib.parse import urlencode

parametros = {"sort": "updated", "per_page": 3}
print("https://api.github.com/users/octocat/repos?" + urlencode(parametros))
```

Saída:

```text
https://api.github.com/users/octocat/repos?sort=updated&per_page=3
```

### Conferindo se deu certo

Nem toda requisição dá certo. Confira sempre o código de status antes de usar o corpo:

<!-- no-verify -->
```python
import requests

resposta = requests.get("https://api.github.com/users/esse-usuario-nao-existe-123", timeout=10)

if resposta.status_code == 200:
    print(resposta.json()["name"])
elif resposta.status_code == 404:
    print("Usuário não encontrado.")
else:
    print(f"Algo deu errado: {resposta.status_code}")
```

```console
PS C:\Users\voce\Projetos\apis> uv run conferir.py
Usuário não encontrado.
```

Existe também um atalho: `resposta.raise_for_status()` levanta um erro se o código de status for `4xx` ou `5xx`, e não faz nada se for `2xx`. Combine com o `try`/`except` do módulo 7:

<!-- no-verify -->
```python
import requests

def buscar_usuario(nome_usuario):
    try:
        resposta = requests.get(f"https://api.github.com/users/{nome_usuario}", timeout=10)
        resposta.raise_for_status()
        return resposta.json()
    except requests.exceptions.HTTPError as erro:
        print(f"O servidor disse não: {erro}")
    except requests.exceptions.Timeout:
        print("O servidor demorou demais para responder.")
    except requests.exceptions.ConnectionError:
        print("Não foi possível conectar. Você está on-line?")
    return None

usuario = buscar_usuario("octocat")
if usuario:
    print(usuario["name"])
```

Esse é o padrão para usar em programas de verdade: uma função que ou devolve os dados, ou devolve `None` e explica o que aconteceu.

### Enviando dados com POST

Para criar alguma coisa, você envia um `POST` com um corpo em JSON. O `requests` transforma o seu dicionário em JSON se você usar `json=`:

<!-- no-verify -->
```python
import requests

nova_nota = {"titulo": "Comprar café", "feita": False}
resposta = requests.post("https://exemplo.com/api/notas", json=nova_nota, timeout=10)

print(resposta.status_code)  # 201 se foi criada
```

Na próxima aula você vai criar uma API que recebe exatamente esse tipo de requisição.

### Chaves e limites

Algumas APIs são abertas (como o endpoint de usuários do GitHub). A maioria pede uma **chave de API**, um código secreto que identifica você. Ela costuma ir em um cabeçalho:

<!-- no-verify -->
```python
cabecalhos = {"Authorization": "Bearer SUA-CHAVE-AQUI"}
resposta = requests.get("https://api.exemplo.com/dados", headers=cabecalhos, timeout=10)
```

Nunca escreva uma chave de verdade direto no seu código nem faça commit dela no Git. O módulo 11 mostra como guardar chaves com segurança usando variáveis de ambiente.

As APIs também têm **limites de uso** (rate limits): um número máximo de requisições por hora. O GitHub permite 60 por hora sem chave. Se você passar disso, recebe o status `403` ou `429`. Não chame uma API dentro de um laço que roda milhares de vezes.

### A opção da biblioteca padrão: urllib

Se você não puder instalar pacotes, o próprio `urllib.request` do Python também faz requisições. Ele é mais trabalhoso, e é por isso que a maioria das pessoas prefere o `requests`:

<!-- no-verify -->
```python
import json
from urllib.request import urlopen

with urlopen("https://api.github.com/users/octocat", timeout=10) as resposta:
    usuario = json.loads(resposta.read())

print(usuario["name"])
```

## Erros comuns

### Esquecer os parênteses do json

<!-- no-verify -->
```python
usuario = resposta.json
print(usuario["name"])
```

```text
TypeError: 'method' object is not subscriptable
```

`resposta.json` (sem parênteses) é o próprio método, não o resultado dele. Você já viu esse mesmo erro com `read` e `read()` ao trabalhar com arquivos. Chame o método: `resposta.json()`.

### Usar o corpo antes de conferir o status

Se a requisição falhou, o corpo pode ser uma mensagem de erro em vez dos dados que você espera, e você recebe um `KeyError` confuso mais adiante. Confira o `resposta.status_code` ou chame o `resposta.raise_for_status()` antes.

### Sem timeout

`requests.get(url)` sem `timeout=` pode ficar travado para sempre se o servidor nunca responder. Passe sempre um timeout, como `timeout=10`.

### Rodar o arquivo com o Python errado

```text
ModuleNotFoundError: No module named 'requests'
```

A mensagem diz "não existe um módulo chamado requests". O programa rodou com um Python que não tem o `requests`. Provavelmente você digitou `python arquivo.py`, que ignora o `.venv` do projeto. **Solução:** rode com `uv run arquivo.py`. Se ainda falhar, adicione a biblioteca com `uv add requests` dentro da pasta do projeto.

## Exercícios

### Preveja a saída

#### Exercício 1: Lendo dados aninhados

Uma API devolveu este JSON. O que o código imprime?

<!-- no-verify -->
```python
import json

corpo = '{"cidade": "Lisboa", "previsao": [{"dia": "seg", "max": 21}, {"dia": "ter", "max": 24}]}'
dados = json.loads(corpo)
print(dados["previsao"][1]["dia"], dados["previsao"][1]["max"])
```

<details>
<summary>Ver resposta</summary>

```python
import json

corpo = '{"cidade": "Lisboa", "previsao": [{"dia": "seg", "max": 21}, {"dia": "ter", "max": 24}]}'
dados = json.loads(corpo)
print(dados["previsao"][1]["dia"], dados["previsao"][1]["max"])
```

Saída:

```text
ter 24
```

`dados["previsao"]` é uma lista. O índice `1` é o segundo item, um dicionário com `"dia"` e `"max"`.

</details>

### Conserte o erro

#### Exercício 2: O programa impaciente

Este programa às vezes congela para sempre e às vezes quebra com um `KeyError` confuso. Conserte os dois problemas.

<!-- no-verify -->
```python
import requests

resposta = requests.get("https://api.github.com/users/octocat")
print(resposta.json()["name"])
```

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
import requests

resposta = requests.get("https://api.github.com/users/octocat", timeout=10)
if resposta.status_code == 200:
    print(resposta.json()["name"])
else:
    print(f"A requisição falhou com o status {resposta.status_code}")
```

O `timeout=10` acaba com o congelamento, e conferir o código de status evita usar um corpo de erro como se fossem os dados.

</details>

### Escreva você

#### Exercício 3: Resumo da previsão

Aqui está um corpo JSON como o que uma API de previsão do tempo devolveria. Escreva um programa que imprima uma linha por dia, como `seg: de 14 a 21 graus`, e depois o dia mais quente.

<!-- no-verify -->
```python
corpo = """
{"cidade": "Lisboa", "previsao": [
  {"dia": "seg", "min": 14, "max": 21},
  {"dia": "ter", "min": 15, "max": 24},
  {"dia": "qua", "min": 13, "max": 19}
]}
"""
```

<details>
<summary>Dica</summary>

Use o `json.loads` e depois um laço `for` sobre `dados["previsao"]`. Para achar o dia mais quente, guarde o maior `max` enquanto percorre a lista.

</details>

<details>
<summary>Ver resposta</summary>

```python
import json

corpo = """
{"cidade": "Lisboa", "previsao": [
  {"dia": "seg", "min": 14, "max": 21},
  {"dia": "ter", "min": 15, "max": 24},
  {"dia": "qua", "min": 13, "max": 19}
]}
"""
dados = json.loads(corpo)

mais_quente = dados["previsao"][0]
for dia in dados["previsao"]:
    print(f"{dia['dia']}: de {dia['min']} a {dia['max']} graus")
    if dia["max"] > mais_quente["max"]:
        mais_quente = dia

print(f"Dia mais quente em {dados['cidade']}: {mais_quente['dia']}")
```

Saída:

```text
seg: de 14 a 21 graus
ter: de 15 a 24 graus
qua: de 13 a 19 graus
Dia mais quente em Lisboa: ter
```

</details>

#### Exercício 4: A sua própria função cliente

Escreva uma função `contar_repositorios(nome_usuario)` que chama `https://api.github.com/users/<nome_usuario>` e devolve o número em `public_repos`, ou `None` se qualquer coisa der errado. Use um timeout e `try`/`except`. Teste com `octocat` e com um nome que não existe.

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
import requests

def contar_repositorios(nome_usuario):
    try:
        resposta = requests.get(f"https://api.github.com/users/{nome_usuario}", timeout=10)
        resposta.raise_for_status()
        return resposta.json()["public_repos"]
    except requests.exceptions.RequestException:
        return None

print(contar_repositorios("octocat"))
print(contar_repositorios("esse-usuario-nao-existe-123"))
```

```console
PS C:\Users\voce\Projetos\apis> uv run contar_repositorios.py
8
None
```

O `requests.exceptions.RequestException` é o "pai" de todos os erros do `requests`, então pegar esse erro cobre de uma vez os timeouts, os problemas de conexão e os códigos de status ruins.

</details>

## Revisão

#### Revisão 1: Gravando JSON em um arquivo (módulos 4 e 6)

Salve este dicionário em um arquivo chamado `usuario.json`, depois leia o arquivo de volta e imprima o nome.

<!-- no-verify -->
```python
usuario = {"login": "octocat", "name": "The Octocat"}
```

<details>
<summary>Ver resposta</summary>

```python
import json

usuario = {"login": "octocat", "name": "The Octocat"}

with open("usuario.json", "w", encoding="utf-8") as arquivo:
    json.dump(usuario, arquivo)

with open("usuario.json", "r", encoding="utf-8") as arquivo:
    carregado = json.load(arquivo)

print(carregado["name"])
```

Saída:

```text
The Octocat
```

Isso é um **cache** simples: guardar o que a API devolveu para não precisar pedir de novo.

</details>

#### Revisão 2: Filtrando uma lista de dicionários (módulos 2 e 6)

Imprima só os nomes dos repositórios que têm mais de 100 estrelas.

<!-- no-verify -->
```python
repositorios = [
    {"nome": "Hello-World", "estrelas": 2500},
    {"nome": "repo-de-teste", "estrelas": 3},
    {"nome": "Spoon-Knife", "estrelas": 12000},
]
```

<details>
<summary>Ver resposta</summary>

```python
repositorios = [
    {"nome": "Hello-World", "estrelas": 2500},
    {"nome": "repo-de-teste", "estrelas": 3},
    {"nome": "Spoon-Knife", "estrelas": 12000},
]

for repositorio in repositorios:
    if repositorio["estrelas"] > 100:
        print(repositorio["nome"])
```

Saída:

```text
Hello-World
Spoon-Knife
```

</details>

## Resumo

- Uma **API** é um servidor que responde com dados (quase sempre JSON) em vez de páginas. Cada URL que ela oferece é um **endpoint**.
- `requests.get(url, params=..., timeout=10)` envia uma requisição; `resposta.status_code` e `resposta.json()` leem a resposta.
- Use sempre um `timeout` e confira o status (ou chame `raise_for_status()`) antes de usar o corpo.
- `requests.post(url, json=dados)` envia dados para criar alguma coisa.
- Nunca coloque chaves de API de verdade no seu código.

## Se você travar

- `ModuleNotFoundError: No module named 'requests'`: rode o arquivo com `uv run`, dentro da pasta do projeto onde você rodou `uv add requests`.
- `requests.exceptions.ConnectionError`: confira a sua conexão com a internet e a grafia da URL.
- `KeyError` ao ler a resposta: imprima o `resposta.json()` inteiro primeiro e veja quais chaves existem de verdade.
- Status `403` ou `429`: você bateu no limite de uso da API. Espere uma hora e, enquanto isso, pratique com os exemplos que têm o JSON colado no código.
- Ainda sem saída? Siga os passos de [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Você pode seguir para a próxima aula se consegue, sem olhar:

- [ ] Buscar `https://api.github.com/users/octocat` e imprimir o nome do usuário.
- [ ] Explicar por que toda requisição precisa de `timeout=`.
- [ ] Escrever uma função que devolve os dados, ou `None` quando a requisição falha.

<!-- nav:start -->

---

[← Anterior: Como a web funciona](01-como-a-web-funciona.md) · [Índice](../README.md) · [Próxima: Criando uma API →](03-criando-uma-api.md)

<!-- nav:end -->
