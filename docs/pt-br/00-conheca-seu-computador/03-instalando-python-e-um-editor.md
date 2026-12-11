# Instalando o Python e um editor

> **Em uma frase:** você instala duas ferramentas, o Python (o programa que executa o seu código) e um editor de código (o programa onde você escreve), e depois confere que o terminal encontra o Python.

**Tempo:** cerca de 40 minutos · **Você precisa de:** [O terminal](02-o-terminal.md) · **Ao final você vai saber:** instalar o Python e um editor de código, conferir os dois pelo terminal e abrir sua pasta `Projetos` no editor

## Por que importa

A instalação é a etapa em que mais gente que estuda sozinha trava, porque as telas mudam de um computador para outro e os erros são confusos. Vá com calma, leia cada tela antes de clicar e confira cada passo antes de seguir. Você só faz isso uma vez.

## Analogia

O Python é o **forno**: é ele que de fato transforma o seu trabalho. O editor é a **bancada**: onde você dá forma à peça antes de ela ir para o forno. Você precisa dos dois, e são coisas separadas. Dá para escrever Python em qualquer editor, e o editor precisa do Python instalado para rodar o seu código.

## A ideia, passo a passo

### Passo 1: Instale o Python

O Python é gratuito e vem do [python.org](https://www.python.org/). Escolha o seu sistema abaixo.

#### Windows

O jeito recomendado é o **Python Install Manager** (gerenciador de instalação do Python). Dá para conseguir de dois jeitos, e os dois são idênticos:

- **Microsoft Store (mais fácil):** abra o aplicativo Microsoft Store, procure **Python Install Manager** e clique em **Instalar** (ou **Obter**).
- **python.org:** entre em [python.org/downloads](https://www.python.org/downloads/), baixe o Python install manager para Windows, dê dois cliques no arquivo e escolha **Install**.

Quando terminar:

1. **Feche** qualquer terminal que estiver aberto e abra uma janela **nova** do PowerShell. O terminal só fica sabendo de programas novos quando abre.
2. Digite `python` e aperte Enter.
3. Na primeira vez, o gerenciador pode avisar que precisa instalar uma versão do Python e pode perguntar se deve adicionar uma pasta ao seu **PATH** (você vai ver o que é isso logo abaixo). As perguntas costumam vir em inglês. Leia cada uma e responda sim (digite `y` e aperte Enter) às opções sugeridas.
4. Quando aparecer uma linha começando com `>>>`, o Python está rodando. Digite `exit()` e aperte Enter para sair.

> **Guias mais antigos** na internet mandam baixar um "instalador do Windows" e marcar uma caixa chamada **Add python.exe to PATH**. Esse instalador ainda funciona para versões antigas, mas o jeito recomendado hoje é o install manager. Se você já instalou o Python desse jeito e o `python --version` funciona, pode manter.

#### macOS

1. Entre em [python.org/downloads](https://www.python.org/downloads/) e clique no botão amarelo **Download Python**. Um arquivo `.pkg` é baixado.
2. Dê dois cliques nele e vá clicando em **Continuar** e **Instalar**, como em qualquer outro aplicativo do Mac.
3. Abra uma janela **nova** do Terminal.

No macOS o comando costuma ser `python3`, não `python`. Sempre que este curso disser `python`, digite `python3` no Mac.

#### Linux

O Python quase sempre já vem instalado. Abra um terminal e tente `python3 --version`. Se aparecer "command not found", instale pelo gerenciador de pacotes do seu sistema, por exemplo no Ubuntu:

```bash
sudo apt install python3
```

### Passo 2: Confira se deu certo

Numa janela **nova** do terminal, digite:

```powershell
PS C:\Users\ana> python --version
Python 3.15.0
```

No macOS e no Linux:

```bash
$ python3 --version
Python 3.15.0
```

O seu número pode ser diferente. Qualquer coisa a partir de `Python 3.12` serve para este curso. Se aparece um número de versão, o Python está instalado e o terminal consegue encontrá-lo.

No Windows, `py --version` também funciona. O `py` é um atalho que vem com o install manager.

### O que é o PATH?

Quando você digita `python`, como o terminal sabe onde está o programa Python? Ele procura numa lista de pastas chamada **PATH** ("caminho", em inglês). Se a pasta onde o Python mora está na lista, o comando funciona. Se não está, aparece um erro assim:

```powershell
PS C:\Users\ana> python --version
python : O termo 'python' não é reconhecido como nome de cmdlet, função, arquivo de script ou programa operável.
```

Isso **não** quer dizer que o Python não está instalado. Quer dizer que o terminal não sabe **onde** ele está. Pense numa lista telefônica: o Python existe, mas o número dele não está listado.

Como resolver, nesta ordem:

1. **Feche o terminal e abra um novo.** Isso resolve com uma frequência surpreendente.
2. Tente `py --version` (Windows).
3. Rode `python` uma vez e aceite quando ele oferecer adicionar uma pasta ao PATH.
4. Reinicie o computador.
5. Ainda travado? Pesquise na internet a mensagem de erro exata, mais "Windows" e "Python install manager".

### Passo 3: Instale um editor de código

Até daria para escrever código no Bloco de Notas, mas um **editor de código** ajuda muito: ele colore o código para facilitar a leitura, avisa sobre erros e tem um terminal embutido. Este curso funciona com qualquer um destes dois (ambos gratuitos):

- **VS Code:** [code.visualstudio.com](https://code.visualstudio.com/)
- **Cursor:** [cursor.com](https://cursor.com/) (é o VS Code com recursos de IA; tudo funciona do mesmo jeito)

Baixe a versão para o seu sistema e instale.

**No Windows**, durante a instalação, deixe marcada a caixa **Add to PATH** (normalmente já vem marcada). Ela permite abrir o editor pelo terminal digitando `code .` (ou `cursor .`).

**No macOS**, arraste o aplicativo para a pasta **Aplicativos**. Depois abra o editor, aperte Cmd + Shift + P, digite `shell command` e escolha **Shell Command: Install 'code' command in PATH** (no Cursor: `Install 'cursor' command`).

Os menus do editor vêm em inglês. Neste curso, os nomes dos menus aparecem em inglês, com a tradução entre parênteses quando ajudar.

### Passo 4: Adicione duas extensões

Extensões são pequenos complementos para o editor. Você precisa de duas:

1. Abra o editor.
2. Clique no ícone **Extensions** (Extensões) na barra lateral da esquerda (parece quatro quadradinhos), ou aperte Ctrl + Shift + X.
3. Procure **Python** e instale a que é publicada pela **Microsoft**. Ela ajuda o editor a entender código Python.
4. Procure **Ruff** e instale a que é publicada pela **Astral**. Ela aponta erros e deixa o código formatado de um jeito organizado.

### Passo 5: Abra sua pasta Projetos

Sempre abra uma **pasta** no editor, não um arquivo solto. Assim você vê todos os seus arquivos à esquerda, e o terminal embutido começa no lugar certo.

1. No editor, clique em **File → Open Folder** (Arquivo → Abrir Pasta).
2. Escolha sua pasta `Projetos` (ou `Projetos\curso-python`, se você já criou) e clique em **Selecionar pasta** (ou **Abrir**).
3. Se o editor perguntar "Do you trust the authors of the files in this folder?" ("Você confia nos autores dos arquivos desta pasta?"), clique em **Yes, I trust the authors**. São os seus próprios arquivos.

À esquerda, agora aparece o painel **Explorer** com o conteúdo da sua pasta.

### Passo 6: O terminal embutido

Abra o terminal dentro do editor: menu **Terminal → New Terminal** (Terminal → Novo Terminal), ou aperte **Ctrl + '** (a tecla de aspas simples, ao lado do Enter no teclado brasileiro; em teclados americanos é a tecla de crase, abaixo do Esc).

Um painel de terminal aparece embaixo, no editor. Olhe o prompt: ele já mostra o caminho da pasta que você abriu. Digite `python --version` ali para conferir que também funciona dentro do editor.

A partir de agora, dá para fazer tudo numa janela só: escrever o código em cima e rodar embaixo.

## Erros comuns

### "python não é reconhecido" logo depois de instalar

**Por quê:** o terminal foi aberto **antes** da instalação, então ainda está com o PATH antigo.

**Como resolver:** feche todos os terminais (inclusive o que está dentro do editor) e abra um novo.

### No Windows, digitar `python` abre a Microsoft Store

**Por quê:** o Windows tem um "python" de mentirinha que manda você para a Store quando o Python ainda não está instalado.

**Como resolver:** instale o Python Install Manager pela Store (Passo 1) e abra um terminal novo.

### No Mac, `python` diz "command not found"

**Por quê:** no macOS o comando é `python3`.

**Como resolver:** digite `python3 --version` e use `python3` sempre que o curso disser `python`.

### Abrir um arquivo solto em vez de uma pasta

Você dá dois cliques num arquivo `.py`. O editor abre, mas o painel da esquerda fica vazio, e o terminal embutido começa em outra pasta.

**Como resolver:** use **File → Open Folder** e escolha a pasta.

## Exercícios

### Preveja o resultado

#### Exercício 1: Qual versão?

Você digita `python --version` e aparece `Python 3.9.6`. Dá para usar neste curso?

<details>
<summary>Ver resposta</summary>

É antiga demais. Este curso precisa do Python 3.12 ou mais novo. Instale uma versão mais recente (Passo 1). No Mac, confira se você digitou `python3`: alguns Macs têm um Python antigo já embutido.

</details>

#### Exercício 2: Não reconhecido

Você instala o Python, volta para o terminal que estava aberto o tempo todo e digita `python --version`. Aparece "não é reconhecido". Qual é a primeira coisa a tentar?

<details>
<summary>Ver resposta</summary>

Fechar esse terminal e abrir um novo. O terminal só conhece os programas que já estavam instalados quando ele abriu.

</details>

### Conserte o erro

#### Exercício 3: O painel vazio

Você abriu o `ola.py` com dois cliques. O editor mostra o código, mas o painel Explorer, à esquerda, está vazio, e o terminal embutido começa em `C:\Users\ana` em vez de `C:\Users\ana\Projetos`. O que você deveria fazer?

<details>
<summary>Ver resposta</summary>

Abrir a **pasta**, não o arquivo: **File → Open Folder** e escolher `Projetos`. Ou, num terminal que já está em `Projetos`, digitar `code .` (ou `cursor .`).

</details>

### Escreva você

#### Exercício 4: Confira sua bancada

Faça isto no seu computador e anote os resultados num arquivo de anotações ou no papel:

1. Num terminal novo, rode `python --version` (ou `python3 --version`).
2. Abra sua pasta `Projetos` no editor.
3. Abra o terminal embutido e rode `pwd`.
4. No terminal embutido, rode `python --version` de novo.

<details>
<summary>Ver resposta</summary>

Você deve ver algo assim:

```powershell
PS C:\Users\ana\Projetos> python --version
Python 3.15.0
PS C:\Users\ana\Projetos> pwd

Path
----
C:\Users\ana\Projetos
```

O importante: uma versão 3.12 ou mais nova, e o `pwd` mostrando sua pasta `Projetos`. Se algum passo falhar, leia a seção "Se você travar" abaixo.

</details>

## Revisão

#### Revisão 1: Onde o terminal embutido começa?

Você abriu `C:\Users\ana\Projetos\curso-python` no editor. Em que pasta o terminal embutido começa?

<details>
<summary>Ver resposta</summary>

```text
C:\Users\ana\Projetos\curso-python
```

O terminal embutido começa na pasta que você abriu. Dá para confirmar com `pwd` (veja [O terminal](02-o-terminal.md)).

</details>

#### Revisão 2: O que é o `.`?

O que o `.` quer dizer em `code .`?

<details>
<summary>Ver resposta</summary>

"Esta pasta, aqui mesmo". `code .` abre o editor na pasta em que o terminal está.

</details>

## Resumo

- O **Python** executa o seu código. No Windows, instale com o **Python Install Manager** (Microsoft Store ou python.org). No macOS, use o instalador do python.org. No Linux, ele geralmente já está lá.
- Confira com `python --version` (`python3 --version` no macOS e no Linux). Você precisa da versão 3.12 ou mais nova.
- **"Não é reconhecido"** é problema de **PATH**, não falta do Python. Primeira solução: abrir um terminal novo.
- Instale o **VS Code** ou o **Cursor**, mais as extensões **Python** e **Ruff**.
- Sempre abra uma **pasta** no editor. O terminal embutido começa nela.

## Se você travar

- **"O termo 'python' não é reconhecido":** abra um terminal novo, depois tente `py --version`, depois reinicie o computador. Veja "O que é o PATH?" acima.
- **O install manager faz perguntas que você não entende:** as respostas sugeridas servem. Se ele perguntar sobre adicionar algo ao PATH, diga sim.
- **Suas telas estão diferentes dos passos daqui:** instaladores mudam com o tempo. Procure a mesma ideia (instalar, adicionar ao PATH, abrir um terminal novo) em vez do nome exato dos botões.
- **Nada funciona depois de 30 minutos:** pare, faça uma pausa e volte. Depois pesquise a mensagem de erro exata. Veja [Quando você travar](06-quando-voce-travar.md).

## Checkpoint

Você está pronto para a próxima aula se consegue:

- [ ] Rodar `python --version` (ou `python3 --version`) num terminal novo e ver 3.12 ou mais.
- [ ] Abrir sua pasta `Projetos` no editor e ver os arquivos dela à esquerda.
- [ ] Abrir o terminal embutido e confirmar com `pwd` que ele está na sua pasta `Projetos`.

<!-- nav:start -->

---

[← Anterior: O terminal](02-o-terminal.md) · [Índice](../README.md) · [Próxima: Seu primeiro programa →](04-seu-primeiro-programa.md)

<!-- nav:end -->
