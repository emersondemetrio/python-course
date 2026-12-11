# GitHub

> **Em uma frase:** o GitHub é um site que guarda uma cópia do seu repositório Git na internet, para ele ficar protegido, visível para outras pessoas e fácil de trabalhar em conjunto.

**Tempo:** cerca de 45 minutos · **Você precisa de:** [Git básico](01-git-basico.md) e uma conta gratuita em [github.com](https://github.com) · **Ao final você vai saber:** colocar um projeto na internet, baixar e atualizar

## Por que importa

O seu histórico do Git mora na pasta `.git` do **seu** computador. Se o computador quebrar, o histórico vai junto. E ninguém mais consegue ver ou ajudar com o seu código. O GitHub resolve as duas coisas: guarda uma cópia na internet, mostra o seu código e o histórico dele no navegador, e deixa outras pessoas baixarem, sugerirem mudanças ou trabalharem junto com você. Para quem programa, um perfil no GitHub também funciona como portfólio: mostra o que você já construiu.

## Analogia

Pense num caderno de receitas que você guarda em casa (o seu **repositório local**) e numa cópia compartilhada guardada numa biblioteca (o **repositório remoto**, no GitHub). Depois de escrever receitas novas em casa, você leva até a biblioteca para atualizar a cópia compartilhada (**push**, empurrar). Se uma amiga acrescentou receitas na cópia da biblioteca, você traz essas receitas para casa (**pull**, puxar). Alguém novo pode tirar uma cópia completa do caderno da biblioteca para começar o próprio caderno (**clone**, clonar).

O Git é o sistema do caderno. O GitHub é a biblioteca.

## A ideia, passo a passo

### Repositório e remoto

- Um **repositório** (ou "repo") é a pasta de um projeto com o histórico do Git.
- Um **remoto** é outra cópia desse mesmo repositório, em outro lugar, normalmente no GitHub. O seu repositório local conhece o remoto por um apelido curto. Por tradição, o remoto principal se chama **`origin`** (origem).

Git e GitHub são coisas diferentes: o Git é o programa no seu computador, o GitHub é uma empresa e um site. Dá para usar o Git sem o GitHub, mas não o GitHub sem o Git.

### Criando um repositório no GitHub

O site do GitHub é em inglês. Os nomes dos botões aparecem aqui como você vai vê-los na tela, com a tradução.

1. Entre na sua conta em [github.com](https://github.com).
2. Clique no **+** no canto de cima, à direita, e depois em **New repository** (novo repositório).
3. Dê um nome sem espaços, como `notas`.
4. Escolha **Public** (público: qualquer pessoa vê) ou **Private** (privado: só você e quem você convidar).
5. Se você já tem um projeto no computador, deixe a opção "Add a README file" (adicionar um arquivo README) **desmarcada**, para o repositório on-line começar vazio.
6. Clique em **Create repository** (criar repositório).

O GitHub então mostra uma página com comandos. O endereço do seu repositório é parecido com isto:

```text
https://github.com/seu-usuario/notas.git
```

### Ligando o seu repositório local: `git remote add`

No terminal, dentro da pasta do seu projeto (que já tem commits da aula anterior):

```powershell
cd ~\Projetos\notas
git remote add origin https://github.com/seu-usuario/notas.git
git remote -v
```

```text
origin  https://github.com/seu-usuario/notas.git (fetch)
origin  https://github.com/seu-usuario/notas.git (push)
```

`git remote add origin <endereço>` quer dizer "guarde este endereço com o apelido `origin`". `git remote -v` lista os remotos, para você conferir. Você faz isso **uma vez por projeto**.

### Enviando os seus commits: `git push`

```powershell
git branch -M main
git push -u origin main
```

- `git branch -M main` garante que a linha principal do seu histórico se chama `main`. Se já se chama, nada muda.
- `git push -u origin main` envia os commits da `main` para o `origin`. O `-u` faz o Git lembrar essa combinação, então da próxima vez basta digitar `git push`.

Na primeira vez, o Git pede para você entrar na sua conta. No Windows, normalmente abre uma janela do navegador: entre no GitHub por ali e autorize. Depois disso, o Git lembra de você.

Atualize a página do repositório no GitHub: os seus arquivos estão lá.

A partir de agora, o ciclo fica assim:

```powershell
git add .
git commit -m "Descreve o que mudou"
git push
```

Os commits são feitos no seu computador. **Nada vai para a internet até você dar push.**

### Pegando uma cópia de um repositório: `git clone`

Para baixar um repositório do GitHub (seu, ou um público de outra pessoa) para uma pasta nova:

```powershell
cd ~\Projetos
git clone https://github.com/seu-usuario/notas.git
cd notas
```

O `clone` cria a pasta, baixa todos os arquivos **e** o histórico inteiro, e já configura o `origin` sozinho. Use quando o projeto ainda não está no seu computador, por exemplo num computador novo.

### Recebendo commits novos: `git pull`

Se a cópia on-line tem commits que você não tem (porque outra pessoa deu push, ou você deu push de outro computador, ou editou um arquivo direto no site do GitHub), traga esses commits para o seu computador:

```powershell
git pull
```

Um bom hábito: rode `git pull` antes de começar a trabalhar, para partir da versão mais nova.

### O README

Quando você abre um repositório no GitHub, o arquivo `README.md` aparece na página principal. Ele é a placa de boas-vindas do seu projeto. Um README simples responde:

- O que é este projeto?
- Como eu rodo?

```text
# Notas

Um pequeno programa de terminal para guardar e listar notas rápidas.

## Como rodar

python notas.py
```

O `.md` quer dizer Markdown, um formato de texto simples. Você vai aprender na próxima aula. Adicione o README, faça o commit e o push como qualquer outro arquivo.

### Vendo o histórico no site

Na página do seu repositório no GitHub:

- Clique em **commits** (perto do topo, com um ícone de relógio) para ver a lista de commits, igual ao `git log`.
- Clique em qualquer commit para ver o diff dele, com as linhas acrescentadas em verde e as removidas em vermelho.
- Clique em qualquer arquivo e depois em **History** (histórico) para ver só os commits que mudaram aquele arquivo.

### Público ou privado, e como mudar depois

Um repositório **público** pode ser visto por qualquer pessoa na internet (só você e os colaboradores conseguem mudar). Um **privado** fica invisível para os outros. Para mudar depois: abra o repositório, vá em **Settings** (configurações), desça até o final ("Danger Zone", a zona de perigo) e use **Change visibility** (mudar visibilidade).

Nunca coloque senhas, chaves de acesso ou dados pessoais num repositório público. Tudo o que entra num push fica no histórico, mesmo se você apagar o arquivo depois.

### Trabalhando com alguém: colaboradores

Para deixar outra pessoa dar push no seu repositório:

1. Abra o repositório no GitHub e vá em **Settings**.
2. Clique em **Collaborators** (colaboradores) no menu da esquerda.
3. Clique em **Add people** (adicionar pessoas) e digite o nome de usuário dela no GitHub.
4. Ela recebe um convite por e-mail e precisa aceitar.

Depois ela faz `git clone` do repositório, cria commits e dá `git push`. Você dá `git pull` para receber o trabalho dela.

## Erros comuns

### Dar push antes de fazer o commit

```powershell
git push
```

```text
Everything up-to-date
```

"Tudo atualizado." Você editou arquivos, mas só deu push. O Git diz que está tudo atualizado porque **não existem commits novos** para enviar. **Correção:** `git add .`, `git commit -m "..."`, e só então `git push`.

### O remoto já existe

```text
error: remote origin already exists.
```

"O remoto origin já existe." Você rodou `git remote add origin ...` duas vezes. Confira com `git remote -v`. Se o endereço estiver errado, corrija com:

```powershell
git remote set-url origin https://github.com/seu-usuario/notas.git
```

### Push recusado porque o GitHub tem commits mais novos

```text
! [rejected]        main -> main (fetch first)
error: failed to push some refs to 'https://github.com/seu-usuario/notas.git'
```

"Recusado: busque primeiro." A cópia on-line tem commits que você não tem (talvez você tenha editado o README no site). **Correção:** `git pull` primeiro, depois `git push`.

### Clonar dentro de outro repositório

Se você rodar `git clone` estando dentro da pasta de um projeto que já existe, acaba com um repositório dentro de outro, o que confunde o Git. **Correção:** sempre vá para `cd ~\Projetos` (ou outra pasta comum) antes de clonar.

## Exercícios

### Preveja a saída

#### Exercício 1: Onde estão as minhas mudanças?

Você editou o `notas.py`, rodou `git add .` e `git commit -m "Adiciona menu"`, e depois desligou o computador. A mudança está no GitHub?

<details>
<summary>Ver resposta</summary>

**Não.** O commit existe só no seu computador. Ele só vai para o GitHub depois do `git push`.

</details>

#### Exercício 2: Clone ou pull?

Para cada situação, qual comando você usa: `git clone` ou `git pull`?

1. Você comprou um computador novo e quer o seu projeto `notas` nele.
2. Você já tem o projeto, mas um colaborador deu push em commits novos ontem.

<details>
<summary>Ver resposta</summary>

1. `git clone`: o projeto ainda não está neste computador.
2. `git pull`: o projeto já está lá, você só precisa dos commits novos.

</details>

### Conserte o erro

#### Exercício 3: O passo esquecido

Alguém criou um repositório vazio no GitHub e rodou isto dentro do seu projeto, que já tem commits. O push falha porque o Git não sabe onde fica o `origin`. O que está faltando?

```powershell
cd ~\Projetos\notas
git push -u origin main
```

<details>
<summary>Ver resposta</summary>

O remoto nunca foi adicionado:

```powershell
cd ~\Projetos\notas
git remote add origin https://github.com/seu-usuario/notas.git
git push -u origin main
```

</details>

### Escreva você

#### Exercício 4: Colocar o projeto de notas na internet

O seu projeto `notas` já tem commits (da aula anterior). Escreva todos os passos para colocá-lo no GitHub como um repositório público, incluindo onde clicar no site.

<details>
<summary>Ver resposta</summary>

No site: **+** > **New repository**, nome `notas`, **Public**, deixe "Add a README file" desmarcado, **Create repository**.

No terminal:

```powershell
cd ~\Projetos\notas
git remote add origin https://github.com/seu-usuario/notas.git
git branch -M main
git push -u origin main
```

Depois atualize a página do repositório para ver os arquivos.

</details>

#### Exercício 5: Um README para o projeto de notas

Escreva um `README.md` para o projeto de notas com um título, uma frase sobre o que ele faz e uma seção "Como rodar". Faça o commit e o push. Quais comandos você usa depois de escrever o arquivo?

<details>
<summary>Ver resposta</summary>

Um README possível:

```text
# Notas

Um pequeno programa que guarda notas rápidas num arquivo de texto e lista as notas.

## Como rodar

python notas.py
```

Depois:

```powershell
git add README.md
git commit -m "Adiciona README"
git push
```

</details>

#### Exercício 6: Convidar uma pessoa para estudar junto

Liste os passos para deixar uma amiga com o usuário `parceira-de-estudo` no GitHub dar push no seu repositório `notas`.

<details>
<summary>Ver resposta</summary>

Página do repositório > **Settings** > **Collaborators** > **Add people** > digite `parceira-de-estudo` > envie o convite. Ela aceita o convite pelo e-mail e depois roda `git clone https://github.com/seu-usuario/notas.git`.

</details>

## Revisão

#### Revisão 1: git status ([Git básico](01-git-basico.md))

Você criou o `menu.py` e editou o `notas.py`, que já tinha entrado num commit. Você não rodou `git add`. Como o `git status` descreve cada arquivo?

<details>
<summary>Ver resposta</summary>

O `menu.py` aparece como **untracked** (o Git nunca viu). O `notas.py` aparece como **modified** (conhecido, mas diferente do último commit). Nenhum dos dois está na área de preparação ainda.

</details>

#### Revisão 2: funções e return (módulo 03)

O que isto mostra?

```python
def endereco_repo(usuario, nome):
    return f"https://github.com/{usuario}/{nome}.git"


print(endereco_repo("ana-souza", "notas"))
```

<details>
<summary>Ver resposta</summary>

Saída:

```text
https://github.com/ana-souza/notas.git
```

A função monta um texto com uma f-string e devolve; o `print` mostra.

</details>

## Resumo

- O GitHub guarda uma cópia on-line (um **remoto**, normalmente chamado `origin`) do seu repositório Git.
- Ligue uma vez com `git remote add origin <endereço>`, depois `git push -u origin main`. Daí em diante, só `git push`.
- Os commits ficam só no seu computador até você dar push. O `git pull` traz commits novos do GitHub; o `git clone` baixa um projeto pela primeira vez.
- O `README.md` é a página de entrada do seu repositório: diga o que é o projeto e como rodar.
- Repositórios públicos são visíveis para todo mundo: nunca envie senhas ou dados pessoais.

## Se você travar

- **`Everything up-to-date`, mas a sua mudança não está no GitHub**: você não fez o commit. `git add .`, `git commit -m "..."`, depois `git push`.
- **`error: remote origin already exists`**: você adicionou o remoto duas vezes. O `git remote -v` mostra o que está configurado.
- **`! [rejected] ... (fetch first)`**: o GitHub tem commits que você não tem. `git pull`, depois `git push`.
- **A janela de login não aparece, ou a senha é recusada**: o GitHub não aceita mais a senha da sua conta no terminal. Deixe a janela do navegador fazer o login, ou procure por "GitHub CLI gh auth login" na documentação do GitHub.
- Ainda sem saída? Siga os passos de [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Você pode seguir para a próxima aula se consegue, sem olhar:

- [ ] Explicar a diferença entre `git clone`, `git pull` e `git push`
- [ ] Dizer por que um commit não está no GitHub até você dar push
- [ ] Encontrar a lista de commits de um dos seus repositórios no site do GitHub

<!-- nav:start -->

---

[← Anterior: Git básico](01-git-basico.md) · [Índice](../README.md) · [Próxima: Markdown →](03-markdown.md)

<!-- nav:end -->
