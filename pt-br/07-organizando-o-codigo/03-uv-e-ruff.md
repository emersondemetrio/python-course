# uv e ruff

> **Em uma frase:** o uv instala o Python, cria seu projeto e instala as bibliotecas de que ele precisa, e o ruff confere e arruma o seu código automaticamente.

**Tempo:** cerca de 60 minutos (a maior parte instalando e experimentando no terminal) · **Você precisa de:** [Exceções](02-excecoes.md) e [O terminal](../00-conheca-seu-computador/02-o-terminal.md) · **Ao final você vai saber:** instalar o uv, criar um projeto, adicionar bibliotecas, rodar código com `uv run`, e conferir e formatar seu código com o ruff

## Por que importa

Mais cedo ou mais tarde você vai querer usar código que outras pessoas escreveram: uma biblioteca para fazer um site, para conversar com um banco de dados, para testar seus programas. Você precisa de um jeito confiável de instalar essas bibliotecas, de manter as bibliotecas de cada projeto separadas, e de deixar outra pessoa recriar o seu projeto exatamente igual. O uv faz tudo isso com um punhado de comandos curtos. O ruff, por sua vez, mantém o seu código limpo e organizado, para você gastar atenção com o que o código faz, e não com espaços e vírgulas.

## Analogia

Pense em cada projeto como uma **oficina**. O uv é quem monta a oficina para você: traz o forno certo (a versão do Python), abastece a despensa com os materiais que o trabalho pede (as bibliotecas) e anota a lista de compras exata, com marcas e tamanhos, para qualquer pessoa montar uma oficina idêntica depois.

O ruff é o **corretor ortográfico e o recuo automático** do seu código. Um corretor ortográfico sublinha os erros enquanto você escreve (esse é o **linter** do ruff), e um botão de formatar deixa o texto arrumado e uniforme (esse é o **formatador** do ruff). Nenhum dos dois escreve a receita por você. Eles só garantem que ela está bem escrita.

## A ideia, passo a passo

### Bibliotecas e o PyPI

Uma **biblioteca** (também chamada de **pacote**) é um código que alguém escreveu e compartilhou para você usar. O Python já vem com muitas bibliotecas, como `random`, `json` e `datetime`. Essa coleção se chama **biblioteca padrão**, e você pode dar `import` nela na hora.

Milhares de outras bibliotecas moram no **PyPI** (sigla em inglês para Índice de Pacotes do Python, [pypi.org](https://pypi.org)), um catálogo público e gratuito. O `flask` (sites), o `requests` (conversar com outros sites) e o `pytest` (testes) moram lá. Para usar, você primeiro precisa baixar e instalar. Esse é o trabalho do uv.

### O que é o uv, e por que não o pip

O **uv** é uma ferramenta só que faz tudo em volta de um projeto Python:

- instala o próprio Python, na versão que você precisa;
- cria uma pasta de projeto com os arquivos certos;
- cria o **ambiente virtual** do projeto: uma pasta particular (`.venv`) onde moram as bibliotecas do projeto, para que dois projetos nunca briguem por versões diferentes da mesma biblioteca;
- instala e remove bibliotecas, e anota tudo numa lista;
- roda o seu código dentro desse ambiente.

Você vai ver muitos tutoriais na internet que usam o **pip**, o instalador mais antigo que vem com o Python. O pip só instala bibliotecas; para todo o resto você precisa de ferramentas e passos extras (criar e "ativar" o ambiente virtual na mão, manter uma lista atualizada você mesmo). O uv faz tudo isso, e é muito mais rápido. Por isso este curso usa o uv.

### Instalando o uv

Você instala o uv uma vez por computador. No **PowerShell do Windows**:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

No **macOS ou Linux**:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Feche o terminal e abra um novo. Depois confira se funcionou:

```console
PS C:\Users\voce> uv --version
uv 0.11.32
```

O seu número de versão provavelmente vai ser diferente. Tudo bem.

### Instalando o Python com o uv

Se você ainda não tem o Python, ou quer uma versão mais nova, o uv instala:

```powershell
uv python install
```

Você não precisa lembrar onde ele foi parar. O uv acha sozinho sempre que você roda um projeto.

### Criando um projeto: `uv init`

Vá até a sua pasta de projetos e crie um projeto novo:

```console
PS C:\Users\voce\Projetos> uv init loja
Initialized project `loja` at `C:\Users\voce\Projetos\loja`
PS C:\Users\voce\Projetos> cd loja
```

O uv cria uma pasta com estes arquivos:

<!-- no-verify -->
```text
loja/
├── .python-version   # qual versão do Python este projeto usa
├── README.md         # uma descrição do projeto, para pessoas
├── main.py           # um primeiro programa, pronto para rodar
└── pyproject.toml    # a "carteira de identidade" do projeto: nome, versão do Python, bibliotecas
```

Ele também inicia um repositório Git e um `.gitignore` para você, se a pasta ainda não estiver dentro de um.

O `pyproject.toml` é um arquivo de texto simples. Logo depois do `uv init`, ele fica assim:

```toml
[project]
name = "loja"
version = "0.1.0"
description = "Add your description here"
readme = "README.md"
requires-python = ">=3.12"
dependencies = []
```

`dependencies` (dependências) é a lista de bibliotecas de que o projeto precisa. Por enquanto, está vazia.

### Rodando código: `uv run`

No lugar de `python main.py`, agora você digita:

```console
PS C:\Users\voce\Projetos\loja> uv run main.py
Using CPython 3.12.8
Creating virtual environment at: .venv
Hello from loja!
```

Na primeira vez, o uv cria o ambiente virtual (`.venv`) sozinho. Você nunca precisa "ativar" nada: o `uv run` sempre usa o ambiente do projeto. Se você vir `(.venv)` e `activate` em tutoriais por aí, esse é o jeito manual do qual o uv livra você.

### Adicionando e removendo bibliotecas: `uv add` e `uv remove`

```console
PS C:\Users\voce\Projetos\loja> uv add requests
Resolved 6 packages in 412ms
Installed 5 packages in 38ms
 + requests==2.32.3
 ...
```

O uv baixa o `requests` (e as bibliotecas de que o próprio `requests` precisa), instala na `.venv` e anota no `pyproject.toml`:

```toml
dependencies = [
    "requests>=2.32.3",
]
```

Para remover uma biblioteca: `uv remove requests`.

Algumas bibliotecas são só para **você, quem desenvolve**, e não para o programa em si: ferramentas para testar ou conferir o código. Adicione essas com `--dev`:

```powershell
uv add --dev pytest
```

Elas vão para uma lista separada no `pyproject.toml`, chamada `dev`.

### `pyproject.toml` e `uv.lock`: os dois vão para o Git

Depois do `uv add`, aparece um arquivo novo: `uv.lock`.

- O `pyproject.toml` diz **do que** o projeto precisa, de forma geral: "requests, versão 2.32.3 ou mais nova". Esse você lê e edita.
- O `uv.lock` registra as versões **exatas** que foram instaladas, de cada biblioteca e das bibliotecas de que elas dependem. Quem escreve é o uv; você nunca edita na mão.

Os dois vão para o Git. Com eles, qualquer pessoa recebe exatamente as mesmas bibliotecas que você. Já a pasta `.venv` **não** vai para o Git: ela é grande, é diferente em cada computador e sempre pode ser recriada. O `uv init` já coloca ela no `.gitignore`:

```text
.venv/
```

### Clonando o projeto de alguém: `uv sync`

Quando você clona um projeto que usa uv, a `.venv` dele não vem junto (ela nunca foi para o Git). Um comando reconstrói ela a partir do `pyproject.toml` e do `uv.lock`:

```console
PS C:\Users\voce\Projetos> git clone https://github.com/alguem/loja
PS C:\Users\voce\Projetos> cd loja
PS C:\Users\voce\Projetos\loja> uv sync
```

Na verdade, o `uv run` também faz isso automaticamente quando falta alguma coisa. O `uv sync` é só o jeito explícito.

### Uso avulso: `uv run --with`

Às vezes você quer experimentar uma biblioteca num script só, sem adicionar em projeto nenhum:

```powershell
uv run --with requests testar_requests.py
```

O uv instala o `requests` num lugar temporário só para essa execução. Nada muda no `pyproject.toml`.

### Se você vir pip num tutorial

A maioria dos tutoriais da internet ainda usa o pip. Traduza assim:

| Você vê | Você digita |
|---|---|
| `pip install flask` | `uv add flask` |
| `pip install pytest` (uma ferramenta para você) | `uv add --dev pytest` |
| `python app.py` | `uv run app.py` |
| `pytest` | `uv run pytest` |
| `python -m venv .venv` e `activate` | nada: o uv faz por você |
| `pip install -r requirements.txt` | `uv sync` |
| `requirements.txt` | `pyproject.toml` + `uv.lock` |

### ruff: conferindo seu código

Um **linter** lê seu código sem rodar e aponta problemas: um import que você nunca usa, uma variável que não existe, uma comparação que provavelmente é um engano. O ruff é um linter (e formatador) muito rápido para Python. Adicione como ferramenta de desenvolvimento:

```powershell
uv add --dev ruff
```

Imagine este arquivo:

<!-- no-verify -->
```python
# precos.py
import random


def com_imposto(preco):
    total = preco * 1.10
    return round(preco * 1.10, 2)
```

Peça ao ruff para conferir:

```console
PS C:\Users\voce\Projetos\loja> uv run ruff check
precos.py:2:8: F401 [*] `random` imported but unused
precos.py:6:5: F841 Local variable `total` is assigned to but never used
Found 2 errors.
[*] 1 fixable with the `--fix` option.
```

Cada linha diz o arquivo, a linha e a coluna, um código (`F401`) e o que está errado. Aqui: "`random` importado mas não usado" e "a variável `total` recebe um valor mas nunca é usada". Nenhum dos dois quebra o programa, mas os dois são bagunça que confunde quem ler o código depois (inclusive você no futuro).

Os problemas marcados com `[*]` podem ser consertados automaticamente:

```powershell
uv run ruff check --fix
```

### ruff: formatando seu código

Um **formatador** reescreve a *arrumação* do seu código, nunca o que ele faz: espaços em volta do `=`, linhas em branco entre funções, aspas, linhas compridas. Antes:

<!-- no-verify -->
```python
def area(largura,altura):
    return largura*altura
itens=['xícara','prato']
```

Rode:

```powershell
uv run ruff format
```

Depois:

<!-- no-verify -->
```python
def area(largura, altura):
    return largura * altura


itens = ["xícara", "prato"]
```

O mesmo programa, mais fácil de ler. Como o código de todo mundo fica formatado do mesmo jeito, ninguém precisa discutir sobre estilo.

### Configurando o ruff no `pyproject.toml`

O ruff funciona sem configuração nenhuma. Se você quiser mudar alguma coisa, acrescente uma seção `[tool.ruff]` no `pyproject.toml`. Este próprio curso usa:

```toml
[tool.ruff]
line-length = 100

[tool.ruff.lint]
select = ["E", "F", "W", "B", "I", "UP"]
```

`line-length` é o tamanho máximo de uma linha. `select` escolhe famílias de regras: por exemplo, `F` acha enganos como imports não usados, e `I` mantém os imports em ordem. Você não precisa entender cada família agora; comece com estas e ajuste depois.

### O ruff no editor

Instale a extensão **Ruff** no Cursor ou no VS Code (painel de Extensões, procure "Ruff", a da Astral). Depois ligue o **Format On Save** (formatar ao salvar) nas configurações (procure "format on save"). A partir daí, os problemas aparecem sublinhados enquanto você digita, e cada `Ctrl+S` formata o arquivo.

### Convenção em vez de configuração, de novo

No módulo 00 você conheceu a ideia de **convenção em vez de configuração**: combinar um padrão (todos os projetos em `Projetos`, nada de espaços nos nomes) para parar de tomar as mesmas pequenas decisões o tempo todo. O uv e o ruff são a mesma ideia para o código. Todo projeto tem o mesmo formato (`pyproject.toml`, `uv.lock`, `.venv`), roda com o mesmo comando (`uv run`) e é formatado do mesmo jeito (`ruff format`). Abra qualquer projeto com uv e você já sabe onde está cada coisa.

## Erros comuns

### `uv` não é reconhecido

```console
PS C:\Users\voce> uv --version
uv : The term 'uv' is not recognized as the name of a cmdlet, function, script file, or operable program.
```

A mensagem diz "o termo 'uv' não é reconhecido". O terminal foi aberto **antes** de o uv ser instalado, então ele ainda não sabe que o uv existe. **Solução:** feche o terminal, abra um novo e tente de novo. Se ainda falhar, rode o instalador de novo e leia as últimas linhas: elas dizem qual pasta foi adicionada ao PATH.

### Rodar com `python` no lugar de `uv run`

```console
PS C:\Users\voce\Projetos\loja> python testar_requests.py
ModuleNotFoundError: No module named 'requests'
```

Você instalou o `requests` com `uv add`, então ele mora na `.venv` do projeto. O `python` puro usa o Python do seu computador, que não sabe nada da `.venv`. **Solução:** `uv run testar_requests.py`.

### Rodar comandos do uv na pasta errada

O `uv add` e o `uv run` procuram o `pyproject.toml` na pasta atual (e nas pastas acima dela). Se você está em `Projetos` no lugar de `Projetos\loja`, o uv diz que não existe projeto, ou altera o projeto errado. **Solução:** confira onde você está com `pwd` e entre na pasta do projeto com `cd` antes.

### Mandar a pasta `.venv` para o Git

Se o `git status` lista centenas de arquivos dentro da `.venv`, ela está faltando no `.gitignore`. **Solução:** acrescente a linha `.venv/` no `.gitignore` antes de fazer o commit. Faça commit do `pyproject.toml` e do `uv.lock`: eles bastam para reconstruir tudo.

### Editar o `uv.lock` na mão

Quem escreve o `uv.lock` é o uv. Se você editar, o próximo `uv sync` pode falhar ou desfazer sua mudança. **Solução:** mude bibliotecas só com `uv add` e `uv remove`.

## Exercícios

### Preveja a saída

#### Exercício 1: Quais arquivos vão para o Git?

Um projeto com uv contém: `main.py`, `pyproject.toml`, `uv.lock`, `.venv/`, `.python-version`, `README.md`, `__pycache__/`. Quais você manda para o Git?

<details>
<summary>Ver resposta</summary>

Mande `main.py`, `pyproject.toml`, `uv.lock`, `.python-version` e `README.md`.

Não mande a `.venv/` (grande, diferente em cada computador, reconstruída pelo `uv sync`) nem a `__pycache__/` (arquivos que o Python cria sozinho).

</details>

#### Exercício 2: O que muda no `pyproject.toml`?

Você roda estes comandos, nesta ordem, num projeto novo. O que a lista `dependencies` contém no final?

```powershell
uv add requests
uv add flask
uv add --dev ruff
uv remove requests
```

<details>
<summary>Ver resposta</summary>

Só o `flask`. O `requests` foi adicionado e depois removido, e o `ruff` foi para a lista separada `dev`, por causa do `--dev`.

</details>

#### Exercício 3: Leia o relatório do ruff

Do que o ruff está reclamando?

```text
relatorio.py:1:8: F401 [*] `json` imported but unused
relatorio.py:9:5: F841 Local variable `contagem` is assigned to but never used
```

<details>
<summary>Ver resposta</summary>

1. A linha 1 importa `json`, mas o arquivo nunca usa. O `uv run ruff check --fix` remove a linha.
2. A linha 9 cria uma variável `contagem` que nunca é lida depois. Ou a linha é inútil (apague), ou você esqueceu de usar `contagem` em algum lugar (um defeito de verdade). O ruff não tem como saber qual dos dois, então ele não conserta por você.

</details>

### Conserte o erro

#### Exercício 4: O tutorial da internet

Um tutorial diz:

```bash
python -m venv .venv
source .venv/bin/activate
pip install flask
python app.py
```

Reescreva do jeito do uv, começando um projeto novo chamado `site`.

<details>
<summary>Ver resposta</summary>

```powershell
uv init site
cd site
uv add flask
uv run app.py
```

Nada de comandos de ambiente virtual: o `uv add` e o `uv run` criam e usam a `.venv` automaticamente.

</details>

#### Exercício 5: No meu computador funcionava

Uma amiga clonou o seu projeto e digitou `python main.py`. Apareceu `ModuleNotFoundError: No module named 'requests'`. O que ela deveria digitar?

<details>
<summary>Ver resposta</summary>

```powershell
uv run main.py
```

O `uv run` percebe que a `.venv` está faltando, reconstrói ela a partir do `pyproject.toml` e do `uv.lock` (como o `uv sync`) e depois roda o programa dentro dela.

</details>

### Escreva você

#### Exercício 6: Um projeto do zero

Escreva os comandos para: criar um projeto `app-de-notas`, entrar nele, adicionar o `requests` como biblioteca e o `ruff` e o `pytest` como ferramentas de desenvolvimento, e depois conferir e formatar todo o código.

<details>
<summary>Ver resposta</summary>

```powershell
uv init app-de-notas
cd app-de-notas
uv add requests
uv add --dev ruff pytest
uv run ruff check
uv run ruff format
```

Você pode adicionar várias bibliotecas num `uv add` só.

</details>

#### Exercício 7: Formate na mão, depois confira

Formate este código como o `ruff format` faria, na mão. Depois rode o `ruff format` de verdade e compare.

<!-- no-verify -->
```python
def total(precos,imposto):
    return sum(precos)*(1+imposto)
cesta=[2.5,4.0,1.25]
print(total(cesta,0.1))
```

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
def total(precos, imposto):
    return sum(precos) * (1 + imposto)


cesta = [2.5, 4.0, 1.25]
print(total(cesta, 0.1))
```

Espaço depois das vírgulas e em volta das operações, e duas linhas em branco depois de uma função. O programa em si faz exatamente a mesma coisa.

</details>

## Revisão

#### Revisão 1: Exceções (lição anterior)

O que isto imprime?

```python
def ler_preco(texto):
    try:
        return float(texto)
    except ValueError:
        return None


print(ler_preco("4.50"))
print(ler_preco("grátis"))
```

<details>
<summary>Ver resposta</summary>

```text
4.5
None
```

`"grátis"` não vira um `float`, então o `float` lança `ValueError`, e o bloco `except` devolve `None`.

</details>

#### Revisão 2: Módulos (este módulo)

Um projeto tem um `precos.py` com uma função `com_imposto`. Escreva a linha, no `main.py`, que importa só essa função. Depois escreva o comando para rodar o `main.py` num projeto com uv.

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
from precos import com_imposto
```

```powershell
uv run main.py
```

</details>

## Resumo

- O **uv** instala o Python, cria o projeto (`uv init`), instala bibliotecas (`uv add`, `uv add --dev`) e roda o código (`uv run`). Não precisa ativar nada.
- O `pyproject.toml` lista do que o projeto precisa; o `uv.lock` registra as versões exatas. Os dois vão para o Git. A `.venv/` não vai.
- Depois de clonar um projeto, o `uv sync` (ou só o `uv run`) reconstrói a `.venv`.
- O **ruff** confere o código (`uv run ruff check`, `--fix`) e formata (`uv run ruff format`). Instale a extensão Ruff e ligue o formatar ao salvar.
- Tutoriais com pip se traduzem direto: `pip install x` vira `uv add x`, `python arquivo.py` vira `uv run arquivo.py`.

## Se você travar

- **`uv` não é reconhecido**: feche e abra o terminal de novo. Se continuar, rode o instalador outra vez e leia o final da mensagem dele.
- **`ModuleNotFoundError` de uma biblioteca que você instalou**: você rodou com `python` no lugar de `uv run`, ou está na pasta errada. Confira com `pwd`.
- **`No pyproject.toml found`** (nenhum `pyproject.toml` encontrado): você não está dentro da pasta do projeto. Use `cd` para entrar nela.
- A saída dos seus comandos não é igual à desta lição? Números de versão e tempos mudam de computador para computador. O que importa é não aparecer `error`.
- Ainda com dúvida? Veja [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Pode seguir para a próxima lição se você consegue, sem olhar:

- [ ] Criar um projeto com `uv init`, adicionar uma biblioteca com `uv add` e rodar um arquivo com `uv run`.
- [ ] Dizer quais arquivos vão para o Git num projeto com uv, e qual não vai.
- [ ] Rodar o `ruff check` e o `ruff format` e explicar a diferença entre os dois.

<!-- nav:start -->

---

[← Anterior: Exceções](02-excecoes.md) · [Índice](../README.md) · [Próxima: Testes →](04-testes.md)

<!-- nav:end -->
