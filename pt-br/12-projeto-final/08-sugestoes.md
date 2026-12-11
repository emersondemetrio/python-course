# Marco 8: Sugestões

> **Em uma frase:** o Atanor aprende a dizer o que fazer a seguir, primeiro com regras que você escreve e depois com um modelo de IA.

**Tempo:** cerca de 3 a 4 horas · **Você precisa de:** [Marco 7](07-api-web.md) e [11 · IA](../11-ia/README.md) · **Ao final você vai saber:** escrever e testar sugestões baseadas em regras, chamar um LLM com segurança usando uma chave secreta, lidar com as falhas dele e mostrar as duas coisas na página

## Objetivo

Fazer o Atanor dizer o que fazer a seguir. Primeiro com **regras** escritas por você, depois com um **modelo de IA** (um LLM) que lê o seu histórico e propõe ideias criativas.

## Pré-requisitos

Módulo 11: [o que é um LLM](../11-ia/01-o-que-e-um-llm.md), [chamando um LLM](../11-ia/02-chamando-um-llm.md) e guardando chaves de API com segurança, e [escrevendo prompts](../11-ia/03-prompts.md).

## O que você vai construir

- O `atanor/sugestoes.py`, com sugestões baseadas em regras e totalmente testadas.
- Uma sugestão de IA, que manda um resumo das suas peças para o Claude e devolve ideias.
- Uma rota `GET /sugestoes` e uma seção "O que eu faço agora?" na página.

Regras e IA fazem trabalhos diferentes:

| | Regras | IA |
|---|---|---|
| Exemplo | "Tigela azul está secando há 8 dias. Já pode ir para a queima de biscoito." | "Você só usou celadon em grés. Experimente na porcelana para um tom mais claro." |
| Sempre dá a mesma resposta | Sim | Não |
| Dá para testar com exatidão | Sim | Não |
| Custa dinheiro a cada uso | Não | Sim, um pouco |
| Pode errar | Só se a sua regra estiver errada | Sim, às vezes com toda a confiança |

Bons programas usam regras para o que precisa ser **confiável** e IA para o que ganha com **criatividade**.

## Passo a passo

### Passo 1: Os tempos de espera

Em `atanor/sugestoes.py`, crie um dicionário com quantos dias uma peça costuma ficar em cada etapa antes de seguir. Esses números são um ponto de partida. Mude para combinar com o seu ateliê.

```python
PRONTA_DEPOIS_DE_DIAS = {
    "modelada": 1,   # ponto de couro, pronta para o acabamento e para começar a secar
    "secando": 7,    # bem seca, pronta para a queima de biscoito
    "biscoito": 2,   # já esfriou, pronta para receber esmalte
    "esmaltada": 1,  # esmalte seco, pronta para a queima final
}
```

A `queima final` não está no dicionário: uma peça pronta não precisa de nada.

### Passo 2: Uma sugestão para uma peça

Escreva `sugerir(peca, hoje)`, que devolve uma frase se a peça já esperou o suficiente, ou `None` se ainda não. `peca` é um dicionário com `nome`, `etapa` e `historico`. `hoje` é uma data em texto.

<details>
<summary>Dica</summary>

A quantidade de dias na etapa atual é `(date.fromisoformat(hoje) - date.fromisoformat(peca["historico"][peca["etapa"]])).days`. Talvez você já tenha escrito isso no marco 5, como `dias_na_etapa`.

</details>

<details>
<summary>Ver resposta</summary>

```python
from datetime import date

PRONTA_DEPOIS_DE_DIAS = {"modelada": 1, "secando": 7, "biscoito": 2, "esmaltada": 1}

PROXIMA_ACAO = {
    "modelada": "o acabamento e a secagem",
    "secando": "a queima de biscoito",
    "biscoito": "o esmalte",
    "esmaltada": "a queima final",
}


def dias_na_etapa(peca, hoje):
    inicio = date.fromisoformat(peca["historico"][peca["etapa"]])
    return (date.fromisoformat(hoje) - inicio).days


def sugerir(peca, hoje):
    etapa = peca["etapa"]
    if etapa not in PRONTA_DEPOIS_DE_DIAS:
        return None
    dias = dias_na_etapa(peca, hoje)
    if dias < PRONTA_DEPOIS_DE_DIAS[etapa]:
        return None
    return f"{peca['nome']} está na etapa {etapa} há {dias} dias. Já pode ir para {PROXIMA_ACAO[etapa]}."


tigela = {"nome": "Tigela azul", "etapa": "secando", "historico": {"modelada": "2026-11-01", "secando": "2026-11-02"}}
print(sugerir(tigela, "2026-11-10"))
print(sugerir(tigela, "2026-11-05"))
```

Saída:

```text
Tigela azul está na etapa secando há 8 dias. Já pode ir para a queima de biscoito.
None
```

"está na etapa biscoito há 3 dias" soa meio robótico. O desafio extra 1 resolve isso com nomes mais amigáveis.

</details>

### Passo 3: Sugestões para todas as peças

Escreva `sugerir_todas(pecas, hoje)`, que devolve a lista de sugestões, começando pela peça que espera há mais tempo, e nada para as peças que ainda não estão prontas.

<details>
<summary>Ver resposta</summary>

```python
from datetime import date

PRONTA_DEPOIS_DE_DIAS = {"modelada": 1, "secando": 7, "biscoito": 2, "esmaltada": 1}
PROXIMA_ACAO = {"modelada": "o acabamento e a secagem", "secando": "a queima de biscoito",
                "biscoito": "o esmalte", "esmaltada": "a queima final"}


def dias_na_etapa(peca, hoje):
    return (date.fromisoformat(hoje) - date.fromisoformat(peca["historico"][peca["etapa"]])).days


def sugerir(peca, hoje):
    etapa = peca["etapa"]
    if etapa not in PRONTA_DEPOIS_DE_DIAS:
        return None
    dias = dias_na_etapa(peca, hoje)
    if dias < PRONTA_DEPOIS_DE_DIAS[etapa]:
        return None
    return f"{peca['nome']} está na etapa {etapa} há {dias} dias. Já pode ir para {PROXIMA_ACAO[etapa]}."


def sugerir_todas(pecas, hoje):
    esperando = sorted(pecas, key=lambda peca: dias_na_etapa(peca, hoje), reverse=True)
    sugestoes = [sugerir(peca, hoje) for peca in esperando]
    return [texto for texto in sugestoes if texto is not None]


pecas = [
    {"nome": "Tigela azul", "etapa": "secando", "historico": {"secando": "2026-11-02"}},
    {"nome": "Caneca", "etapa": "esmaltada", "historico": {"esmaltada": "2026-10-30"}},
    {"nome": "Vaso", "etapa": "secando", "historico": {"secando": "2026-11-08"}},
    {"nome": "Prato", "etapa": "queima final", "historico": {"queima final": "2026-10-01"}},
]
for texto in sugerir_todas(pecas, "2026-11-10"):
    print("-", texto)
```

Saída:

```text
- Caneca está na etapa esmaltada há 11 dias. Já pode ir para a queima final.
- Tigela azul está na etapa secando há 8 dias. Já pode ir para a queima de biscoito.
```

O Vaso está secando há só 2 dias, e o Prato está pronto, então nenhum dos dois aparece.

`sorted(..., key=..., reverse=True)` ordena pelo número que a função `key` devolve, do maior para o menor. O `lambda` é uma função minúscula escrita numa linha só.

</details>

### Passo 4: Teste as regras

Escreva o `tests/test_sugestoes.py`. Como `hoje` é um parâmetro, todo teste usa uma data fixa e sempre recebe o mesmo resultado.

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
# tests/test_sugestoes.py
from atanor.sugestoes import sugerir, sugerir_todas


def peca(etapa, desde):
    return {"nome": "Tigela", "etapa": etapa, "historico": {etapa: desde}}


def test_secando_ha_tempo_suficiente():
    assert "queima de biscoito" in sugerir(peca("secando", "2026-11-01"), "2026-11-08")


def test_secando_ha_pouco_tempo():
    assert sugerir(peca("secando", "2026-11-05"), "2026-11-08") is None


def test_peca_pronta_nao_tem_sugestao():
    assert sugerir(peca("queima final", "2026-01-01"), "2026-11-08") is None


def test_sugerir_todas_pula_pecas_que_nao_estao_prontas():
    pecas = [peca("secando", "2026-11-07"), peca("esmaltada", "2026-11-01")]
    assert len(sugerir_todas(pecas, "2026-11-08")) == 1
```

No programa, chame essas funções com os seus objetos `Peca` convertidos com `peca.para_dict()`, e com `date.today().isoformat()` como `hoje`.

</details>

### Passo 5: Pegue uma chave de API e guarde em segredo

1. Crie uma conta em **console.anthropic.com**, coloque um pouco de crédito e crie uma chave de API.
2. **Nunca** escreva a chave no seu código. O seu repositório é público: qualquer pessoa poderia copiar a chave e gastar o seu crédito.
3. Guarde a chave numa variável de ambiente chamada `ANTHROPIC_API_KEY`.
4. Instale o SDK (a biblioteca oficial em Python para conversar com a API).

<details>
<summary>Ver resposta</summary>

```powershell
uv add anthropic
$env:ANTHROPIC_API_KEY = "sk-ant-..."
```

No macOS ou no Linux: `export ANTHROPIC_API_KEY="sk-ant-..."`.

Essa variável só dura enquanto esse terminal estiver aberto. Para guardar de vez, crie um arquivo `.env` com `ANTHROPIC_API_KEY=sk-ant-...`, coloque o `.env` no seu `.gitignore` **antes** de qualquer outra coisa e carregue o arquivo com a biblioteca `python-dotenv` (`uv add python-dotenv`).

O `uv add` já anotou o `anthropic` no `pyproject.toml` e no `uv.lock`.

</details>

### Passo 6: Resuma o seu ateliê para a IA

O modelo não sabe nada sobre as suas peças. Você tem que contar, em texto. Escreva `resumo_do_atelie(pecas)`, que transforma a lista numa descrição curta e clara. Seja breve: você paga pela quantidade de texto enviada.

<details>
<summary>Ver resposta</summary>

```python
def resumo_do_atelie(pecas):
    linhas = []
    for peca in pecas:
        esmalte = peca["esmalte"] or "ainda sem esmalte"
        linhas.append(f"- {peca['nome']}: {peca['argila']}, {peca['tecnica']}, {esmalte}, etapa {peca['etapa']}")
    return "\n".join(linhas)


pecas = [
    {"nome": "Tigela azul", "argila": "grés", "tecnica": "torno", "esmalte": "celadon", "etapa": "queima final"},
    {"nome": "Vaso pequeno", "argila": "porcelana", "tecnica": "modelagem manual", "esmalte": "", "etapa": "secando"},
]
print(resumo_do_atelie(pecas))
```

Saída:

```text
- Tigela azul: grés, torno, celadon, etapa queima final
- Vaso pequeno: porcelana, modelagem manual, ainda sem esmalte, etapa secando
```

Essa função é Python puro, então dá para testar como qualquer outra. O que não dá para testar com exatidão é o que o modelo vai responder.

</details>

### Passo 7: Pergunte ao modelo

Escreva `sugestoes_da_ia(pecas)`, que manda o resumo para o Claude com uma instrução clara e devolve o texto da resposta.

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
# atanor/sugestoes.py (continuação)
import anthropic

PROMPT_DE_SISTEMA = (
    "Você é uma professora de cerâmica experiente ajudando alguém que faz cerâmica por hobby. "
    "Com base nas peças da pessoa, sugira 3 ideias curtas e concretas do que experimentar a seguir: "
    "novas combinações de esmalte e argila, técnicas que ela ainda não usou ou melhorias. "
    "Cada ideia numa frase só, em português. Não repita o que a pessoa já sabe."
)


def sugestoes_da_ia(pecas):
    cliente = anthropic.Anthropic()  # lê a ANTHROPIC_API_KEY do ambiente
    mensagem = cliente.messages.create(
        model="claude-haiku-5-5",
        max_tokens=400,
        system=PROMPT_DE_SISTEMA,
        messages=[{"role": "user", "content": f"Minhas peças:\n{resumo_do_atelie(pecas)}"}],
    )
    return mensagem.content[0].text
```

- `system` define o papel e as regras do modelo. `messages` é a conversa, aqui com uma mensagem só, sua.
- `max_tokens` limita o tamanho da resposta e, portanto, o custo. Um token é um pedaço de palavra, mais ou menos 3 ou 4 letras.
- Usamos o Haiku, o modelo menor e mais barato, porque a tarefa é simples. Algumas dezenas de chamadas custam menos que um café.

Experimente no terminal:

```console
PS C:\Users\voce\Projetos\atanor> uv run python -c "from atanor.armazenamento import conectar, todas_as_pecas; from atanor.sugestoes import sugestoes_da_ia; print(sugestoes_da_ia([p.para_dict() for p in todas_as_pecas(conectar())]))"
1. Experimente o celadon no seu vaso de porcelana: sobre uma massa branca, ele fica num verde mais claro e limpo.
2. Você só usou o torno com o grés; uma peça de grés feita à mão mostraria como a argila se comporta sem o torno.
3. ...
```

A sua resposta vai ser diferente, e diferente a cada vez. Isso é normal num LLM.

</details>

### Passo 8: Lide com as falhas

A API pode falhar: sem internet, chave errada, sem crédito, pedidos demais. O programa tem que continuar funcionando, mostrando só as sugestões das regras. Embrulhe a chamada para que ela nunca derrube o programa.

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
def sugestoes_da_ia_com_seguranca(pecas):
    if not pecas:
        return "Cadastre algumas peças primeiro, depois eu sugiro ideias."
    try:
        return sugestoes_da_ia(pecas)
    except anthropic.APIError as erro:
        return f"As sugestões da IA estão indisponíveis agora ({erro.__class__.__name__})."
```

`anthropic.APIError` é o "pai" de todos os erros que o SDK levanta quando a API tem problema, então um `except` só cobre todos. A falta da chave dá erro na hora de criar o cliente, antes de qualquer pedido, então confira também se a `ANTHROPIC_API_KEY` existe quando o servidor começa, e imprima um aviso claro se não existir.

</details>

### Passo 9: A rota e a página

Acrescente `GET /sugestoes` ao `app.py`, devolvendo `{"regras": [...], "ia": "..."}`. As sugestões da IA são lentas e custam dinheiro, então só peça quando a pessoa clicar num botão: use `GET /sugestoes?ia=1`.

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
# app.py (rota nova)
from atanor.sugestoes import sugerir_todas, sugestoes_da_ia_com_seguranca


@app.get("/sugestoes")
def sugestoes():
    pecas = [peca.para_dict() for peca in todas_as_pecas(conectar())]
    resultado = {"regras": sugerir_todas(pecas, date.today().isoformat())}
    if request.args.get("ia") == "1":
        resultado["ia"] = sugestoes_da_ia_com_seguranca(pecas)
    return jsonify(resultado)
```

No `index.html`, acrescente:

```html
<section>
  <h2>O que eu faço agora?</h2>
  <ul id="regras"></ul>
  <button id="perguntar-ia">Pedir ideias criativas</button>
  <p id="ia"></p>
</section>
```

No `app.js`:

```javascript
async function carregarSugestoes(comIa = false) {
  const resposta = await fetch(comIa ? "/sugestoes?ia=1" : "/sugestoes");
  const dados = await resposta.json();
  const regras = document.querySelector("#regras");
  regras.innerHTML = "";
  for (const texto of dados.regras) {
    const item = document.createElement("li");
    item.textContent = texto;
    regras.appendChild(item);
  }
  if (dados.regras.length === 0) {
    regras.innerHTML = "<li>Nada para fazer agora.</li>";
  }
  if (comIa) {
    document.querySelector("#ia").textContent = dados.ia;
  }
}

document.querySelector("#perguntar-ia").addEventListener("click", async (evento) => {
  evento.target.disabled = true;
  document.querySelector("#ia").textContent = "Pensando...";
  await carregarSugestoes(true);
  evento.target.disabled = false;
});

carregarSugestoes();
```

Chame também `carregarSugestoes()` no fim do `avancar()` e depois de adicionar uma peça, para a lista ficar sempre atualizada.

</details>

## Confira se funciona

1. `uv run pytest` passa, incluindo os testes das sugestões.
2. Abra a página: a seção "O que eu faço agora?" lista as peças que estão prontas, de acordo com as datas.
3. Clique em "Pedir ideias criativas": depois de alguns segundos, aparecem três ideias.
4. Feche o terminal, abra outro **sem** definir a chave, ligue o servidor e clique no botão de novo: a página mostra a mensagem de "indisponível" e todo o resto continua funcionando.

## Commit

```powershell
git status
git add .
git commit -m "Sugere os próximos passos com regras e com o Claude"
git push
```

Antes do push, leia o `git status` com atenção: o `.env` **não** pode estar na lista. Se um dia você fizer commit de uma chave sem querer, apague essa chave no console.anthropic.com na mesma hora e crie outra. Tirar do código não basta, porque ela continua no histórico do Git.

Parabéns. Atualize o seu README: o Atanor está pronto. 🎉

## Desafios extras

#### Extra 1: Nomes amigáveis para as etapas

Nas sugestões, troque "está na etapa biscoito" por algo como "saiu da queima de biscoito", e assim por diante.

<details>
<summary>Ver resposta</summary>

```python
AMIGAVEL = {
    "modelada": "foi modelada",
    "secando": "começou a secar",
    "biscoito": "saiu da queima de biscoito",
    "esmaltada": "foi esmaltada",
}

print(f"Vaso pequeno {AMIGAVEL['biscoito']} há 3 dias.")
```

Saída:

```text
Vaso pequeno saiu da queima de biscoito há 3 dias.
```

Dentro de `sugerir`, troque `está na etapa {etapa}` por `{AMIGAVEL[etapa]}`.

</details>

#### Extra 2: Conte as regras para a IA

Mande também as sugestões das regras para o modelo, e peça para ele não repetir essas. Por que isso deixa a resposta melhor?

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
conteudo = (
    f"Minhas peças:\n{resumo_do_atelie(pecas)}\n\n"
    f"Já está planejado:\n" + "\n".join(f"- {texto}" for texto in sugerir_todas(pecas, hoje)) +
    "\n\nSugira ideias além do que já está planejado."
)
```

O modelo só sabe o que você manda para ele. Se ele não souber que a tigela já vai para o forno, pode gastar uma das três ideias dizendo isso. Mais contexto relevante dá respostas mais úteis: esse é o coração de escrever bons prompts.

</details>

#### Extra 3: Uma janela de desktop

O Atanor roda no navegador, mas você pode colocar o programa numa janela própria, de desktop, com o **pywebview**, sem mudar nada do HTML, do CSS ou do JavaScript.

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
# desktop.py
import threading

import webview

from app import app


def rodar_servidor():
    app.run(port=5000)


threading.Thread(target=rodar_servidor, daemon=True).start()
webview.create_window("Atanor", "http://127.0.0.1:5000", width=900, height=700)
webview.start()
```

```powershell
uv add pywebview
uv run desktop.py
```

O servidor Flask roda em segundo plano (numa **thread**), e o pywebview abre uma janela de verdade apontando para ele. `daemon=True` faz o servidor parar quando você fecha a janela. Para virar um `.exe` de verdade, que abre com dois cliques, pesquise sobre o **PyInstaller**.

</details>

## Se você travar

- `anthropic.AuthenticationError` ou uma mensagem sobre chave de API faltando: a variável de ambiente não está definida **neste** terminal. Defina a `ANTHROPIC_API_KEY` de novo (ela some quando você fecha o terminal), ou use o arquivo `.env` do passo 5.
- `ModuleNotFoundError: No module named 'anthropic'`: rode `uv add anthropic` na pasta do projeto e ligue com `uv run`.
- `KeyError: 'secando'` dentro de `dias_na_etapa`: essa peça não tem data para a etapa atual no `historico` (dados antigos, de antes do marco 5). Avance a peça uma vez, ou preencha a data que falta à mão.
- A resposta da IA veio no formato errado ou comprida demais: deixe a instrução do `PROMPT_DE_SISTEMA` mais específica. Releia [Prompts](../11-ia/03-prompts.md).
- Continua sem saída? Siga os passos de [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Você terminou o Atanor se consegue:

- [ ] Explicar quais sugestões devem vir de regras e quais da IA, e por quê.
- [ ] Explicar por que a chave da API nunca vai para o código nem para o Git.
- [ ] Desligar a internet (ou tirar a chave), usar o programa e ver que ele continua funcionando só com as sugestões das regras.

Você construiu um programa completo: terminal, arquivos, Git, estruturas de dados, testes, objetos, banco de dados, uma API web, uma página e IA. Daqui para a frente, o melhor próximo passo é um projeto seu. Escolha um problema pequeno da sua vida e resolva com o que aprendeu.

<!-- nav:start -->

---

[← Anterior: Marco 7: Uma API web](07-api-web.md) · [Índice](../README.md)

<!-- nav:end -->
