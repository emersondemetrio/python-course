# Git básico

> **Em uma frase:** o Git é um programa que guarda fotografias do seu projeto ao longo do tempo, para você ver o que mudou, quando e por quê, e poder voltar a qualquer versão anterior.

**Tempo:** cerca de 60 minutos · **Você precisa de:** [O terminal](../00-conheca-seu-computador/02-o-terminal.md) e o projeto `notas` do [Projeto: Notas Rápidas](../04-arquivos/02-projeto-caderno.md) · **Ao final você vai saber:** guardar o histórico de um projeto com commits

## Por que importa

Sem o Git, as pessoas acabam com pastas cheias de `notas.py`, `notas_v2.py`, `notas_final.py`, `notas_final_AGORA_VAI.py`. Ninguém lembra qual delas funciona ou o que mudou de uma para outra. Com o Git, existe um `notas.py` só, e por trás dele um histórico organizado de todas as versões. Quase toda empresa de software do mundo usa Git, e o GitHub (a próxima aula) é construído em cima dele.

## Analogia

Pense nos **pontos de salvamento de um videogame**. Você joga, chega num lugar seguro e salva. Se as coisas derem errado depois, você carrega o jogo salvo e tenta de novo. Cada salvamento tem um nome e uma data.

Um **commit** do Git é um ponto de salvamento do seu projeto. Você decide quando fazer um, e escreve uma mensagem curta descrevendo o que mudou, como "Adiciona um menu ao programa de notas". Depois você pode listar todos os seus pontos de salvamento, comparar dois deles ou voltar para um.

Tem uma ideia a mais: antes de salvar, você escolhe **quais mudanças** entram no ponto de salvamento. Imagine que você está montando uma caixa para mandar pelo correio. Você coloca os itens na caixa (isso é o `git add`), confere o que tem dentro, e só então fecha e etiqueta a caixa (isso é o `git commit`).

## A ideia, passo a passo

### Instalando e conferindo o Git

No **Windows**, baixe o Git em [git-scm.com](https://git-scm.com) e instale com as opções padrão (é só ir clicando em "Next"). No **macOS**, rode `git --version` no terminal; se o Git não estiver instalado, o sistema oferece para instalar. No **Linux**, use o gerenciador de pacotes (por exemplo, `sudo apt install git`).

Confira se funciona:

```powershell
git --version
```

```text
git version 2.43.0
```

O seu número de versão pode ser diferente. Tudo bem.

Uma observação: o Git mostra as mensagens dele em inglês. Ao longo desta aula, cada mensagem importante vem acompanhada da tradução.

### Dizendo ao Git quem é você (uma vez por computador)

Todo commit registra quem fez. Configure o seu nome e o seu e-mail uma vez:

```powershell
git config --global user.name "Ana Souza"
git config --global user.email "ana@exemplo.com"
git config --global init.defaultBranch main
```

- `--global` quer dizer "para todos os projetos deste computador".
- Use o **mesmo e-mail** da sua conta do GitHub, para o GitHub conseguir ligar os seus commits a você.
- A última linha faz os projetos novos usarem o nome `main` para a linha principal do histórico. É o padrão moderno, e o GitHub também usa.

### Os três lugares onde seus arquivos podem estar

O Git enxerga o seu projeto em três áreas. Esta é a ideia mais importante desta aula:

| Área | Na analogia da caixa | O que é |
|---|---|---|
| **Pasta de trabalho** | Itens espalhados na mesa | Os seus arquivos do jeito que estão agora, enquanto você edita. |
| **Área de preparação** (staging) | Itens colocados na caixa aberta | As mudanças que você escolheu para o próximo commit, com `git add`. |
| **Repositório** (histórico) | Caixas fechadas e etiquetadas na prateleira | Todos os commits salvos até agora, com `git commit`. |

O ciclo do dia a dia é: **editar** os arquivos, **adicionar** as mudanças que você quer, **fazer o commit** com uma mensagem. E repetir.

### `git init`: começar a acompanhar uma pasta

Entre na pasta do seu projeto e transforme a pasta num repositório Git:

```powershell
cd ~\Projetos\notas
git init
```

```text
Initialized empty Git repository in C:/Users/voce/Projetos/notas/.git/
```

A mensagem diz: "repositório Git vazio criado em ...". O Git cria uma pasta escondida chamada `.git`. É lá que mora todo o histórico. Nunca edite nem apague essa pasta na mão: apagar a `.git` apaga o histórico.

Rode o `git init` **uma vez por projeto**, nunca dentro de uma pasta que já é um repositório.

### `git status`: o que está acontecendo?

O `git status` é o comando que você mais vai usar. Ele nunca muda nada, só conta a situação. Na dúvida, rode `git status`.

Num repositório novinho com um arquivo, o `notas.py`:

```powershell
git status
```

```text
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	notas.py

nothing added to commit but untracked files present (use "git add" to track)
```

Traduzindo: "no ramo main; nenhum commit ainda; arquivos não acompanhados: notas.py". **Untracked** (não acompanhado) quer dizer que o Git vê o arquivo, mas ainda não está de olho nele. Repare que o Git até diz o que fazer a seguir: `git add`.

### `git add`: colocar as mudanças na caixa

```powershell
git add notas.py
git status
```

```text
On branch main

No commits yet

Changes to be committed:
  (use "git rm --cached <file>..." to unstage)
	new file:   notas.py
```

Agora o `notas.py` está na área de preparação: "Changes to be committed" (mudanças que vão entrar no commit), como "new file" (arquivo novo). Para adicionar **todos** os arquivos alterados de uma vez, use um ponto, que quer dizer "esta pasta":

```powershell
git add .
```

### `git commit`: fechar a caixa com uma etiqueta

```powershell
git commit -m "Adiciona o programa de notas"
```

```text
[main (root-commit) 7780a4a] Adiciona o programa de notas
 1 file changed, 1 insertion(+)
 create mode 100644 notas.py
```

`-m` quer dizer "message" (mensagem). A mensagem vai entre aspas. `7780a4a` é o identificador do commit, um código curto que o Git cria sozinho. O seu vai ser diferente.

### Escrevendo boas mensagens de commit

A mensagem é para você do futuro. Daqui a três meses, "coisas" ou "mudanças" não vão dizer nada. Boas mensagens descrevem **o que** o commit faz, em poucas palavras, começando com um verbo:

| Ruim | Boa |
|---|---|
| `atualiza` | `Adiciona um menu ao programa de notas` |
| `conserta` | `Impede que as notas sejam apagadas a cada execução` |
| `asdf` | `Mostra a quantidade de notas depois da lista` |
| `mudanças de hoje` | `Ignora notas vazias` |

Uma boa regra: a mensagem deve completar a frase "Este commit...". "Este commit **adiciona um menu ao programa de notas**."

Faça também commits **pequenos**: uma ideia por commit. É muito mais fácil entender (e desfazer) "Ignora notas vazias" do que um commit gigante que muda dez coisas.

### `git log`: ver o histórico

```powershell
git log
```

```text
commit 7780a4abc46d05932f6e2b22ccc7ee4c362bbe92
Author: Ana Souza <ana@exemplo.com>
Date:   Sun Nov 8 15:24:33 2026 -0300

    Adiciona o programa de notas
```

Os commits mais novos aparecem primeiro. Para uma versão resumida, uma linha por commit:

```powershell
git log --oneline
```

```text
7780a4a Adiciona o programa de notas
```

Se o histórico for comprido, o Git mostra uma página de cada vez. Aperte **Espaço** para descer e **q** para sair.

### `git diff`: o que exatamente mudou?

Edite o `notas.py` de novo, acrescentando uma linha. Agora o `git status` diz:

```text
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   notas.py

no changes added to commit (use "git add" and/or "git commit -a")
```

**Modified** (modificado) quer dizer: o Git conhece este arquivo, e ele está diferente do último commit. "Changes not staged for commit" quer dizer que essas mudanças ainda não foram colocadas na caixa. Para ver a diferença linha por linha:

```powershell
git diff
```

```text
diff --git a/notas.py b/notas.py
index b80e322..e42aa4a 100644
--- a/notas.py
+++ b/notas.py
@@ -1 +1,2 @@
 print("oi")
+print("tchau")
```

Linhas que começam com `+` foram acrescentadas. Linhas que começam com `-` foram removidas. Linhas sem sinal não mudaram, estão ali só de contexto. Ler o diff antes do commit é um ótimo hábito: você confere que está salvando só o que queria.

### `.gitignore`: arquivos que o Git não deve acompanhar

Alguns arquivos nunca devem entrar no histórico: arquivos de dados que mudam o tempo todo, senhas, ou arquivos que o Python cria sozinho. Crie um arquivo de texto chamado exatamente `.gitignore` (começando com ponto, sem extensão) na pasta do projeto, com um nome ou padrão por linha:

```text
notas.txt
__pycache__/
.venv/
*.log
```

- `notas.txt`: as suas notas pessoais são dados, não código.
- `__pycache__/`: uma pasta que o Python cria sozinho para rodar mais rápido.
- `.venv/`: uma pasta que você vai conhecer no módulo 07.
- `*.log`: o `*` quer dizer "qualquer coisa", então todo arquivo terminado em `.log`.

Depois faça o commit do próprio `.gitignore`, para a regra ficar guardada no projeto:

```powershell
git add .gitignore
git commit -m "Ignora o arquivo de dados das notas"
```

### O ciclo do dia a dia, tudo junto

```powershell
git status
git add .
git status
git commit -m "Descreve o que mudou"
git log --oneline
```

Status, add, status, commit. Conferir o `status` antes e depois do `add` ajuda a pegar surpresas.

## Erros comuns

### Rodar o Git fora da pasta do projeto

```text
fatal: not a git repository (or any of the parent directories): .git
```

Em português: "isto não é um repositório Git (nem nenhuma das pastas acima)". Você está numa pasta que não é um repositório. Rode `pwd` para ver onde está, depois `cd` para a pasta do projeto. Se o projeto realmente ainda não tem repositório, rode `git init` lá.

### Fazer o commit sem adicionar

```powershell
git commit -m "Adiciona menu"
```

```text
no changes added to commit (use "git add" and/or "git commit -a")
```

"Nenhuma mudança adicionada ao commit." Você editou arquivos, mas não colocou nada na caixa. **Correção:** `git add .` primeiro, depois o commit.

### Esquecer o `-m`

Se você rodar `git commit` sem `-m`, o Git abre um editor de texto dentro do terminal e fica esperando uma mensagem. Parece que o terminal travou. Se for o editor **Vim** (a tela fica cheia de sinais `~`): aperte `Esc`, digite `:q!` e aperte Enter para sair sem fazer o commit. Depois faça o commit de novo com `-m "mensagem"`.

### Rodar o `git init` no lugar errado

Se você rodar `git init` na sua pasta pessoal ou na `Projetos`, o Git começa a acompanhar **tudo** o que tem dentro dela. O `git status` passa a listar centenas de arquivos. **Correção:** apague a pasta `.git` que foi criada no lugar errado (só ela), e rode `git init` dentro da pasta do projeto de verdade.

### Fazer commit de um arquivo que você queria ignorar

Colocar um nome no `.gitignore` não remove um arquivo que **já entrou** num commit. **Correção:** diga ao Git para parar de acompanhar o arquivo (ele continua no seu computador):

```powershell
git rm --cached notas.txt
git commit -m "Para de acompanhar o arquivo de dados das notas"
```

## Exercícios

Estes exercícios são sobre comandos do Git e as mensagens deles. Responda por escrito, depois teste numa pasta de treino (por exemplo `Projetos\treino-git`) para confirmar.

### Preveja a saída

#### Exercício 1: Em que área?

Você criou um arquivo novo, `receitas.py`, e não fez mais nada. Qual palavra o `git status` vai usar para descrever esse arquivo: **untracked**, **modified** ou **new file**?

<details>
<summary>Ver resposta</summary>

**Untracked** (não acompanhado). O Git nunca viu este arquivo num commit, e você não o adicionou. Depois de `git add receitas.py`, ele vira **new file** (arquivo novo, em "Changes to be committed").

</details>

#### Exercício 2: Editado depois do commit

O `notas.py` entrou num commit ontem. Hoje você mudou uma linha. O que o `git status` diz sobre ele, e ele está pronto para o commit?

<details>
<summary>Ver resposta</summary>

Ele diz **modified: notas.py**, embaixo de "Changes not staged for commit". Ele **não** está pronto: você precisa rodar `git add notas.py` (ou `git add .`) antes.

</details>

#### Exercício 3: Lendo um diff

O que mudou neste arquivo?

```text
@@ -1,3 +1,3 @@
 print("Suas notas:")
-print("1. comprar leite")
+print("1. comprar café")
 print("2. ligar para o banco")
```

<details>
<summary>Ver resposta</summary>

Uma linha foi trocada: `print("1. comprar leite")` foi removida (`-`) e `print("1. comprar café")` foi acrescentada (`+`). A primeira e a última linha não mudaram.

</details>

### Conserte o erro

#### Exercício 4: O commit que não acontece

Alguém rodou estes comandos e recebeu "no changes added to commit". O que está faltando?

```powershell
cd ~\Projetos\notas
git commit -m "Mostra a quantidade de notas"
```

<details>
<summary>Ver resposta</summary>

O passo do `git add`. As mudanças nunca foram colocadas na área de preparação:

```powershell
cd ~\Projetos\notas
git add .
git commit -m "Mostra a quantidade de notas"
```

</details>

#### Exercício 5: Mensagens melhores

Reescreva estas mensagens de commit para que uma pessoa lendo o histórico entenda o que aconteceu.

1. `conserta`
2. `mais coisas`
3. `Mudei o modo de w para a na salvar_nota porque as notas sumiam toda vez que eu rodava o programa`

<details>
<summary>Ver resposta</summary>

Respostas possíveis:

1. `Corrige erro quando o arquivo de notas não existe`
2. `Adiciona menu com as opções adicionar, mostrar e sair`
3. `Mantém as notas antigas ao salvar uma nova`

A terceira estava comprida demais. Os detalhes (modo `w` em vez de `a`) aparecem no diff; a mensagem deve dizer **o que** a mudança faz, em poucas palavras.

</details>

### Escreva você

#### Exercício 6: O seu primeiro repositório

Escreva a sequência completa de comandos para: ir para `Projetos`, criar uma pasta `treino-git`, entrar nela, iniciar um repositório, conferir o status, criar um arquivo `ola.py` (no editor), adicionar o arquivo, fazer o commit com uma boa mensagem e ver o histórico com uma linha por commit.

<details>
<summary>Ver resposta</summary>

```powershell
cd ~\Projetos
mkdir treino-git
cd treino-git
git init
git status
# crie o ola.py no editor e salve
git status
git add ola.py
git commit -m "Adiciona o programa ola"
git log --oneline
```

</details>

#### Exercício 7: Um .gitignore para o projeto de notas

Escreva um `.gitignore` que ignore o arquivo de dados `notas.txt`, a pasta `__pycache__` e todo arquivo terminado em `.tmp`.

<details>
<summary>Ver resposta</summary>

```text
notas.txt
__pycache__/
*.tmp
```

</details>

#### Exercício 8: Três commits para três funcionalidades

Pegue o seu projeto `notas` do módulo 04. Transforme o projeto num repositório e registre o histórico em **três commits separados**: primeiro o programa básico, depois "mostrar a contagem", depois "ignorar notas vazias". Use `git log --oneline` no final. O que você deve ver?

<details>
<summary>Ver resposta</summary>

Algo assim (os seus identificadores vão ser diferentes), do mais novo para o mais antigo:

```text
c3d9e21 Ignora notas vazias
8a1f0b4 Mostra a quantidade de notas
7780a4a Adiciona o programa de notas
```

O segredo é fazer o commit **depois de cada funcionalidade**, e não tudo no final.

</details>

## Revisão

#### Revisão 1: arquivos (módulo 04)

O que isto mostra?

```python
with open("registro.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("primeira\n")

with open("registro.txt", "a", encoding="utf-8") as arquivo:
    arquivo.write("segunda\n")

with open("registro.txt", "r", encoding="utf-8") as arquivo:
    print(arquivo.read().splitlines())
```

<details>
<summary>Ver resposta</summary>

Saída:

```text
['primeira', 'segunda']
```

O `"w"` criou o arquivo com uma linha, o `"a"` acrescentou a segunda, e o `splitlines()` devolveu as duas numa lista.

</details>

#### Revisão 2: laços (módulo 02)

Escreva um laço que mostre cada mensagem de commit desta lista, numerada a partir de 1.

<!-- no-verify -->
```python
mensagens = ["Adiciona o programa de notas", "Mostra a quantidade de notas", "Ignora notas vazias"]
```

<details>
<summary>Ver resposta</summary>

```python
mensagens = ["Adiciona o programa de notas", "Mostra a quantidade de notas", "Ignora notas vazias"]
for numero, mensagem in enumerate(mensagens, start=1):
    print(f"{numero}. {mensagem}")
```

Saída:

```text
1. Adiciona o programa de notas
2. Mostra a quantidade de notas
3. Ignora notas vazias
```

</details>

## Resumo

- Um commit é um ponto de salvamento do seu projeto, com uma mensagem, um autor e uma data.
- O ciclo é: editar, `git add`, `git commit -m "mensagem"`. Use `git status` antes e depois.
- Pasta de trabalho, área de preparação, histórico: o `add` coloca as mudanças na caixa, o `commit` fecha a caixa.
- `git log --oneline` mostra o histórico; `git diff` mostra o que mudou, linha por linha.
- O `.gitignore` lista arquivos que o Git nunca deve acompanhar, como arquivos de dados e a pasta `__pycache__/`.

## Se você travar

- **`fatal: not a git repository`**: você está na pasta errada. Rode `pwd`, depois `cd` para a pasta do projeto.
- **`no changes added to commit`**: você esqueceu o `git add`. Rode `git status` para ver o que está esperando.
- **O terminal parece travado depois do `git commit`**: você esqueceu o `-m` e o Git abriu um editor. Releia [Esquecer o `-m`](#esquecer-o--m).
- **O `git status` lista centenas de arquivos**: você rodou `git init` numa pasta grande demais. Releia [Rodar o `git init` no lugar errado](#rodar-o-git-init-no-lugar-errado).
- O `git status` é sempre seguro de rodar, e a mensagem dele quase sempre diz o próximo passo. Leia devagar. Ainda sem saída? Siga os passos de [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Você pode seguir para a próxima aula se consegue, sem olhar:

- [ ] Explicar a diferença entre a pasta de trabalho, a área de preparação e o histórico
- [ ] Fazer o ciclo `git status`, `git add .`, `git commit -m "..."` num projeto seu
- [ ] Escrever uma mensagem de commit que completa a frase "Este commit..."

<!-- nav:start -->

---

[← Anterior: 05 · Git e GitHub](README.md) · [Índice](../README.md) · [Próxima: GitHub →](02-github.md)

<!-- nav:end -->
