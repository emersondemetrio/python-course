# Prompts

> **Em uma frase:** Um **prompt** é o texto que você envia ao modelo, e quanto mais claro e completo ele for (tarefa, contexto, dados, formato), mais útil e previsível é a resposta.

**Tempo:** cerca de 75 minutos · **Você precisa de:** [Chamando um LLM](02-chamando-um-llm.md) · **Ao final você vai saber:** escrever um prompt completo, montar prompts a partir dos seus dados com funções, pedir JSON e ler a resposta com segurança, e combinar regras com IA.

## Por que importa

O mesmo modelo pode dar uma resposta vaga e inútil ou uma resposta precisa e pronta para usar. A diferença quase sempre está no prompt. E quando a resposta vai para um **programa** (e não só para uma pessoa ler), você também precisa dela em um formato que o seu código consiga ler, como JSON.

Esta aula também responde a uma pergunta importante: quando você **não** deveria usar IA?

## Analogia

Imagine pedir a uma pessoa recém-contratada no trabalho: "organiza o evento". Você vai receber alguma coisa, mas provavelmente não o que queria. Agora imagine dizer: "Organize um jantar para 12 pessoas na próxima sexta às 20h, orçamento de 600, duas pessoas são vegetarianas, me mande três opções de restaurante em uma lista com nome, preço por pessoa e endereço." Mesma pessoa, resultado muito melhor.

O modelo é essa pessoa recém-contratada: muito capaz, não sabe nada da sua situação e faz exatamente o que as palavras dizem.

## A ideia, passo a passo

### As partes de um bom prompt

Um bom prompt costuma ter:

1. **A tarefa:** o que você quer, como uma instrução clara. "Sugira três jantares", e não "ideias de jantar?".
2. **O contexto:** para quem é e por quê. "Para uma família com duas crianças pequenas, em um dia de semana."
3. **Os dados:** os fatos de que o modelo precisa e que ele não tem como saber. "Temos: arroz, ovos, espinafre, tomates."
4. **As restrições:** os limites. "Pronto em 30 minutos. Sem castanhas."
5. **O formato:** exatamente como a resposta deve ser. "Uma lista numerada, uma linha cada, com o nome e o tempo."

Compare:

```text
Fraco:  Me dá ideias de jantar.

Forte:  Sugira 3 jantares para uma família com duas crianças pequenas, em um dia de semana.
        Ingredientes que temos: arroz, ovos, espinafre, tomates.
        Cada um deve ficar pronto em 30 minutos e não ter castanhas.
        Responda como uma lista numerada, uma linha cada: nome do prato, depois o tempo em minutos.
```

### Montando prompts com funções

Em um programa, os dados mudam toda vez, mas a estrutura do prompt não. Então você escreve uma **função que monta o prompt** a partir dos seus dados. Essa é a parte que você consegue testar sem gastar nada:

```python
def montar_prompt_jantar(ingredientes, pessoas, minutos):
    lista_de_ingredientes = ", ".join(ingredientes)
    return (
        f"Sugira 3 jantares para {pessoas} pessoas.\n"
        f"Ingredientes disponíveis: {lista_de_ingredientes}.\n"
        f"Cada um deve ficar pronto em no máximo {minutos} minutos.\n"
        "Responda como uma lista numerada, uma linha cada: nome do prato, depois o tempo em minutos."
    )

print(montar_prompt_jantar(["arroz", "ovos", "espinafre"], 4, 30))
```

Saída:

```text
Sugira 3 jantares para 4 pessoas.
Ingredientes disponíveis: arroz, ovos, espinafre.
Cada um deve ficar pronto em no máximo 30 minutos.
Responda como uma lista numerada, uma linha cada: nome do prato, depois o tempo em minutos.
```

Depois você envia o prompt com a função `perguntar()` da [aula anterior](02-chamando-um-llm.md):

<!-- no-verify -->
```python
prompt = montar_prompt_jantar(["arroz", "ovos", "espinafre"], 4, 30)
print(perguntar(prompt))
```

### Exemplos dentro do prompt

Quando o formato ou o tom são difíceis de descrever, **mostre** um ou dois exemplos. Os modelos são muito bons em copiar um padrão:

```text
Escreva um lembrete curto e simpático para cada tarefa. Siga o estilo dos exemplos.

Tarefa: regar as plantas
Lembrete: As suas amigas verdes estão com sede! Um pouco de água hoje e elas ficam felizes.

Tarefa: pagar a conta de luz
Lembrete: Rapidinho: a conta de luz está esperando. Dois minutos e pronto!

Tarefa: ligar para o dentista
Lembrete:
```

### Pedindo JSON

Uma lista numerada serve para uma pessoa. Para um programa, você quer **JSON**: assim o `json.loads` transforma a resposta em uma lista ou em um dicionário (módulo 6), e o seu código pode percorrer, salvar em um banco de dados ou enviar para uma página web.

Para receber JSON de um jeito confiável:

- Diga claramente que você quer **só** JSON, sem texto extra.
- Descreva o formato exato, de preferência com um exemplo.

```python
def montar_prompt_json(ingredientes):
    return (
        "Sugira 2 jantares usando estes ingredientes: " + ", ".join(ingredientes) + ".\n"
        "Responda SOMENTE com JSON, sem nenhum outro texto, exatamente neste formato:\n"
        '[{"prato": "nome", "minutos": 20}]'
    )

print(montar_prompt_json(["arroz", "ovos"]))
```

Saída:

```text
Sugira 2 jantares usando estes ingredientes: arroz, ovos.
Responda SOMENTE com JSON, sem nenhum outro texto, exatamente neste formato:
[{"prato": "nome", "minutos": 20}]
```

Uma resposta típica seria:

```text
[{"prato": "Arroz frito com ovo", "minutos": 20}, {"prato": "Omelete de arroz", "minutos": 15}]
```

### Lendo o JSON com segurança

Mesmo com instruções claras, o modelo às vezes acrescenta coisas: uma frase antes do JSON, ou envolve tudo em cercas de código do Markdown (três crases e a palavra `json`). Às vezes o JSON simplesmente vem quebrado. O seu programa não pode quebrar por causa disso.

Então você escreve uma função cuidadosa para ler a resposta: tira as cercas se elas existirem, tenta o `json.loads` e devolve `None` se falhar (o mesmo padrão do módulo 7):

```python
import json

CERCA = "`" * 3  # três crases, escritas assim para esta página aparecer certinho


def ler_resposta_json(texto):
    texto = texto.strip()
    if texto.startswith(CERCA):
        texto = texto.removeprefix(CERCA + "json").removeprefix(CERCA)
        texto = texto.removesuffix(CERCA).strip()
    try:
        return json.loads(texto)
    except json.JSONDecodeError:
        return None


limpa = '[{"prato": "Arroz frito com ovo", "minutos": 20}]'
cercada = CERCA + 'json\n[{"prato": "Omelete de arroz", "minutos": 15}]\n' + CERCA
quebrada = "Claro! Aqui vão algumas ideias: arroz frito com ovo e omelete."

print(ler_resposta_json(limpa))
print(ler_resposta_json(cercada))
print(ler_resposta_json(quebrada))
```

Saída:

```text
[{'prato': 'Arroz frito com ovo', 'minutos': 20}]
[{'prato': 'Omelete de arroz', 'minutos': 15}]
None
```

Depois de ler, confira também o **formato**: é uma lista? Cada item tem as chaves de que você precisa? Nunca suponha.

```python
def jantares_validos(dados):
    if not isinstance(dados, list):
        return []
    resultado = []
    for item in dados:
        if isinstance(item, dict) and "prato" in item and "minutos" in item:
            resultado.append(item)
    return resultado

print(jantares_validos([{"prato": "Sopa", "minutos": 25}, {"nome": "opa"}]))
print(jantares_validos("isso não é uma lista"))
```

Saída:

```text
[{'prato': 'Sopa', 'minutos': 25}]
[]
```

O `isinstance(valor, list)` confere o tipo de um valor: ele devolve `True` se `valor` for uma lista.

### Primeiro as regras, depois a IA

Antes de usar um modelo em uma funcionalidade, pergunte: **alguns `if` resolvem?** Se sim, use os `if`. As regras são:

- **Exatas:** a mesma entrada sempre dá a mesma saída.
- **De graça e instantâneas:** nenhuma chamada a API.
- **Fáceis de testar** (módulo 7) e fáceis de explicar.

O modelo brilha onde é difícil escrever regras: textos criativos, ideias, entender linguagem bagunçada, juntar muitos fatos pequenos em uma sugestão.

Um padrão forte é usar **as duas coisas**: as regras encontram os fatos, e o modelo transforma esses fatos em conselhos simpáticos e criativos.

### Exemplo completo: o que eu faço agora?

Vamos construir um pequeno ajudante de "próximo passo" para as ervas e plantas da casa, com os dados em um banco SQLite (módulo 9). Cada planta tem um nome, quantos dias faz desde a última rega, de quanto em quanto tempo ela precisa de água e onde fica.

**Passo 1: os dados.** Usamos um banco de dados em memória para o exemplo rodar em qualquer lugar:

```python
import sqlite3

conexao = sqlite3.connect(":memory:")
conexao.execute(
    "CREATE TABLE plantas (nome TEXT, dias_sem_agua INTEGER, regar_a_cada_dias INTEGER, local TEXT)"
)
conexao.executemany(
    "INSERT INTO plantas VALUES (?, ?, ?, ?)",
    [
        ("Manjericão", 3, 2, "na janela da cozinha"),
        ("Cacto", 10, 21, "na sala"),
        ("Samambaia", 6, 4, "no banheiro"),
        ("Espada-de-são-jorge", 5, 14, "no quarto"),
    ],
)

linhas = conexao.execute("SELECT nome, dias_sem_agua, regar_a_cada_dias, local FROM plantas").fetchall()
plantas = [
    {"nome": l[0], "dias_sem_agua": l[1], "regar_a_cada_dias": l[2], "local": l[3]}
    for l in linhas
]
print(len(plantas), "plantas carregadas")
```

Saída:

```text
4 plantas carregadas
```

**Passo 2: as regras.** Quais plantas precisam de água? É uma comparação simples, então nada de IA:

<!-- no-verify -->
```python
def precisa_de_agua(planta):
    return planta["dias_sem_agua"] >= planta["regar_a_cada_dias"]

def sugestoes_por_regras(plantas):
    sugestoes = []
    for planta in plantas:
        if precisa_de_agua(planta):
            atraso = planta["dias_sem_agua"] - planta["regar_a_cada_dias"]
            sugestoes.append(f"Regar: {planta['nome']} ({atraso} dia(s) de atraso).")
    return sugestoes

for sugestao in sugestoes_por_regras(plantas):
    print(sugestao)
```

Aqui está tudo junto, verificado:

```python
plantas = [
    {"nome": "Manjericão", "dias_sem_agua": 3, "regar_a_cada_dias": 2, "local": "na janela da cozinha"},
    {"nome": "Cacto", "dias_sem_agua": 10, "regar_a_cada_dias": 21, "local": "na sala"},
    {"nome": "Samambaia", "dias_sem_agua": 6, "regar_a_cada_dias": 4, "local": "no banheiro"},
    {"nome": "Espada-de-são-jorge", "dias_sem_agua": 5, "regar_a_cada_dias": 14, "local": "no quarto"},
]

def precisa_de_agua(planta):
    return planta["dias_sem_agua"] >= planta["regar_a_cada_dias"]

def sugestoes_por_regras(plantas):
    sugestoes = []
    for planta in plantas:
        if precisa_de_agua(planta):
            atraso = planta["dias_sem_agua"] - planta["regar_a_cada_dias"]
            sugestoes.append(f"Regar: {planta['nome']} ({atraso} dia(s) de atraso).")
    return sugestoes

for sugestao in sugestoes_por_regras(plantas):
    print(sugestao)
```

Saída:

```text
Regar: Manjericão (1 dia(s) de atraso).
Regar: Samambaia (2 dia(s) de atraso).
```

Essas sugestões estão sempre certas e não custam nada. Repare que as regras não conseguem dizer, por exemplo, que a samambaia talvez goste de mais umidade, ou dar uma boa ideia para o canto vazio da sala. É aí que o modelo ajuda.

**Passo 3: o prompt, montado a partir dos dados.** Enviamos ao modelo os fatos (incluindo o que as regras encontraram) e pedimos sugestões criativas em JSON:

```python
import json

def montar_prompt_plantas(plantas, resultados_das_regras):
    linhas = []
    for planta in plantas:
        linhas.append(
            f"- {planta['nome']}: fica {planta['local']}, "
            f"regada pela última vez há {planta['dias_sem_agua']} dias, "
            f"precisa de água a cada {planta['regar_a_cada_dias']} dias"
        )
    texto_plantas = "\n".join(linhas)
    ja_avisado = "\n".join("- " + r for r in resultados_das_regras) or "- nada"

    return (
        "Você ajuda uma pessoa iniciante a cuidar das plantas de casa.\n\n"
        f"Estas são as plantas dela:\n{texto_plantas}\n\n"
        f"O nosso aplicativo já avisou:\n{ja_avisado}\n\n"
        "Sugira 2 outras coisas úteis que ela poderia fazer nesta semana. Não repita os avisos de rega.\n"
        "Responda SOMENTE com JSON, sem nenhum outro texto, neste formato:\n"
        + json.dumps([{"planta": "nome", "sugestao": "uma frase curta"}])
    )

plantas = [
    {"nome": "Manjericão", "dias_sem_agua": 3, "regar_a_cada_dias": 2, "local": "na janela da cozinha"},
    {"nome": "Samambaia", "dias_sem_agua": 6, "regar_a_cada_dias": 4, "local": "no banheiro"},
]
regras = ["Regar: Manjericão (1 dia(s) de atraso).", "Regar: Samambaia (2 dia(s) de atraso)."]
print(montar_prompt_plantas(plantas, regras))
```

Saída:

```text
Você ajuda uma pessoa iniciante a cuidar das plantas de casa.

Estas são as plantas dela:
- Manjericão: fica na janela da cozinha, regada pela última vez há 3 dias, precisa de água a cada 2 dias
- Samambaia: fica no banheiro, regada pela última vez há 6 dias, precisa de água a cada 4 dias

O nosso aplicativo já avisou:
- Regar: Manjericão (1 dia(s) de atraso).
- Regar: Samambaia (2 dia(s) de atraso).

Sugira 2 outras coisas úteis que ela poderia fazer nesta semana. Não repita os avisos de rega.
Responda SOMENTE com JSON, sem nenhum outro texto, neste formato:
[{"planta": "nome", "sugestao": "uma frase curta"}]
```

Leia o prompt antes de enviar. Se ele confundiria uma pessoa, provavelmente vai confundir o modelo.

**Passo 4: chamar, ler, combinar.**

<!-- no-verify -->
```python
prompt = montar_prompt_plantas(plantas, sugestoes_por_regras(plantas))
resposta = perguntar(prompt)

sugestoes_ia = ler_resposta_json(resposta) if resposta else None
if not sugestoes_ia:
    sugestoes_ia = []  # o aplicativo continua funcionando sem a IA

print("Faça hoje:")
for sugestao in sugestoes_por_regras(plantas):
    print(" -", sugestao)

print("Ideias para a semana:")
for item in sugestoes_ia:
    print(f" - {item['planta']}: {item['sugestao']}")
```

```console
PS C:\Users\voce\Projetos\ia> uv run plantas.py
Faça hoje:
 - Regar: Manjericão (1 dia(s) de atraso).
 - Regar: Samambaia (2 dia(s) de atraso).
Ideias para a semana:
 - Manjericão: Corte as folhas de cima para ele crescer mais cheio.
 - Samambaia: Borrife água nas folhas, porque samambaias adoram umidade.
```

Repare no desenho: a parte importante e factual (a rega) vem das regras e **sempre funciona**. A parte da IA é um bônus: se a API estiver fora do ar, se a chave estiver faltando ou se o JSON vier quebrado, o programa continua mostrando as sugestões das regras. É assim que você vai construir as sugestões no [projeto final](../12-projeto-final/README.md).

## Erros comuns

### Prompts vagos

"Me ajuda com as minhas plantas" recebe um artigo genérico sobre plantas. Diga o que você quer, dê os seus dados e peça um formato.

### Confiar no JSON de olhos fechados

<!-- error -->
```python
import json

resposta = "Aqui está: [{\"prato\": \"Sopa\"}]"
jantares = json.loads(resposta)
```

```text
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
```

A mensagem diz "esperava um valor na linha 1, coluna 1": logo no primeiro caractere já não havia JSON. O modelo acrescentou uma frase antes do JSON. Leia sempre a resposta com uma função como a `ler_resposta_json`, que devolve `None` em vez de quebrar, e tenha um plano para quando isso acontecer.

### Enviar mais dados do que o necessário

Enviar o seu banco de dados inteiro em todo prompt custa mais, é mais lento e pode vazar informações privadas. Envie só os campos de que o modelo precisa para essa tarefa.

### Usar IA onde uma regra resolve

Se a resposta pode ser calculada (datas, totais, limites, ordenação), calcule no Python. Use o modelo para o que o código não faz bem.

## Exercícios

### Preveja a saída

#### Exercício 1: O que o modelo vai ver

O que este código imprime?

<!-- no-verify -->
```python
def montar_prompt(livro, paginas_restantes):
    return f"Estou lendo '{livro}' e faltam {paginas_restantes} páginas. Sugira um plano de leitura para {paginas_restantes // 20} dias."

print(montar_prompt("Dom Casmurro", 120))
```

<details>
<summary>Ver resposta</summary>

```python
def montar_prompt(livro, paginas_restantes):
    return f"Estou lendo '{livro}' e faltam {paginas_restantes} páginas. Sugira um plano de leitura para {paginas_restantes // 20} dias."

print(montar_prompt("Dom Casmurro", 120))
```

Saída:

```text
Estou lendo 'Dom Casmurro' e faltam 120 páginas. Sugira um plano de leitura para 6 dias.
```

`120 // 20` é `6`. A conta foi feita pelo Python antes de o prompt ser enviado, e não pelo modelo.

</details>

### Conserte o erro

#### Exercício 2: O leitor que quebra

Este programa quebra sempre que o modelo responde qualquer coisa que não seja um JSON perfeito. Faça a `ler_etiquetas` devolver uma lista vazia em vez de quebrar.

<!-- no-verify -->
```python
import json

def ler_etiquetas(resposta):
    return json.loads(resposta)

print(ler_etiquetas('["aconchegante", "rápido"]'))
print(ler_etiquetas("Etiquetas: aconchegante, rápido"))
```

<details>
<summary>Ver resposta</summary>

```python
import json

def ler_etiquetas(resposta):
    try:
        dados = json.loads(resposta)
    except json.JSONDecodeError:
        return []
    if not isinstance(dados, list):
        return []
    return dados

print(ler_etiquetas('["aconchegante", "rápido"]'))
print(ler_etiquetas("Etiquetas: aconchegante, rápido"))
```

Saída:

```text
['aconchegante', 'rápido']
[]
```

Pegar o erro resolve o texto quebrado; conferir com `isinstance` resolve um JSON válido no formato errado (como um dicionário).

</details>

### Escreva você

#### Exercício 3: Melhore o prompt

Reescreva este prompt para que a resposta seja útil para um programa. O programa precisa, para uma lista de 3 títulos de livros, de uma lista de objetos com o título e um resumo de uma frase.

```text
Me fala de alguns livros.
```

<details>
<summary>Ver resposta</summary>

```text
Escreva um resumo de uma frase para cada um destes livros:
- Dom Casmurro
- O Pequeno Príncipe
- Orgulho e Preconceito

Responda SOMENTE com JSON, sem nenhum outro texto, exatamente neste formato:
[{"titulo": "título do livro", "resumo": "uma frase"}]
```

Agora ele tem uma tarefa clara, os dados (os títulos), uma restrição (uma frase) e um formato exato.

</details>

#### Exercício 4: Monte um prompt a partir dos dados

Escreva uma função `montar_prompt_compras(itens)` que recebe uma lista de dicionários como `{"nome": "leite", "dias_restantes": 2}` e devolve um prompt pedindo 2 ideias de receita que usem os itens que vencem primeiro (em 2 dias ou menos). Use as regras para escolher os itens **antes** de montar o prompt. Peça JSON com `receita` e `usa`.

<details>
<summary>Dica</summary>

Primeiro faça uma lista com os nomes que têm `dias_restantes <= 2`. Depois junte os nomes com `", "` e coloque em uma f-string.

</details>

<details>
<summary>Ver resposta</summary>

```python
import json

def montar_prompt_compras(itens):
    vencendo = [item["nome"] for item in itens if item["dias_restantes"] <= 2]
    return (
        "Sugira 2 receitas simples que usem estes ingredientes antes que estraguem: "
        + ", ".join(vencendo) + ".\n"
        "Responda SOMENTE com JSON, sem nenhum outro texto, neste formato:\n"
        + json.dumps([{"receita": "nome", "usa": ["ingrediente"]}])
    )

geladeira = [
    {"nome": "leite", "dias_restantes": 2},
    {"nome": "queijo", "dias_restantes": 10},
    {"nome": "espinafre", "dias_restantes": 1},
]
print(montar_prompt_compras(geladeira))
```

Saída:

```text
Sugira 2 receitas simples que usem estes ingredientes antes que estraguem: leite, espinafre.
Responda SOMENTE com JSON, sem nenhum outro texto, neste formato:
[{"receita": "nome", "usa": ["ingrediente"]}]
```

A regra (os dias restantes) decidiu **quais** itens importam; o modelo só vai fazer a parte criativa.

</details>

#### Exercício 5: Regras e IA juntas

Escreva `proximos_passos(tarefas, resposta_ia)`, em que `tarefas` é uma lista como `{"titulo": "Pagar o aluguel", "dias_de_atraso": 3}` e `resposta_ia` é o texto cru que o modelo devolveu (ou `None`). Ela devolve uma lista de textos: primeiro uma linha para cada tarefa atrasada (regras), depois as ideias da IA, se a `resposta_ia` for um JSON válido (uma lista de textos); se não for, nada a mais. Teste com uma resposta válida e com `None`.

<details>
<summary>Ver resposta</summary>

```python
import json

def proximos_passos(tarefas, resposta_ia):
    passos = []
    for tarefa in tarefas:
        if tarefa["dias_de_atraso"] > 0:
            passos.append(f"Atrasada: {tarefa['titulo']} ({tarefa['dias_de_atraso']} dias)")

    if resposta_ia:
        try:
            ideias = json.loads(resposta_ia)
        except json.JSONDecodeError:
            ideias = []
        if isinstance(ideias, list):
            for ideia in ideias:
                passos.append(f"Ideia: {ideia}")
    return passos

tarefas = [
    {"titulo": "Pagar o aluguel", "dias_de_atraso": 3},
    {"titulo": "Ler um capítulo", "dias_de_atraso": 0},
]
print(proximos_passos(tarefas, '["Programar o pagamento automático do aluguel"]'))
print(proximos_passos(tarefas, None))
```

Saída:

```text
['Atrasada: Pagar o aluguel (3 dias)', 'Ideia: Programar o pagamento automático do aluguel']
['Atrasada: Pagar o aluguel (3 dias)']
```

Mesmo sem resposta da IA, a pessoa ainda recebe a informação mais importante.

</details>

## Revisão

#### Revisão 1: Lendo linhas do SQLite (módulo 9)

Crie uma tabela em memória `livros (titulo TEXT, paginas INTEGER)`, insira dois livros e imprima os títulos dos livros com mais de 300 páginas, usando um `WHERE`.

<details>
<summary>Ver resposta</summary>

```python
import sqlite3

conexao = sqlite3.connect(":memory:")
conexao.execute("CREATE TABLE livros (titulo TEXT, paginas INTEGER)")
conexao.executemany(
    "INSERT INTO livros VALUES (?, ?)",
    [("O Pequeno Príncipe", 96), ("Duna", 412)],
)

for (titulo,) in conexao.execute("SELECT titulo FROM livros WHERE paginas > ?", (300,)):
    print(titulo)
```

Saída:

```text
Duna
```

</details>

#### Revisão 2: Uma rota que devolve sugestões (módulo 10)

Escreva uma rota Flask `GET /sugestoes` que devolve, em JSON, o resultado de `sugestoes_por_regras(plantas)` desta aula.

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/sugestoes")
def sugestoes():
    return jsonify(sugestoes_por_regras(plantas))
```

Com isso, a sua página web consegue mostrar as sugestões com `fetch("/sugestoes")`. Banco de dados, API e IA: esse é o formato completo do projeto final.

</details>

## Resumo

- Um bom prompt tem uma tarefa, um contexto, os dados, as restrições e um formato exato.
- Monte os prompts com funções a partir dos seus dados, e imprima para conferir antes de enviar.
- Quando um programa precisa da resposta, peça **só JSON** com um exemplo do formato, e leia com uma função que devolve `None` em vez de quebrar.
- Use regras para fatos e contas, e o modelo para tarefas criativas ou de linguagem. Combinar os dois costuma ser o melhor.
- Desenhe o programa para que ele continue funcionando quando a parte da IA falhar.

## Se você travar

- `JSONDecodeError`: o modelo colocou texto em volta do JSON. Imprima a resposta crua para ver, e leia com a `ler_resposta_json`.
- `KeyError` depois de ler: o JSON veio em outro formato. Confira o formato antes de usar, como a `jantares_validos` faz.
- A resposta ignora as suas instruções: imprima o prompt e leia como se você não soubesse nada do seu projeto. A tarefa está clara? O formato está mostrado com um exemplo?
- Ainda sem saída? Siga os passos de [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Você pode seguir em frente se consegue, sem olhar:

- [ ] Transformar "me ajuda com as minhas plantas" em um prompt com tarefa, contexto, dados, restrições e formato.
- [ ] Escrever uma função que monta um prompt a partir de uma lista de dicionários.
- [ ] Ler uma resposta do modelo que vem dentro de cercas de código sem o seu programa quebrar.

<!-- nav:start -->

---

[← Anterior: Chamando um LLM](02-chamando-um-llm.md) · [Índice](../README.md) · [Próxima: 12 · Projeto final: Atanor →](../12-projeto-final/README.md)

<!-- nav:end -->
