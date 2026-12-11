# JSON

> **Em uma frase:** JSON é um formato de texto para salvar e enviar dados, e ele é quase igual aos dicionários e listas do Python.

**Tempo:** cerca de 50 minutos · **Você precisa de:** [Tuplas e conjuntos](02-tuplas-e-conjuntos.md) e [Arquivos](../04-arquivos/01-arquivos.md) · **Ao final você vai saber:** transformar dados do Python em JSON e de volta, salvar e carregar uma lista de registros num arquivo `.json` e começar com uma lista vazia quando o arquivo ainda não existe

## Por que importa

No módulo 04 você salvou texto em arquivos, uma linha de cada vez. Isso funciona para uma lista simples de nomes, mas e uma lista de contatos, cada um com nome, telefone e cidade? Você teria que inventar seu próprio formato e escrever código para ler de volta. O JSON (pronuncia-se "jêison") resolve isso. É um formato padrão que toda linguagem de programação entende. Sites enviam JSON, aplicativos guardam JSON, e as APIs que você vai usar nos módulos 10 e 11 conversam em JSON. Aprender isso agora quer dizer que seus dados sobrevivem depois que o programa termina, com a forma intacta.

## Analogia

Imagine que você vai se mudar. Seus móveis (seus dados) estão arrumados de um certo jeito nos cômodos (o seu programa). Para mudar, você embala tudo em caixas etiquetadas (o texto JSON). As caixas viajam no caminhão (um arquivo, ou a internet). Na casa nova, você desembala as caixas e os móveis voltam ao lugar.

Transformar dados em texto JSON é **embalar**. Transformar texto JSON de volta em dados é **desembalar**. O módulo `json` do Python faz as duas coisas por você.

## A ideia, passo a passo

### Como o JSON se parece

Aqui está um contato escrito em JSON:

<!-- no-verify -->
```json
{
    "nome": "Ana",
    "telefone": "555-0101",
    "favorito": true,
    "etiquetas": ["trabalho", "família"]
}
```

Parece um dicionário do Python, com algumas pequenas diferenças:

| JSON | Python |
|---|---|
| textos sempre com aspas duplas `"..."` | aspas simples ou duplas |
| `true` e `false` | `True` e `False` |
| `null` | `None` |
| um objeto `{}` | um dicionário |
| um array `[]` | uma lista |

### Embalando: do Python para texto JSON com `json.dumps()`

`json` é um módulo que já vem com o Python. Você importa ele, como importou o `random`. A função `json.dumps()` (leia como "dump string", ou "despejar em texto") transforma dados do Python num texto JSON.

```python
import json

contato = {"nome": "Ana", "favorito": True, "apelido": None}
texto = json.dumps(contato)
print(texto)
print(type(texto))
```

Saída:

```text
{"nome": "Ana", "favorito": true, "apelido": null}
<class 'str'>
```

Repare que o resultado é um **texto** (`str`). O `True` virou `true`, o `None` virou `null` e as aspas viraram aspas duplas.

### Deixando legível com `indent`

Por padrão, fica tudo numa linha só. Acrescente `indent=4` para colocar cada item na sua própria linha, com 4 espaços de recuo:

```python
import json

contato = {"nome": "Ana", "etiquetas": ["trabalho", "família"]}
print(json.dumps(contato, indent=4, ensure_ascii=False))
```

Saída:

```text
{
    "nome": "Ana",
    "etiquetas": [
        "trabalho",
        "família"
    ]
}
```

(O `ensure_ascii=False` serve para manter o acento de "família". Você vai entender ele daqui a pouco.)

### Desembalando: de texto JSON para Python com `json.loads()`

`json.loads()` ("load string", ou "carregar de texto") faz o contrário: lê um texto JSON e entrega dados de verdade do Python.

```python
import json

texto = '{"titulo": "Dom Casmurro", "paginas": 256, "lido": false}'
livro = json.loads(texto)
print(livro["titulo"])
print(livro["paginas"] + 1)
print(livro["lido"])
print(type(livro))
```

Saída:

```text
Dom Casmurro
257
False
<class 'dict'>
```

O texto JSON era só um texto. Depois do `json.loads()`, virou um dicionário, e `256` é um número de verdade, com o qual você pode fazer contas.

### Salvando num arquivo com `json.dump()`

Para salvar direto num arquivo, use `json.dump()` (sem o "s"). Ele recebe os dados e um arquivo aberto. Lembre do módulo 04: `"w"` quer dizer escrever, e substitui o que estava no arquivo.

```python
import json

livros = [
    {"titulo": "Dom Casmurro", "paginas": 256},
    {"titulo": "Emma", "paginas": 474},
]

with open("livros.json", "w", encoding="utf-8") as arquivo:
    json.dump(livros, arquivo, indent=4)

print("Salvo!")
```

Saída:

```text
Salvo!
```

Se você abrir `livros.json` no editor, vai ver:

<!-- no-verify -->
```json
[
    {
        "titulo": "Dom Casmurro",
        "paginas": 256
    },
    {
        "titulo": "Emma",
        "paginas": 474
    }
]
```

### Carregando de um arquivo com `json.load()`

`json.load()` (sem o "s") lê um arquivo aberto e devolve os dados:

```python
import json

with open("livros.json", "w", encoding="utf-8") as arquivo:
    json.dump([{"titulo": "Dom Casmurro", "paginas": 256}], arquivo)

with open("livros.json", "r", encoding="utf-8") as arquivo:
    livros = json.load(arquivo)

for livro in livros:
    print(f"{livro['titulo']}: {livro['paginas']} páginas")
```

Saída:

```text
Dom Casmurro: 256 páginas
```

(O primeiro bloco `with` está aí só para este exemplo criar o arquivo que ele lê. Num programa de verdade, o arquivo já existiria, salvo numa execução anterior.)

Um jeito fácil de lembrar as quatro funções:

| | de/para um texto | de/para um arquivo |
|---|---|---|
| Python para JSON (embalar) | `json.dumps(dados)` | `json.dump(dados, arquivo)` |
| JSON para Python (desembalar) | `json.loads(texto)` | `json.load(arquivo)` |

O **s** é de **string**, que é como o Python chama um texto.

### Acentos e caracteres especiais: `ensure_ascii=False`

Por padrão, o `json` troca letras com acento por uns códigos estranhos:

```python
import json

print(json.dumps({"cidade": "São Paulo"}))
print(json.dumps({"cidade": "São Paulo"}, ensure_ascii=False))
```

Saída:

```text
{"cidade": "S\u00e3o Paulo"}
{"cidade": "São Paulo"}
```

As duas versões são JSON correto, e as duas voltam como `"São Paulo"` quando você carrega. Mas a segunda dá para uma pessoa ler. Em português isso importa muito: quando salvar arquivos com `json.dump()`, use `ensure_ascii=False` junto com `encoding="utf-8"` no `open()`.

### O padrão "carregar ou começar vazio"

Este é o padrão que você vai usar em quase todo programa que salva dados. Na primeira vez que o programa roda, o arquivo ainda não existe, então começamos com uma lista vazia. Depois disso, carregamos o que foi salvo antes.

```python
import json
import os

ARQUIVO = "contatos.json"

def carregar_contatos():
    if not os.path.exists(ARQUIVO):
        return []
    with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)

def salvar_contatos(contatos):
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(contatos, arquivo, indent=4, ensure_ascii=False)

contatos = carregar_contatos()
print(f"Contatos carregados: {len(contatos)}")

contatos.append({"nome": "José", "telefone": "555-0123"})
salvar_contatos(contatos)

print(f"Agora são {len(carregar_contatos())} contato(s)")
```

Saída:

```text
Contatos carregados: 0
Agora são 1 contato(s)
```

O `os.path.exists(ARQUIVO)` responde `True` ou `False`: este arquivo existe? Rode este programa três vezes no seu computador e o número continua crescendo, porque cada execução carrega o que a anterior salvou. São os seus dados sobrevivendo depois que o programa termina.

O nome `ARQUIVO` está em letras maiúsculas por convenção: isso diz a outros programadores "este valor é uma configuração, ele não muda enquanto o programa roda".

## Erros comuns

### Confundir `dump` com `dumps` (e `load` com `loads`)

<!-- error -->
```python
import json

texto = '{"nome": "Ana"}'
dados = json.load(texto)
```

```text
Traceback (most recent call last):
AttributeError: 'str' object has no attribute 'read'
```

O `json.load()` espera um **arquivo** aberto e tenta chamar `.read()` nele. Você deu um texto. Para um texto, use `json.loads(texto)`, com **s**.

### Aspas simples no texto JSON

<!-- error -->
```python
import json

dados = json.loads("{'nome': 'Ana'}")
```

```text
Traceback (most recent call last):
json.decoder.JSONDecodeError: Expecting property name enclosed in double quotes: line 1 column 2 (char 1)
```

A mensagem diz "esperava o nome da propriedade entre aspas duplas". O JSON só aceita aspas duplas para textos. O Python aceita as duas, e é por isso que esse erro é fácil de cometer. Escreva o JSON com aspas duplas por dentro e use aspas simples no texto do Python em volta: `'{"nome": "Ana"}'`.

### Carregar um arquivo que não existe

<!-- error -->
```python
import json

with open("nao_existe.json", "r", encoding="utf-8") as arquivo:
    dados = json.load(arquivo)
```

```text
Traceback (most recent call last):
FileNotFoundError: [Errno 2] No such file or directory: 'nao_existe.json'
```

Na primeira vez que o programa roda, o arquivo ainda não foi criado. Use o padrão "carregar ou começar vazio": confira com `os.path.exists()` antes e devolva uma lista vazia se o arquivo não estiver lá.

### Salvar algo que o JSON não entende

<!-- error -->
```python
import json

etiquetas = {"python", "iniciante"}
print(json.dumps(etiquetas))
```

```text
Traceback (most recent call last):
TypeError: Object of type set is not JSON serializable
```

A mensagem diz "objeto do tipo set não pode ser convertido em JSON". O JSON conhece objetos (dicionários), arrays (listas), textos, números, `true`/`false` e `null`. Ele não conhece conjuntos. Converta antes: `json.dumps(sorted(etiquetas))` salva como lista.

## Exercícios

### Preveja a saída

#### Exercício 1: Do Python para JSON

<!-- no-verify -->
```python
import json

planta = {"nome": "Samambaia", "interna": True, "vendida": False, "preco": None}
print(json.dumps(planta))
```

<details>
<summary>Ver resposta</summary>

```python
import json

planta = {"nome": "Samambaia", "interna": True, "vendida": False, "preco": None}
print(json.dumps(planta))
```

Saída:

```text
{"nome": "Samambaia", "interna": true, "vendida": false, "preco": null}
```

</details>

#### Exercício 2: Do JSON para Python

<!-- no-verify -->
```python
import json

texto = '{"temperaturas": [21, 24, 19], "cidade": "Porto Alegre"}'
clima = json.loads(texto)
print(clima["cidade"])
print(max(clima["temperaturas"]))
print(len(clima))
```

<details>
<summary>Ver resposta</summary>

```python
import json

texto = '{"temperaturas": [21, 24, 19], "cidade": "Porto Alegre"}'
clima = json.loads(texto)
print(clima["cidade"])
print(max(clima["temperaturas"]))
print(len(clima))
```

Saída:

```text
Porto Alegre
24
2
```

`len(clima)` é 2 porque o dicionário tem duas chaves: `"temperaturas"` e `"cidade"`.

</details>

### Conserte o erro

#### Exercício 3: A função errada

Isto deveria transformar o dicionário num texto JSON e imprimir, mas quebra. Conserte.

<!-- no-verify -->
```python
import json

pedido = {"bebida": "latte", "tamanho": "grande"}
print(json.dump(pedido))
```

<details>
<summary>Dica</summary>

Você quer escrever num arquivo ou criar um texto?

</details>

<details>
<summary>Ver resposta</summary>

```python
import json

pedido = {"bebida": "latte", "tamanho": "grande"}
print(json.dumps(pedido))
```

Saída:

```text
{"bebida": "latte", "tamanho": "grande"}
```

O `json.dump()` escreve num arquivo e precisa de um arquivo como segundo argumento. O `json.dumps()` devolve um texto.

</details>

#### Exercício 4: Acentos ilegíveis

O resultado aparece como `{"prato": "Feijoada", "nota": "Deliciosa, n\u00e3o?"}`. Mude o código para o acento sair como uma letra normal.

<!-- no-verify -->
```python
import json

prato = {"prato": "Feijoada", "nota": "Deliciosa, não?"}
print(json.dumps(prato))
```

<details>
<summary>Ver resposta</summary>

```python
import json

prato = {"prato": "Feijoada", "nota": "Deliciosa, não?"}
print(json.dumps(prato, ensure_ascii=False))
```

Saída:

```text
{"prato": "Feijoada", "nota": "Deliciosa, não?"}
```

</details>

### Escreva você

#### Exercício 5: Salvar e carregar uma lista de tarefas

Escreva um programa que:

1. Cria uma lista de três tarefas, em que cada tarefa é um dicionário com `"titulo"` e `"feita"` (`True` ou `False`).
2. Salva a lista em `tarefas.json` com `indent=4`.
3. Carrega de volta do arquivo para uma variável nova.
4. Imprime cada tarefa como `[x] titulo` se estiver feita, ou `[ ] titulo` se não estiver.

<details>
<summary>Dica</summary>

Para o passo 4, dentro do laço: `if tarefa["feita"]: marca = "x"` e `else: marca = " "`.

</details>

<details>
<summary>Ver resposta</summary>

```python
import json

tarefas = [
    {"titulo": "Regar as plantas", "feita": True},
    {"titulo": "Pagar as contas", "feita": False},
    {"titulo": "Ligar para o dentista", "feita": False},
]

with open("tarefas.json", "w", encoding="utf-8") as arquivo:
    json.dump(tarefas, arquivo, indent=4, ensure_ascii=False)

with open("tarefas.json", "r", encoding="utf-8") as arquivo:
    carregadas = json.load(arquivo)

for tarefa in carregadas:
    if tarefa["feita"]:
        marca = "x"
    else:
        marca = " "
    print(f"[{marca}] {tarefa['titulo']}")
```

Saída:

```text
[x] Regar as plantas
[ ] Pagar as contas
[ ] Ligar para o dentista
```

</details>

#### Exercício 6: Um livro de visitas que cresce

Usando o padrão "carregar ou começar vazio", escreva um programa que pede um nome com `input()`, adiciona numa lista salva em `visitas.json` e imprime quantas visitas existem agora. Rode algumas vezes no seu computador.

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
import json
import os

ARQUIVO = "visitas.json"

def carregar_visitas():
    if not os.path.exists(ARQUIVO):
        return []
    with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)

def salvar_visitas(visitas):
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(visitas, arquivo, indent=4, ensure_ascii=False)

visitas = carregar_visitas()
nome = input("Seu nome: ")
visitas.append(nome)
salvar_visitas(visitas)
print(f"Obrigado, {nome}! Já são {len(visitas)} visita(s).")
```

```console
PS C:\Users\voce\Projetos> python visitas.py
Seu nome: Ana
Obrigado, Ana! Já são 1 visita(s).
PS C:\Users\voce\Projetos> python visitas.py
Seu nome: Bruno
Obrigado, Bruno! Já são 2 visita(s).
```

</details>

## Revisão

#### Revisão 1: Registros (dicionários)

O que isto imprime?

<!-- no-verify -->
```python
bichos = [
    {"nome": "Rex", "tipo": "cachorro"},
    {"nome": "Mia", "tipo": "gato"},
    {"nome": "Bob", "tipo": "cachorro"},
]
cachorros = 0
for bicho in bichos:
    if bicho["tipo"] == "cachorro":
        cachorros = cachorros + 1
print(cachorros)
```

<details>
<summary>Ver resposta</summary>

```python
bichos = [
    {"nome": "Rex", "tipo": "cachorro"},
    {"nome": "Mia", "tipo": "gato"},
    {"nome": "Bob", "tipo": "cachorro"},
]
cachorros = 0
for bicho in bichos:
    if bicho["tipo"] == "cachorro":
        cachorros = cachorros + 1
print(cachorros)
```

Saída:

```text
2
```

</details>

#### Revisão 2: Modos de arquivo (módulo 04)

Qual é a diferença entre abrir um arquivo com `"w"` e com `"a"`? Qual dos dois a função `salvar_contatos()` desta lição usa, e por que isso está certo ali?

<details>
<summary>Ver resposta</summary>

`"w"` (de *write*, escrever) apaga o arquivo e escreve do começo. `"a"` (de *append*, acrescentar) mantém o que já está lá e adiciona no final.

`salvar_contatos()` usa `"w"`, e isso está certo: a lista que estamos salvando já contém os contatos antigos (carregamos eles antes) mais o novo. Se usássemos `"a"`, o arquivo ficaria com duas listas JSON grudadas, o que não é JSON válido.

</details>

## Resumo

- JSON é texto parecido com os dicionários e listas do Python, com `true`, `false`, `null` e só aspas duplas.
- `json.dumps()` e `json.loads()` trabalham com textos. `json.dump()` e `json.load()` trabalham com arquivos. O **s** é de **string** (texto).
- Use `indent=4` para deixar legível e `ensure_ascii=False` (com `encoding="utf-8"`) para manter os acentos.
- Carregar ou começar vazio: se o arquivo ainda não existe, comece com `[]`.
- O JSON não guarda conjuntos: transforme em lista antes.

## Se você travar

- **`AttributeError: 'str' object has no attribute 'read'`**: você usou `json.load()` com um texto. Para texto é `json.loads()`.
- **`JSONDecodeError`**: o texto não é JSON válido. As causas mais comuns são aspas simples, uma vírgula sobrando no final ou um arquivo vazio. Abra o arquivo no editor e olhe.
- **`FileNotFoundError`**: o arquivo ainda não existe, ou o terminal está em outra pasta. Rode `pwd` para conferir onde você está, e use o padrão "carregar ou começar vazio".
- Os acentos aparecem como `\u00e3`? Faltou o `ensure_ascii=False`.
- Ainda com dúvida? Veja [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Pode seguir para a próxima lição se você consegue, sem olhar:

- [ ] Dizer qual das quatro funções usar para salvar num arquivo e qual usar para ler um texto.
- [ ] Salvar uma lista de dicionários num `.json` e carregar de volta.
- [ ] Escrever a função que carrega um arquivo ou devolve `[]` quando ele não existe.

<!-- nav:start -->

---

[← Anterior: Tuplas e conjuntos](02-tuplas-e-conjuntos.md) · [Índice](../README.md) · [Próxima: Compreensões →](04-compreensoes.md)

<!-- nav:end -->
