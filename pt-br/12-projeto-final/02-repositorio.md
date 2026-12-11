# Marco 2: Um repositório

> **Em uma frase:** o Atanor ganha uma história: você coloca o projeto no Git e publica na sua própria página do GitHub.

**Tempo:** cerca de 60 minutos · **Você precisa de:** [Marco 1](01-arquivo-de-texto.md) e [05 · Git e GitHub](../05-git-e-github/README.md) · **Ao final você vai saber:** criar um repositório, deixar dados pessoais de fora com o `.gitignore`, fazer commit e enviar com push

## Objetivo

Colocar o Atanor no Git e publicar na sua conta do GitHub. Daqui em diante, todo marco termina com um commit.

## Pré-requisitos

Módulo 05: `git init`, `status`, `add`, `commit`, `log`, `.gitignore`, Markdown e GitHub. Se precisar, releia [Git básico](../05-git-e-github/01-git-basico.md) e [GitHub](../05-git-e-github/02-github.md).

## O que você vai construir

- Um repositório Git local dentro da pasta `atanor`.
- Um `.gitignore` que deixa os seus dados pessoais fora do Git.
- Um `README.md` que explica o programa.
- Um repositório no GitHub com o seu primeiro commit.

## Passo a passo

### Passo 1: Comece o repositório

Abra o terminal na pasta `atanor` e crie um repositório Git. Depois, veja o estado dele.

<details>
<summary>Ver resposta</summary>

```powershell
cd ~\Projetos\atanor
git init
git status
```

```console
Initialized empty Git repository in C:/Users/voce/Projetos/atanor/.git/
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        atanor.py
        pecas.txt
```

O Git fala em inglês. "Untracked" quer dizer que o Git está vendo os arquivos, mas ainda não guarda o histórico deles.

Se o branch se chamar `master` em vez de `main`, rode `git branch -M main` uma vez.

</details>

### Passo 2: Deixe seus dados fora do Git

O `pecas.txt` são **os seus dados**, não fazem parte do programa. Quem baixar o seu programa deve começar com a lista vazia, e não com as suas peças. Crie um arquivo chamado `.gitignore` (o nome começa com ponto) e peça ao Git para ignorar o `pecas.txt`.

<details>
<summary>Ver resposta</summary>

Conteúdo do `.gitignore`:

```text
# Meus dados pessoais
pecas.txt
pecas.json
*.db

# O Python cria estes sozinho
__pycache__/
.venv/
```

Rode `git status` de novo: o `pecas.txt` sumiu da lista. O arquivo continua no seu computador, o Git só finge que ele não existe.

Já colocamos `pecas.json`, `*.db`, `__pycache__/` e `.venv/` porque eles vão aparecer nos próximos marcos.

</details>

### Passo 3: Escreva o README

Crie o `README.md` com:

1. Um título.
2. Uma frase dizendo o que o programa faz.
3. Uma seção "Como rodar" com o comando.
4. Uma seção "Situação" dizendo em que marco você está.

<details>
<summary>Ver resposta</summary>

````markdown
# Atanor

Um programinha para catalogar as minhas peças de cerâmica.

## Como rodar

```powershell
python atanor.py
```

## Situação

Marco 2 de 8: as peças ficam guardadas num arquivo de texto.
````

Abra a pré-visualização de Markdown no Cursor para ver como fica.

</details>

### Passo 4: O primeiro commit

Adicione os arquivos e faça o primeiro commit.

<details>
<summary>Ver resposta</summary>

```powershell
git add atanor.py .gitignore README.md
git status
git commit -m "Guarda e lista peças de cerâmica num arquivo de texto"
git log --oneline
```

```console
a1b2c3d (HEAD -> main) Guarda e lista peças de cerâmica num arquivo de texto
```

O seu hash (`a1b2c3d`) vai ser diferente. Cada commit tem o seu.

</details>

### Passo 5: Crie o repositório no GitHub

No github.com, clique em **New repository**:

- Nome (Repository name): `atanor`
- Public
- **Não** adicione README, `.gitignore` nem licença (você já tem).

Depois disso, o GitHub mostra os comandos para ligar a sua pasta a ele.

<details>
<summary>Ver resposta</summary>

```powershell
git remote add origin https://github.com/SEU-USUARIO/atanor.git
git push -u origin main
```

- `remote add origin` diz ao seu repositório local onde fica a cópia online dele. `origin` é só o apelido de costume.
- `push -u origin main` envia os seus commits. O `-u` guarda o destino, então da próxima vez basta `git push`.

Atualize a página no GitHub: seus arquivos e o README estão lá.

</details>

### Passo 6: O ciclo do dia a dia

Mude alguma coisa pequena (por exemplo, a mensagem `Salva!` para `Peça salva!`) e passe pelo ciclo completo.

<details>
<summary>Ver resposta</summary>

```powershell
git status
git diff
git add atanor.py
git commit -m "Deixa a mensagem de salvar mais clara"
git push
```

O `git diff` mostra exatamente o que mudou antes de você fazer o commit. Acostume-se a ler: é a sua última chance de pegar um erro.

</details>

## Confira se funciona

- `git log --oneline` mostra pelo menos dois commits.
- A sua página no GitHub mostra `atanor.py`, `.gitignore` e `README.md`.
- O `pecas.txt` **não** está no GitHub.

## Commit

```powershell
git commit -m "Adiciona README e .gitignore"
```

## Desafios extras

#### Extra 1: Uma boa mensagem de commit

Qual destas mensagens é a melhor, e por quê?

1. `mudanças`
2. `arrumei umas coisas no atanor`
3. `Pede a técnica ao guardar uma peça`

<details>
<summary>Ver resposta</summary>

A número 3. Ela diz **o que** o commit faz, em poucas palavras, começando com um verbo. Daqui a seis meses, o `git log` vai poder ser lido como uma lista de tudo o que você fez. "mudanças" não diz nada.

</details>

#### Extra 2: Olhe o passado

Use `git log` para achar o seu primeiro commit e `git show` para ver o que ele tinha.

<details>
<summary>Ver resposta</summary>

```powershell
git log --oneline
git show a1b2c3d
```

Troque `a1b2c3d` pelo hash do seu primeiro commit. Aperte `q` para sair da visualização.

</details>

## Se você travar

- `fatal: not a git repository`: o terminal não está dentro da pasta `atanor`. Use `pwd` e depois `cd` até ela.
- O `git push` pede uma senha e recusa a sua: o GitHub não aceita mais a senha da conta no terminal. Siga a parte de login da aula [GitHub](../05-git-e-github/02-github.md) (login pelo navegador ou um token de acesso pessoal).
- O `pecas.txt` continua aparecendo no `git status`: confira se o arquivo se chama exatamente `.gitignore` (com o ponto e sem `.txt` no fim) e se está dentro da pasta `atanor`.
- Continua sem saída? Siga os passos de [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Você pode seguir para a próximo marco se consegue:

- [ ] Explicar por que o `pecas.txt` está no `.gitignore`.
- [ ] Fazer uma mudança, ver com `git diff`, fazer o commit e enviar com push sem olhar os passos.
- [ ] Achar o seu projeto na sua página do GitHub.

<!-- nav:start -->

---

[← Anterior: Marco 1: Um arquivo de texto](01-arquivo-de-texto.md) · [Índice](../README.md) · [Próxima: Marco 3: Registros em JSON →](03-registros-em-json.md)

<!-- nav:end -->
