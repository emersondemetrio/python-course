# Chamando um LLM

> **Em uma frase:** Para usar um LLM pelo Python, você instala a biblioteca do provedor, entrega a ela a sua chave de API secreta por meio de uma variável de ambiente, envia uma lista de mensagens e lê o texto que volta.

**Tempo:** cerca de 60 minutos · **Você precisa de:** [O que é um LLM](01-o-que-e-um-llm.md) · **Ao final você vai saber:** manter uma chave de API em segredo, chamar um modelo pelo Python, ler a resposta e o uso de tokens, e embrulhar a chamada em uma função segura.

## Por que importa

Os aplicativos de chat são ótimos para pessoas. Mas quando o seu **programa** precisa do modelo (para escrever uma sugestão, resumir uma anotação, transformar texto em dados), ele precisa chamar a API do modelo diretamente. Esta aula mostra como fazer isso, e como fazer com segurança, para que a sua chave secreta nunca vá parar no GitHub.

## Analogia

A chave de API é como o crachá de um prédio de escritórios que cobra por cada visita. Se você deixa o crachá em um banco de praça (ou em um repositório público), qualquer pessoa pode usar, e a conta chega para você. Então você guarda o crachá no bolso (uma variável de ambiente) e só mostra na portaria (a chamada à API).

A chamada em si é como mandar uma carta para uma escritora muito rápida: você diz quem ela deve ser ("você é uma assistente de culinária prestativa"), do que você precisa e qual o tamanho máximo da resposta. Alguns segundos depois, chega uma carta de volta.

## A ideia, passo a passo

### Conseguindo uma chave de API

Você precisa de uma conta em um provedor de IA. Neste curso usamos a **Anthropic** (a empresa que faz o Claude). Crie uma conta no Anthropic Console, coloque um pouco de crédito, defina um limite mensal de gastos e crie uma **chave de API**. Ela se parece com `sk-ant-...` seguido de uma sequência longa de caracteres.

Copie a chave uma vez e guarde em um lugar seguro, como um gerenciador de senhas. Trate a chave exatamente como uma senha.

### Nunca coloque a chave no seu código

Esta é a regra mais importante da aula:

<!-- no-verify -->
```python
# NUNCA faça isso
cliente = anthropic.Anthropic(api_key="sk-ant-abc123...")
```

Se esse arquivo for para o GitHub (e neste curso tudo vai para o GitHub), a sua chave fica pública. Existem robôs varrendo o GitHub atrás de chaves o dia inteiro. Em minutos, outra pessoa pode estar gastando o seu dinheiro.

### Variáveis de ambiente

Uma **variável de ambiente** é um valor com nome que vive na sessão do seu terminal, fora do seu código. O seu programa consegue ler esse valor, mas ele não fica salvo nos seus arquivos.

Crie uma no terminal:

```powershell
# Windows (PowerShell): só para esta janela do terminal
$env:ANTHROPIC_API_KEY = "sk-ant-sua-chave-aqui"

# Windows: permanente (abra um terminal NOVO depois de rodar)
setx ANTHROPIC_API_KEY "sk-ant-sua-chave-aqui"
```

```bash
# macOS / Linux: só para esta janela do terminal
export ANTHROPIC_API_KEY="sk-ant-sua-chave-aqui"
```

O nome `ANTHROPIC_API_KEY` precisa ser exatamente esse, em inglês: é o nome que a biblioteca da Anthropic procura.

Leia a variável no Python com o `os.environ`, que funciona como um dicionário:

```python
import os

os.environ["TAMANHO_CAFE"] = "grande"  # aqui criamos no código, só para demonstrar

print(os.environ.get("TAMANHO_CAFE"))
print(os.environ.get("TAMANHO_CHA"))
print(os.environ.get("TAMANHO_CHA", "médio"))
```

Saída:

```text
grande
None
médio
```

Assim como o `dict.get`, o `os.environ.get` devolve `None` (ou o seu valor padrão) quando a variável não existe.

Um bom hábito é conferir a chave no começo do programa e parar com uma mensagem clara se ela estiver faltando:

<!-- no-verify -->
```python
import os
import sys

if not os.environ.get("ANTHROPIC_API_KEY"):
    print("Falta a ANTHROPIC_API_KEY. Defina no terminal ou em um arquivo .env.")
    sys.exit(1)
```

### Um arquivo .env

Digitar a chave em todo terminal novo cansa. Uma solução comum é um arquivo chamado `.env` na pasta do seu projeto:

```text
ANTHROPIC_API_KEY=sk-ant-sua-chave-aqui
```

O pacote `python-dotenv` lê esse arquivo e coloca os valores dele no ambiente. Adicione o pacote ao seu projeto uv (módulo 7):

```powershell
uv add python-dotenv
```

<!-- no-verify -->
```python
from dotenv import load_dotenv

load_dotenv()  # lê o .env e cria as variáveis de ambiente
```

E agora a segunda regra mais importante: **adicione o `.env` ao seu `.gitignore`** (módulo 5) **antes** do seu próximo commit:

```text
.venv/
__pycache__/
.env
```

Confira com `git status`: o arquivo `.env` **não** pode aparecer na lista. Um extra legal: faça commit de um arquivo chamado `.env.example` com os nomes das variáveis, mas com valores falsos, para que outras pessoas saibam o que preencher:

```text
ANTHROPIC_API_KEY=coloque-sua-chave-aqui
```

### Instalando o SDK

Um **SDK** (Software Development Kit, "kit de desenvolvimento de software") é uma biblioteca feita pelo provedor para facilitar a chamada à API dele. Você poderia usar o `requests` (módulo 10), mas o SDK cuida dos detalhes para você.

```powershell
uv add anthropic
```

Rode cada exemplo desta aula com `uv run`, por exemplo `uv run primeira_chamada.py`.

### A sua primeira chamada

Crie o `primeira_chamada.py`:

<!-- no-verify -->
```python
import anthropic
from dotenv import load_dotenv

load_dotenv()
cliente = anthropic.Anthropic()  # lê a ANTHROPIC_API_KEY do ambiente

mensagem = cliente.messages.create(
    model="claude-haiku-5-5",
    max_tokens=500,
    messages=[
        {"role": "user", "content": "Sugira três jantares fáceis com arroz, ovos e espinafre. Uma linha cada."}
    ],
)

print(mensagem.content[0].text)
```

```console
PS C:\Users\voce\Projetos\ia> uv run primeira_chamada.py
1. Arroz frito com espinafre: refogue arroz cozido com espinafre, alho e ovos mexidos.
2. Ovos assados no arroz com espinafre: espalhe o arroz em um refratário, cubra com espinafre, quebre os ovos por cima e asse.
3. Tigela de arroz: arroz quentinho com espinafre refogado e um ovo cozido mole.
```

A sua resposta vai ser diferente: o modelo escreve um texto novo toda vez.

Pedaço por pedaço:

- `anthropic.Anthropic()` cria um **cliente**, o objeto que conversa com a API. Ele encontra a sua chave em `ANTHROPIC_API_KEY` sozinho.
- `model` escolhe qual modelo responde. Os modelos menores (como o Haiku) são mais rápidos e mais baratos; os maiores são melhores em tarefas difíceis. Confira a documentação do provedor para ver a lista atual de nomes de modelos.
- `max_tokens` é o tamanho máximo da **resposta**. Se o modelo chegar nesse limite, a resposta é cortada no meio. Ele também limita quanto uma chamada pode custar.
- `messages` é uma **lista de dicionários**. Cada um tem um `role` (o papel: `"user"` para você, `"assistant"` para o modelo) e um `content` (o texto). Esses nomes ficam em inglês porque são os que a API espera.
- A resposta volta como um objeto. O texto fica em `mensagem.content[0].text`. (`content` é uma lista porque as respostas podem ter várias partes; para um texto simples, há uma só.)

### O que voltou

A resposta tem mais do que o texto. Duas coisas úteis:

<!-- no-verify -->
```python
print(mensagem.stop_reason)          # "end_turn" se terminou, "max_tokens" se foi cortada
print(mensagem.usage.input_tokens)   # quantos tokens você enviou
print(mensagem.usage.output_tokens)  # quantos tokens ele escreveu
```

O `usage` diz exatamente pelo que você vai pagar. Imprimir isso enquanto aprende é um bom jeito de ganhar noção de custo.

### Um prompt de sistema

O parâmetro `system` define o papel e as regras do modelo para a conversa inteira. Pense nele como as instruções dadas à atendente antes de a cliente entrar:

<!-- no-verify -->
```python
mensagem = cliente.messages.create(
    model="claude-haiku-5-5",
    max_tokens=300,
    system="Você é uma assistente de culinária simpática. Responda em no máximo três frases curtas. Sugira só pratos vegetarianos.",
    messages=[{"role": "user", "content": "O que eu posso fazer com batatas?"}],
)
print(mensagem.content[0].text)
```

A mensagem do usuário muda a cada chamada; o prompt de sistema costuma ficar igual.

### Conversas: enviando o histórico

O modelo não se lembra das chamadas anteriores (veja a [aula anterior](01-o-que-e-um-llm.md)). Para ter uma conversa, você envia as mensagens anteriores de novo, alternando `user` e `assistant`:

<!-- no-verify -->
```python
historico = [
    {"role": "user", "content": "Sugira um nome para uma pequena cafeteria."},
    {"role": "assistant", "content": "Que tal 'Grão Diário'?"},
    {"role": "user", "content": "Gostei! Agora um slogan para ela."},
]

mensagem = cliente.messages.create(model="claude-haiku-5-5", max_tokens=200, messages=historico)
print(mensagem.content[0].text)
```

Quanto mais longo o histórico, mais tokens de entrada cada chamada custa.

### Embrulhando em uma função

Em um programa de verdade, você não quer detalhes da API espalhados por todo canto. Coloque a chamada em uma função só, com tratamento de erros (módulo 7) e um tempo limite (módulo 10):

<!-- no-verify -->
```python
import anthropic
from dotenv import load_dotenv

load_dotenv()
cliente = anthropic.Anthropic(timeout=30.0)


def perguntar(pergunta, sistema="Você é uma assistente prestativa. Seja breve."):
    try:
        mensagem = cliente.messages.create(
            model="claude-haiku-5-5",
            max_tokens=500,
            system=sistema,
            messages=[{"role": "user", "content": pergunta}],
        )
        return mensagem.content[0].text
    except anthropic.AuthenticationError:
        print("A sua chave de API está faltando ou está errada.")
    except anthropic.RateLimitError:
        print("Requisições demais. Espere um pouco e tente de novo.")
    except anthropic.APITimeoutError:
        print("O modelo demorou demais para responder.")
    except anthropic.APIConnectionError:
        print("Não foi possível falar com a API. Você está on-line?")
    except anthropic.APIStatusError as erro:
        print(f"A API devolveu um erro: {erro.status_code}")
    return None


resposta = perguntar("Me dê uma dica para manter as plantas de casa saudáveis.")
if resposta:
    print(resposta)
```

Agora o resto do seu programa só chama `perguntar(...)` e confere se recebeu `None`. Se um dia você trocar de provedor, só muda essa função.

### Outros provedores

A OpenAI, o Google e outros funcionam de um jeito muito parecido: instale o SDK deles, coloque a chave deles em uma variável de ambiente, envie uma lista de mensagens com papéis e leia o texto da resposta. Os nomes das funções e dos campos mudam um pouco, mas tudo o que você aprendeu aqui continua valendo.

## Erros comuns

### A chave foi parar no GitHub

Se você fizer commit de uma chave, nem que seja por um minuto, considere a chave roubada. Vá até o console do provedor, **apague essa chave** e crie uma nova. Apagar o arquivo do repositório não basta, porque ele continua no histórico do Git.

### AuthenticationError

```text
anthropic.AuthenticationError: Error code: 401 - {'type': 'error', 'error': {'type': 'authentication_error', 'message': 'invalid x-api-key'}}
```

A mensagem diz que a chave de API é inválida. A chave está faltando, tem um erro de digitação ou foi apagada. Confira o `os.environ.get("ANTHROPIC_API_KEY")`, confira se o `load_dotenv()` é chamado **antes** do `anthropic.Anthropic()` e confira se o terminal onde você definiu a variável é o mesmo onde você roda o programa.

### A resposta para no meio

Se o `mensagem.stop_reason` é `"max_tokens"`, a resposta bateu no seu limite. Aumente o `max_tokens` ou peça uma resposta mais curta no prompt.

### Chamar o modelo dentro de um laço enorme

<!-- no-verify -->
```python
for produto in todos_os_10000_produtos:
    perguntar(f"Escreva uma descrição para {produto}")
```

Isso são 10.000 chamadas pagas. Teste primeiro com 2 ou 3 itens, olhe o `usage`, multiplique e só então decida.

## Exercícios

### Preveja a saída

#### Exercício 1: Lendo o ambiente

O que este código imprime? (Suponha que a `CHAVE_API_PLANTAS` nunca foi definida.)

<!-- no-verify -->
```python
import os

os.environ["CIDADE"] = "Lisboa"
print(os.environ.get("CIDADE", "desconhecida"))
print(os.environ.get("CHAVE_API_PLANTAS", "faltando"))
```

<details>
<summary>Ver resposta</summary>

```python
import os

os.environ["CIDADE"] = "Lisboa"
print(os.environ.get("CIDADE", "desconhecida"))
print(os.environ.get("CHAVE_API_PLANTAS", "faltando"))
```

Saída:

```text
Lisboa
faltando
```

</details>

### Conserte o erro

#### Exercício 2: Três problemas

Este programa funciona no computador de quem escreveu, mas tem três problemas. Encontre os três.

<!-- no-verify -->
```python
import anthropic

cliente = anthropic.Anthropic(api_key="sk-ant-abc123segredo")

mensagem = cliente.messages.create(
    model="claude-haiku-5-5",
    messages=[{"role": "user", "content": "Escreva um haicai sobre a chuva."}],
)
print(mensagem.content)
```

<details>
<summary>Dica</summary>

Um é de segurança, um é um parâmetro obrigatório, e um é sobre o que é impresso.

</details>

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
import anthropic
from dotenv import load_dotenv

load_dotenv()
cliente = anthropic.Anthropic()

mensagem = cliente.messages.create(
    model="claude-haiku-5-5",
    max_tokens=200,
    messages=[{"role": "user", "content": "Escreva um haicai sobre a chuva."}],
)
print(mensagem.content[0].text)
```

1. A chave estava escrita no código. Agora ela vem do ambiente (e aquela chave antiga precisa ser apagada no console).
2. O `max_tokens` é obrigatório.
3. `mensagem.content` é uma lista de blocos; o texto fica em `mensagem.content[0].text`.

</details>

### Escreva você

#### Exercício 3: Montando a lista de mensagens

Sem chamar API nenhuma, escreva uma função `montar_mensagens(historico, nova_pergunta)` que recebe uma lista de tuplas `(pergunta, resposta)` e uma pergunta nova, e devolve a lista `messages` no formato que a API espera. Teste com uma troca anterior.

<details>
<summary>Ver resposta</summary>

```python
def montar_mensagens(historico, nova_pergunta):
    mensagens = []
    for pergunta, resposta in historico:
        mensagens.append({"role": "user", "content": pergunta})
        mensagens.append({"role": "assistant", "content": resposta})
    mensagens.append({"role": "user", "content": nova_pergunta})
    return mensagens

historico = [("Diga uma cor calma.", "Verde-sálvia.")]
for mensagem in montar_mensagens(historico, "E uma cor cheia de energia?"):
    print(mensagem)
```

Saída:

```text
{'role': 'user', 'content': 'Diga uma cor calma.'}
{'role': 'assistant', 'content': 'Verde-sálvia.'}
{'role': 'user', 'content': 'E uma cor cheia de energia?'}
```

Montar os dados com uma função que você consegue testar, e só depois enviar, é um hábito que economiza dinheiro e tempo.

</details>

#### Exercício 4: A sua própria assistente

Escreva um programinha `assistente.py` que:

1. Carrega a chave do `.env` e para com uma mensagem clara se ela estiver faltando.
2. Pede uma pergunta à pessoa com `input()`.
3. Chama o modelo com um prompt de sistema à sua escolha.
4. Imprime a resposta e quantos tokens foram usados.

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
import os
import sys

import anthropic
from dotenv import load_dotenv

load_dotenv()
if not os.environ.get("ANTHROPIC_API_KEY"):
    print("Falta a ANTHROPIC_API_KEY. Crie um arquivo .env com a sua chave.")
    sys.exit(1)

cliente = anthropic.Anthropic(timeout=30.0)

pergunta = input("Pergunte alguma coisa: ")
mensagem = cliente.messages.create(
    model="claude-haiku-5-5",
    max_tokens=400,
    system="Você é uma professora paciente. Explique as coisas de um jeito simples, em no máximo cinco frases.",
    messages=[{"role": "user", "content": pergunta}],
)

print()
print(mensagem.content[0].text)
print()
print(f"Tokens: {mensagem.usage.input_tokens} de entrada, {mensagem.usage.output_tokens} de saída")
```

```console
PS C:\Users\voce\Projetos\ia> uv run assistente.py
Pergunte alguma coisa: O que é uma variável em Python?

Uma variável é um nome que aponta para um valor, como uma etiqueta colada em uma caixa...

Tokens: 52 de entrada, 94 de saída
```

</details>

## Revisão

#### Revisão 1: Conferindo o .gitignore (módulo 5)

Quais destes arquivos devem estar no `.gitignore` de um projeto com IA, e por quê? `app.py`, `.env`, `.env.example`, `.venv/`, `pyproject.toml`, `uv.lock`, `__pycache__/`

<details>
<summary>Ver resposta</summary>

Ignore o `.env` (ele tem a sua chave secreta), o `.venv/` (é grande e qualquer pessoa consegue recriar com `uv sync`) e o `__pycache__/` (arquivos que o Python cria sozinho).

Faça commit do `app.py`, do `.env.example` (ele só tem valores falsos e mostra quais variáveis são necessárias), do `pyproject.toml` e do `uv.lock` (juntos, eles dizem exatamente de quais bibliotecas o projeto precisa).

</details>

#### Revisão 2: Uma função que devolve None quando falha (módulos 3 e 7)

Escreva `para_numero(texto)` que devolve o texto convertido em `float`, ou `None` se não der para converter.

<details>
<summary>Ver resposta</summary>

```python
def para_numero(texto):
    try:
        return float(texto)
    except ValueError:
        return None

print(para_numero("3.5"))
print(para_numero("três"))
```

Saída:

```text
3.5
None
```

É o mesmo padrão da função `perguntar()`: tente, pegue os erros que você espera e devolva `None` quando falhar.

</details>

## Resumo

- Guarde a sua chave de API em uma variável de ambiente ou em um arquivo `.env`, e coloque o `.env` no `.gitignore`. Nunca escreva a chave no seu código.
- `cliente = anthropic.Anthropic()` lê a chave da `ANTHROPIC_API_KEY`.
- `cliente.messages.create(model=..., max_tokens=..., messages=[...])` faz a chamada; o texto fica em `mensagem.content[0].text`.
- Use `system=` para o papel e as regras do modelo, e envie as mensagens anteriores se precisar de uma conversa.
- Embrulhe a chamada em uma função com `try`/`except` e um tempo limite; olhe o `mensagem.usage` para entender o custo.

## Se você travar

- `AuthenticationError` (401): a chave está faltando ou está errada. Confira se ela foi carregada com `print(os.environ.get("ANTHROPIC_API_KEY") is not None)`, que imprime `True` ou `False` sem mostrar a chave.
- `ModuleNotFoundError: No module named 'anthropic'` (ou `'dotenv'`): rode `uv add anthropic python-dotenv` na pasta do projeto e rode o seu arquivo com `uv run`.
- O `.env` aparece no `git status`: adicione o `.env` ao `.gitignore` antes do próximo commit. Se alguma chave já foi para um commit, apague essa chave no console do provedor e crie uma nova.
- A resposta para no meio: o `mensagem.stop_reason` é `"max_tokens"`. Aumente o `max_tokens`.
- Ainda sem saída? Siga os passos de [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Você pode seguir para a próxima aula se consegue, sem olhar:

- [ ] Carregar a sua chave de um arquivo `.env` que o Git ignora.
- [ ] Fazer uma chamada e imprimir o texto da resposta e o uso de tokens.
- [ ] Explicar por que o texto fica em `mensagem.content[0].text`, e não em `mensagem.content`.

<!-- nav:start -->

---

[← Anterior: O que é um LLM](01-o-que-e-um-llm.md) · [Índice](../README.md) · [Próxima: Prompts →](03-prompts.md)

<!-- nav:end -->
