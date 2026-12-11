# Como a web funciona

> **Em uma frase:** Na web, um **cliente** (como o seu navegador) envia uma **requisição** a um **servidor**, e o servidor devolve uma **resposta**.

**Tempo:** cerca de 60 minutos · **Você precisa de:** [SQLite no Python](../09-bancos-de-dados/02-sqlite.md), e JSON do [módulo 6](../06-estruturas-de-dados/03-json.md) · **Ao final você vai saber:** nomear as partes de uma URL, explicar requisições e respostas e ler códigos de status.

## Por que importa

Todo site que você visita, todo aplicativo no seu celular e todo botão "entrar com o Google" funcionam com esse mesmo vaivém. Quando você entende isso, consegue fazer os seus programas em Python buscarem dados em outros serviços e, mais adiante, criar os seus próprios serviços.

## Analogia

Pense em um restaurante. Você é o **cliente**: senta à mesa e pede coisas. A cozinha é o **servidor**: recebe os pedidos, prepara e devolve. O garçom leva o pedido até a cozinha (a **requisição**) e traz o prato de volta para você (a **resposta**).

O cardápio tem regras: você pede pelo nome do prato, pode pedir mudanças ("sem cebola, por favor"), e às vezes a cozinha diz "desculpe, acabou". A web funciona do mesmo jeito. Há regras para como pedir (o HTTP), para como dar nome ao que você quer (a URL) e jeitos padronizados de dizer "aqui está" ou "não temos isso".

## A ideia, passo a passo

### Cliente e servidor

- Um **cliente** é um programa que pede alguma coisa. O seu navegador é um cliente. Um programa em Python que baixa dados também é um cliente.
- Um **servidor** é um programa que fica esperando requisições e responde a elas. Ele costuma rodar em outro computador, em algum lugar, mas também pode rodar no seu próprio computador.

O mesmo computador pode ser as duas coisas. Nas próximas aulas, o seu programa em Python vai primeiro ser um cliente, e depois você vai criar um servidor.

### A URL: o endereço do que você quer

Uma **URL** (Uniform Resource Locator, "localizador uniforme de recursos") é o endereço completo de alguma coisa na web. Vamos desmontar uma:

```text
https://api.exemplo.com:443/livros/42?formato=curto&idioma=pt
```

| Parte | No exemplo | O que significa |
|---|---|---|
| Esquema | `https` | As regras (o protocolo) usadas na conversa. `https` é HTTP com criptografia. |
| Host | `api.exemplo.com` | Com qual computador conversar. |
| Porta | `443` | Por qual "porta" desse computador. Normalmente fica escondida, porque o `https` usa a 443 e o `http` usa a 80 por padrão. |
| Caminho | `/livros/42` | Qual coisa você quer nesse servidor. |
| Query string | `?formato=curto&idioma=pt` | Opções extras, em pares `nome=valor` ligados por `&`. |

O Python consegue desmontar uma URL para você com o `urllib.parse`, da biblioteca padrão:

```python
from urllib.parse import urlparse, parse_qs

url = "https://api.exemplo.com:443/livros/42?formato=curto&idioma=pt"
partes = urlparse(url)

print(partes.scheme)
print(partes.hostname)
print(partes.port)
print(partes.path)
print(parse_qs(partes.query))
```

Saída:

```text
https
api.exemplo.com
443
/livros/42
{'formato': ['curto'], 'idioma': ['pt']}
```

O `parse_qs` devolve uma lista para cada nome porque o mesmo nome pode aparecer mais de uma vez em uma query string.

### HTTP: a língua das requisições e respostas

**HTTP** (HyperText Transfer Protocol, "protocolo de transferência de hipertexto") é o conjunto de regras que clientes e servidores usam para conversar. Uma requisição é só texto. Quando o seu navegador abre uma página, ele envia algo assim:

```text
GET /livros/42 HTTP/1.1
Host: api.exemplo.com
Accept: application/json
```

E o servidor responde algo assim:

```text
HTTP/1.1 200 OK
Content-Type: application/json

{"id": 42, "titulo": "O Pequeno Príncipe"}
```

Toda requisição tem um **método**, um **caminho**, alguns **cabeçalhos** (headers) e, às vezes, um **corpo** (body). Toda resposta tem um **código de status**, alguns **cabeçalhos** e quase sempre um **corpo**.

### Métodos: o que você quer fazer

O método é o verbo da requisição. Estes quatro são os mais comuns:

| Método | Significado | Versão restaurante |
|---|---|---|
| `GET` | Ler alguma coisa. | "Posso ver o cardápio?" |
| `POST` | Criar alguma coisa nova. | "Quero pedir uma sopa." |
| `PUT` | Substituir ou atualizar alguma coisa. | "Troque a minha sopa por uma salada, por favor." |
| `DELETE` | Remover alguma coisa. | "Pode cancelar a minha sobremesa." |

Quando você digita uma URL no navegador e aperta Enter, o navegador sempre envia um `GET`.

### Códigos de status: como foi?

O código de status é um número de três dígitos no começo de toda resposta. O primeiro dígito diz a família:

- `2xx`: deu certo.
- `4xx`: o **cliente** errou (pediu algo que não existe, enviou dados ruins).
- `5xx`: o **servidor** teve um problema.

Os que você mais vai ver:

| Código | Nome | Significado |
|---|---|---|
| `200` | OK | Deu tudo certo, aqui está a resposta. |
| `201` | Created | A coisa nova que você enviou (com `POST`) foi criada. |
| `400` | Bad Request | A sua requisição estava errada, por exemplo faltando dados. |
| `404` | Not Found | A coisa que você pediu não existe. |
| `500` | Internal Server Error | O servidor quebrou enquanto cuidava da sua requisição. |

Aqui vai uma pequena função que transforma um código em uma frase, usando o que você aprendeu sobre `if`:

```python
def explicar(codigo):
    if 200 <= codigo < 300:
        return f"{codigo}: sucesso"
    elif 400 <= codigo < 500:
        return f"{codigo}: o cliente errou"
    elif 500 <= codigo < 600:
        return f"{codigo}: o servidor teve um problema"
    return f"{codigo}: outra coisa"

for codigo in [200, 201, 404, 500]:
    print(explicar(codigo))
```

Saída:

```text
200: sucesso
201: sucesso
404: o cliente errou
500: o servidor teve um problema
```

### Cabeçalhos: informações extras

**Cabeçalhos** (headers) são linhas `Nome: valor` que viajam junto com as requisições e as respostas. São como bilhetes grudados no pedido. Alguns comuns:

- `Content-Type: application/json` diz "o corpo é JSON".
- `Accept: application/json` diz "por favor, me responda em JSON".
- `Authorization: Bearer abc123` leva uma chave ou um token que prova quem você é.

Em Python, os cabeçalhos costumam ser escritos como um dicionário:

<!-- no-verify -->
```python
cabecalhos = {"Accept": "application/json", "User-Agent": "meu-primeiro-cliente"}
```

Os nomes dos cabeçalhos (`Accept`, `User-Agent`) ficam em inglês: eles fazem parte das regras do HTTP.

### JSON: a língua comum

Clientes e servidores podem ser escritos em linguagens diferentes (Python, JavaScript, Java...). Para se entenderem, eles costumam enviar os dados como **JSON**, o formato de texto que você aprendeu no módulo 6. Ele é quase igual aos dicionários e às listas do Python.

```python
import json

corpo = '{"id": 42, "titulo": "O Pequeno Príncipe", "disponivel": true}'
livro = json.loads(corpo)

print(livro["titulo"])
print(livro["disponivel"])
```

Saída:

```text
O Pequeno Príncipe
True
```

Repare que o JSON escreve `true` em minúsculas e o Python escreve `True`. O `json.loads` traduz para você. No caminho contrário, o `json.dumps` transforma um dicionário do Python em texto JSON:

```python
import json

pedido = {"prato": "sopa", "quantidade": 2, "observacoes": None}
print(json.dumps(pedido))
```

Saída:

```text
{"prato": "sopa", "quantidade": 2, "observacoes": null}
```

### localhost e portas

Quando você criar um servidor neste módulo, ele vai rodar **no seu próprio computador**. O seu computador chama a si mesmo de `localhost` (ou pelo número `127.0.0.1`).

Um computador pode rodar vários servidores ao mesmo tempo. Cada um escuta em uma **porta** diferente, um número como `5000` ou `8000`. Então `http://localhost:5000/` quer dizer "converse com o servidor do meu próprio computador que escuta na porta 5000".

### Vendo as requisições no navegador

O seu navegador consegue mostrar cada requisição que uma página faz. Experimente agora:

1. Abra qualquer site no Chrome ou no Edge.
2. Aperte `F12` (ou clique com o botão direito na página e escolha **Inspecionar**).
3. Clique na aba **Network** (ou **Rede**).
4. Recarregue a página com `F5`.

Cada linha é uma requisição. Clique em uma e olhe a aba **Headers** (ou **Cabeçalhos**): você vai ver a URL, o método, o código de status e os cabeçalhos. A aba **Response** (ou **Preview**) mostra o que voltou. Essa ferramenta vai ser a sua melhor amiga quando alguma coisa não funcionar.

## Erros comuns

### Confundir o cliente com o servidor

Quando algo dá errado, primeiro pergunte: "quem está fazendo a requisição, e quem está respondendo?" Um `404` quer dizer que o servidor não encontrou o que o cliente pediu. Normalmente a correção está na URL que o cliente usou, não no servidor.

### Esquecer que JSON é texto

O que viaja pela rede é **texto**. Você precisa transformá-lo em um dicionário antes de usá-lo como um:

<!-- error -->
```python
corpo = '{"titulo": "O Pequeno Príncipe"}'
print(corpo["titulo"])
```

```text
TypeError: string indices must be integers, not 'str'
```

A mensagem diz "índices de string precisam ser inteiros". `corpo` é uma string, não um dicionário. Use o `json.loads` primeiro:

```python
import json

corpo = '{"titulo": "O Pequeno Príncipe"}'
livro = json.loads(corpo)
print(livro["titulo"])
```

Saída:

```text
O Pequeno Príncipe
```

### Usar aspas simples no JSON

O JSON só aceita **aspas duplas**. O Python aceita aspas simples, mas o JSON não:

<!-- error -->
```python
import json

json.loads("{'titulo': 'O Pequeno Príncipe'}")
```

```text
json.decoder.JSONDecodeError: Expecting property name enclosed in double quotes: line 1 column 2 (char 1)
```

A mensagem diz "esperava um nome de propriedade entre aspas duplas". Escreva o JSON com aspas duplas, ou monte um dicionário do Python e deixe o `json.dumps` escrever o JSON para você.

## Exercícios

### Preveja a saída

#### Exercício 1: As partes de uma URL

O que este código imprime?

<!-- no-verify -->
```python
from urllib.parse import urlparse

partes = urlparse("https://loja.exemplo.com/produtos/7?cor=azul")
print(partes.hostname)
print(partes.path)
print(partes.query)
```

<details>
<summary>Ver resposta</summary>

```python
from urllib.parse import urlparse

partes = urlparse("https://loja.exemplo.com/produtos/7?cor=azul")
print(partes.hostname)
print(partes.path)
print(partes.query)
```

Saída:

```text
loja.exemplo.com
/produtos/7
cor=azul
```

O host é o computador, o caminho é a coisa nesse computador, e a query é tudo o que vem depois do `?`, sem o `?`.

</details>

#### Exercício 2: Entra JSON, sai Python

O que este código imprime?

<!-- no-verify -->
```python
import json

texto = '{"nome": "Ana", "admin": false, "telefone": null}'
usuario = json.loads(texto)
print(usuario["admin"], usuario["telefone"])
```

<details>
<summary>Ver resposta</summary>

```python
import json

texto = '{"nome": "Ana", "admin": false, "telefone": null}'
usuario = json.loads(texto)
print(usuario["admin"], usuario["telefone"])
```

Saída:

```text
False None
```

O `false` do JSON vira o `False` do Python, e o `null` do JSON vira o `None` do Python.

</details>

### Conserte o erro

#### Exercício 3: O pedido quebrado

Este código deveria imprimir `sopa`, mas quebra. Conserte.

<!-- no-verify -->
```python
pedido = '{"prato": "sopa", "quantidade": 1}'
print(pedido["prato"])
```

<details>
<summary>Dica</summary>

Qual é o tipo de `pedido`? É um dicionário ou uma string?

</details>

<details>
<summary>Ver resposta</summary>

```python
import json

pedido = '{"prato": "sopa", "quantidade": 1}'
dados = json.loads(pedido)
print(dados["prato"])
```

Saída:

```text
sopa
```

`pedido` é texto JSON. O `json.loads` transforma esse texto em um dicionário.

</details>

### Escreva você

#### Exercício 4: Qual método?

Escreva uma função `metodo_para(acao)` que recebe uma das palavras `"ler"`, `"criar"`, `"atualizar"` ou `"remover"` e devolve o método HTTP correspondente. Para qualquer outra palavra, devolva `"desconhecido"`. Teste com as quatro palavras e com `"dançar"`.

<details>
<summary>Ver resposta</summary>

```python
def metodo_para(acao):
    metodos = {
        "ler": "GET",
        "criar": "POST",
        "atualizar": "PUT",
        "remover": "DELETE",
    }
    return metodos.get(acao, "desconhecido")

for acao in ["ler", "criar", "atualizar", "remover", "dançar"]:
    print(acao, "->", metodo_para(acao))
```

Saída:

```text
ler -> GET
criar -> POST
atualizar -> PUT
remover -> DELETE
dançar -> desconhecido
```

Um dicionário cai perfeitamente aqui: cada ação aponta para um método, e o `.get` dá um valor padrão quando a chave não existe.

</details>

#### Exercício 5: Monte uma URL

Escreva uma função `url_da_peca(id_peca, idioma)` que devolve uma URL como `https://api.atelie.exemplo/pecas/42?idioma=pt`. Use uma f-string.

<details>
<summary>Ver resposta</summary>

```python
def url_da_peca(id_peca, idioma):
    return f"https://api.atelie.exemplo/pecas/{id_peca}?idioma={idioma}"

print(url_da_peca(42, "pt"))
print(url_da_peca(7, "en"))
```

Saída:

```text
https://api.atelie.exemplo/pecas/42?idioma=pt
https://api.atelie.exemplo/pecas/7?idioma=en
```

Endereços de sites não costumam usar acentos nem espaços, pelo mesmo motivo que os nomes das suas pastas também não usam.

</details>

## Revisão

#### Revisão 1: Contando com um dicionário (módulo 6)

Aqui está uma lista de códigos de status que um servidor devolveu hoje. Conte quantas vezes cada código aparece e imprima o resultado.

<!-- no-verify -->
```python
codigos = [200, 200, 404, 200, 500, 404, 200]
```

<details>
<summary>Ver resposta</summary>

```python
codigos = [200, 200, 404, 200, 500, 404, 200]

contagem = {}
for codigo in codigos:
    contagem[codigo] = contagem.get(codigo, 0) + 1

print(contagem)
```

Saída:

```text
{200: 4, 404: 2, 500: 1}
```

</details>

#### Revisão 2: Pegando um JSON ruim (módulo 7)

Escreva uma função `carregar_com_seguranca(texto)` que devolve o dicionário de um texto JSON, ou `None` se o texto não for um JSON válido. Use `try` e `except json.JSONDecodeError`.

<details>
<summary>Ver resposta</summary>

```python
import json

def carregar_com_seguranca(texto):
    try:
        return json.loads(texto)
    except json.JSONDecodeError:
        return None

print(carregar_com_seguranca('{"ok": true}'))
print(carregar_com_seguranca("isso não é json"))
```

Saída:

```text
{'ok': True}
None
```

</details>

## Resumo

- Um **cliente** envia uma **requisição**; um **servidor** devolve uma **resposta**.
- Uma URL tem um esquema, um host, uma porta opcional, um caminho e uma query string opcional.
- O método diz o que você quer fazer: `GET` lê, `POST` cria, `PUT` atualiza, `DELETE` remove.
- Códigos de status: `2xx` deu certo, `4xx` o cliente errou, `5xx` o servidor teve um problema.
- Os dados costumam viajar como texto JSON: o `json.loads` lê, o `json.dumps` escreve.

## Se você travar

- `TypeError: string indices must be integers` quer dizer que você está usando um texto JSON como se fosse um dicionário. Chame o `json.loads` primeiro (veja "Esquecer que JSON é texto").
- `JSONDecodeError` costuma querer dizer que o texto JSON usa aspas simples ou que falta uma vírgula ou uma aspa.
- Se a aba Network estiver vazia, deixe o DevTools aberto e recarregue a página com `F5`: ele só registra as requisições feitas enquanto está aberto.
- Ainda sem saída? Siga os passos de [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Você pode seguir para a próxima aula se consegue, sem olhar:

- [ ] Apontar o host, o caminho e a query string em `https://loja.exemplo.com/xicaras/12?esmalte=azul`.
- [ ] Dizer qual método você usaria para ler, criar, atualizar e remover alguma coisa.
- [ ] Explicar a diferença entre um `404` e um `500`.

<!-- nav:start -->

---

[← Anterior: 10 · HTTP e a web](README.md) · [Índice](../README.md) · [Próxima: Chamando APIs →](02-chamando-apis.md)

<!-- nav:end -->
