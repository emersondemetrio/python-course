# O terminal

> **Em uma frase:** o terminal é uma janela onde você dá instruções ao computador digitando comandos de texto, em vez de clicar.

**Tempo:** cerca de 40 minutos · **Você precisa de:** [Arquivos e pastas](01-arquivos-e-pastas.md) · **Ao final você vai saber:** abrir um terminal, ver onde você está, listar o que tem numa pasta, andar entre pastas e criar pastas novas

## Por que importa

Quem programa roda o código pelo terminal, instala ferramentas pelo terminal e usa o Git pelo terminal. Você não precisa virar especialista, mas precisa se sentir em casa com um punhado de comandos. Uns dez comandos cobrem quase tudo deste curso.

## Analogia

Pense nas suas pastas como cômodos de um prédio. Cada pasta é um cômodo, e um cômodo pode ter portas para outros cômodos dentro dele.

No Explorador de Arquivos ou no Finder, você anda pelo prédio clicando. No terminal, você está em **um cômodo de cada vez** e se move dizendo para onde quer ir: "entra na cozinha", "volta para o corredor", "o que tem neste cômodo?". O terminal sempre sabe em qual cômodo você está.

## A ideia, passo a passo

### Abrindo o terminal

- **Windows:** aperte a tecla Windows, digite `PowerShell` e aperte Enter. Abre uma janela de fundo escuro (geralmente azul ou preto).
- **macOS:** aperte Cmd + Espaço, digite `Terminal` e aperte Enter.
- **Linux:** geralmente Ctrl + Alt + T.

O editor de código também tem um terminal embutido (você instala o editor na próxima aula). Ele funciona exatamente do mesmo jeito.

### O prompt

Quando o terminal abre, aparece uma linha assim:

```powershell
PS C:\Users\ana>
```

No macOS ou no Linux, algo mais parecido com isto:

```bash
ana@notebook:~$
```

Isso é o **prompt**. Ele quer dizer "estou pronto, digite um comando". E também diz onde você está:

- `PS` quer dizer que você está no **PowerShell**.
- `C:\Users\ana` é a **pasta em que você está agora**: sua pasta pessoal.
- No macOS e no Linux, `~` é um apelido para a sua **pasta pessoal** (como `/Users/ana` ou `/home/ana`).

Você digita um comando depois do prompt e aperta **Enter** para executar. Nada acontece até você apertar Enter.

> Se o seu Windows está em português, as mensagens do PowerShell aparecem em português, como nos exemplos abaixo. Se estiver em inglês, aparecem em inglês. Os comandos são os mesmos.

### `pwd`: onde eu estou?

`pwd` vem do inglês **print working directory** ("mostrar o diretório de trabalho"). "Diretório" é outro nome para pasta, e o **diretório de trabalho** é a pasta em que você está.

```powershell
PS C:\Users\ana> pwd

Path
----
C:\Users\ana
```

No macOS e no Linux:

```bash
$ pwd
/Users/ana
```

### `ls`: o que tem aqui?

`ls` vem de **list** ("listar"). Mostra os arquivos e as pastas da pasta atual.

```powershell
PS C:\Users\ana> ls

    Diretório: C:\Users\ana

Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
d----          08/11/2026    10:12                Desktop
d----          08/11/2026    10:12                Documents
d----          08/11/2026    10:15                Projetos
```

Um `d` na coluna `Mode` quer dizer que é um **diretório** (uma pasta). No macOS e no Linux a saída é mais curta, e as pastas costumam aparecer em outra cor:

```bash
$ ls
Desktop    Documents    Projetos
```

### `cd`: ir para algum lugar

`cd` vem de **change directory** ("mudar de diretório"). Você escreve `cd` seguido do nome da pasta em que quer entrar.

```powershell
PS C:\Users\ana> cd Projetos
PS C:\Users\ana\Projetos>
```

Olhe o prompt: ele mudou. Agora você está dentro de `Projetos`. O nome depois do `cd` é um **caminho relativo**: começa de onde você está (você viu isso na aula anterior).

Um bom hábito: **rode `ls` antes do `cd`**, para ver o nome exato das pastas em que dá para entrar.

### `cd ..` e `cd .`: subir um nível, e "aqui mesmo"

Dois nomes especiais existem em toda pasta:

- `..` (dois pontos) quer dizer **a pasta acima desta**, a pasta "mãe".
- `.` (um ponto) quer dizer **esta pasta, aqui mesmo**.

```powershell
PS C:\Users\ana\Projetos> cd ..
PS C:\Users\ana>
```

`cd .` quer dizer "vá para a pasta em que eu já estou", então nada muda. Parece inútil agora, mas o `.` aparece bastante depois, por exemplo em `code .` ("abra o editor aqui").

Dá também para passar por várias pastas de uma vez:

```powershell
PS C:\Users\ana> cd Projetos\curso-python
PS C:\Users\ana\Projetos\curso-python> cd ..\..
PS C:\Users\ana>
```

E `cd ~` leva você direto para a pasta pessoal, de qualquer lugar, no PowerShell, no macOS e no Linux.

### `mkdir`: criar uma pasta

`mkdir` vem de **make directory** ("criar diretório"). Cria uma pasta nova dentro da pasta em que você está.

```powershell
PS C:\Users\ana\Projetos> mkdir anotacoes-do-atelie
PS C:\Users\ana\Projetos> cd anotacoes-do-atelie
PS C:\Users\ana\Projetos\anotacoes-do-atelie>
```

O PowerShell também mostra uma tabelinha descrevendo a pasta nova. No macOS e no Linux, o `mkdir` não mostra nada quando dá certo. Nos dois casos, nenhuma mensagem de erro quer dizer que funcionou.

### Tab: deixe o terminal digitar por você

Digite as primeiras letras do nome de uma pasta e aperte **Tab**. O terminal completa o nome para você.

```powershell
PS C:\Users\ana> cd Pro      ← aperte Tab aqui
PS C:\Users\ana> cd .\Projetos\
```

Isso economiza tempo e, mais importante, evita erros de digitação. Se nada acontecer, ou não existe nada com esse começo, ou existem várias opções (por exemplo `Pictures` e `Projetos` começam com `P`). Digite mais uma letra e aperte Tab de novo.

### Limpando a tela e vendo os comandos anteriores

- **Ctrl + L** ou o comando `clear` limpa a tela. Nada é apagado, o texto antigo só sai de vista.
- `history` lista os comandos que você digitou antes.
- A **seta para cima** traz de volta o comando anterior, para você não ter que digitar de novo.

### `echo` e `cat`: mostrar texto

`echo` mostra um texto no terminal:

```powershell
PS C:\Users\ana> echo "Olá"
Olá
```

`cat` mostra o conteúdo de um arquivo de texto. No PowerShell, `cat` também funciona (o nome oficial dele é `Get-Content`):

```powershell
PS C:\Users\ana\Projetos> cat esmaltes.txt
verde celadon
azul cobalto
âmbar mel
```

### Uma prévia: rodando programas

Em breve você vai rodar programas Python pelo terminal, digitando `python` seguido do nome de um arquivo. Para isso, o terminal precisa encontrar o Python, e você precisa estar na pasta onde o arquivo está. Você instala o Python na próxima aula e roda seu primeiro programa na aula 4.

## Erros comuns

### Procurar um arquivo na pasta errada

```powershell
PS C:\Users\ana> cat esmaltes.txt
Get-Content : Não é possível localizar o caminho 'C:\Users\ana\esmaltes.txt' porque ele não existe.
```

**Por quê:** você está em `C:\Users\ana`, mas o arquivo está em `C:\Users\ana\Projetos`. O terminal procura o arquivo na pasta em que você está.

**Como resolver:** vá antes para a pasta certa.

```powershell
PS C:\Users\ana> cd Projetos
PS C:\Users\ana\Projetos> cat esmaltes.txt
verde celadon
azul cobalto
âmbar mel
```

### Digitar o nome da pasta errado

```powershell
PS C:\Users\ana> cd projteos
cd : Não é possível localizar o caminho 'C:\Users\ana\projteos' porque ele não existe.
```

**Por quê:** erro de digitação. O terminal não adivinha o que você quis dizer.

**Como resolver:** rode `ls` para ver o nome exato e use o **Tab** para completar.

### Nomes de pasta com espaço

```powershell
PS C:\Users\ana> cd Meus Projetos
Set-Location : Não é possível encontrar um parâmetro posicional que aceite o argumento 'Projetos'.
```

**Por quê:** o terminal usa espaços para separar as partes de um comando. Ele acha que `Meus` é a pasta e que `Projetos` é alguma coisa a mais.

**Como resolver:** coloque o nome entre aspas, `cd "Meus Projetos"`. Melhor ainda: nunca use espaços em nomes de pastas (veja [Arquivos e pastas](01-arquivos-e-pastas.md)).

### Esquecer o Enter, ou digitar na janela errada

Você digita um comando e nada acontece.

**Por quê:** o comando só roda depois do Enter. Ou a janela do terminal não estava selecionada, e o que você digitou foi para outra janela.

**Como resolver:** clique dentro da janela do terminal, digite e aperte Enter.

## Exercícios

### Preveja o resultado

#### Exercício 1: Onde eu estou?

Você abre o terminal e vê `PS C:\Users\ana>`. Depois roda:

```powershell
cd Projetos
cd curso-python
cd ..
pwd
```

O que o `pwd` mostra?

<details>
<summary>Ver resposta</summary>

```text
C:\Users\ana\Projetos
```

Você entrou em `Projetos`, depois em `curso-python`, e o `cd ..` levou você um nível acima, de volta para `Projetos`.

</details>

#### Exercício 2: Sobe, sobe, sobe

Você está em `C:\Users\ana\Projetos\curso-python\semana1`. Roda `cd ..\..`. Onde você está agora?

<details>
<summary>Ver resposta</summary>

```text
C:\Users\ana\Projetos
```

Cada `..` sobe um nível: de `semana1` para `curso-python`, depois de `curso-python` para `Projetos`.

</details>

#### Exercício 3: O ponto

Você está em `C:\Users\ana\Projetos`. Roda `cd .` e depois `pwd`. O que aparece?

<details>
<summary>Ver resposta</summary>

```text
C:\Users\ana\Projetos
```

`.` quer dizer "esta pasta". Ir para a pasta em que você já está não muda nada.

</details>

### Conserte o erro

#### Exercício 4: O arquivo que "não existe"

O arquivo `notas.txt` está em `C:\Users\ana\Projetos`. Você digita isto e recebe um erro:

```powershell
PS C:\Users\ana> cat notas.txt
Get-Content : Não é possível localizar o caminho 'C:\Users\ana\notas.txt' porque ele não existe.
```

Quais comandos resolvem?

<details>
<summary>Ver resposta</summary>

```powershell
cd Projetos
cat notas.txt
```

O terminal procura o arquivo na pasta atual. Primeiro vá para a pasta onde o arquivo está.

</details>

#### Exercício 5: Duas palavras

Você criou uma pasta chamada `curso python` e isto falha:

```powershell
cd curso python
```

Dê dois jeitos de resolver.

<details>
<summary>Ver resposta</summary>

1. Use aspas: `cd "curso python"`
2. Melhor: renomeie a pasta para `curso-python` (sem espaço) e rode `cd curso-python`.

A segunda opção acaba com o problema para sempre.

</details>

### Escreva você

#### Exercício 6: Monte uma pequena árvore

Começando na sua pasta pessoal, usando só o terminal:

1. Entre em `Projetos`.
2. Crie uma pasta `pratica` e entre nela.
3. Crie duas pastas dentro dela: `barro` e `esmalte`.
4. Liste o que tem dentro de `pratica`.
5. Volte para a sua pasta pessoal.

<details>
<summary>Ver resposta</summary>

```powershell
cd Projetos
mkdir pratica
cd pratica
mkdir barro
mkdir esmalte
ls
cd ~
```

O `ls` deve mostrar as duas pastas, `barro` e `esmalte`. No lugar de `cd ~`, `cd ..\..` também funciona aqui (`cd ../..` no macOS e no Linux).

</details>

#### Exercício 7: Pratique no seu computador

Abra um terminal e, sem olhar esta página:

1. Descubra em que pasta você está.
2. Entre na pasta `Documents` usando Tab para completar o nome.
3. Volte.
4. Limpe a tela.
5. Mostre os comandos que você acabou de digitar.

<details>
<summary>Ver resposta</summary>

```powershell
pwd
cd Doc        # aperte Tab, vira cd .\Documents\
cd ..
clear         # ou Ctrl + L
history
```

Se algum passo não funcionou, leia a mensagem de erro: ela quase sempre diz exatamente o que está errado (um erro de digitação, uma pasta que não existe).

</details>

## Revisão

#### Revisão 1: Absoluto ou relativo?

Em `cd Projetos\curso-python`, o `Projetos\curso-python` é um caminho absoluto ou relativo?

<details>
<summary>Ver resposta</summary>

Relativo. Ele não começa do topo (`C:\` ou `/`), começa da pasta em que você está. Veja [Arquivos e pastas](01-arquivos-e-pastas.md).

</details>

#### Revisão 2: Extensão escondida

No Explorador de Arquivos você vê um arquivo chamado `notas`. No terminal, o `ls` mostra `notas.txt`. Por que a diferença?

<details>
<summary>Ver resposta</summary>

O Explorador de Arquivos está escondendo as extensões. O terminal sempre mostra o nome completo. Ligue as **Extensões de nomes de arquivos** para os dois mostrarem a mesma coisa.

</details>

## Resumo

- O terminal executa **comandos de texto**. O prompt mostra **em que pasta você está**.
- `pwd` mostra onde você está, `ls` mostra o que tem aqui, `cd pasta` entra numa pasta, `cd ..` sobe um nível, `cd ~` vai para a pasta pessoal.
- `mkdir nome` cria uma pasta. `cat arquivo` mostra um arquivo de texto.
- **Tab** completa nomes. **Seta para cima** repete comandos. **Ctrl + L** limpa a tela.
- Arquivos e pastas são procurados **a partir da pasta em que você está**.

## Se você travar

- **"Não é possível localizar o caminho ... porque ele não existe":** erro de digitação, ou você está numa pasta diferente da que imagina. Rode `pwd`, depois `ls`, e use o Tab.
- **"Não é possível encontrar um parâmetro posicional":** tem um espaço em algum nome. Use aspas, ou renomeie sem espaços.
- **No macOS, o `ls` não mostra nada:** a pasta está vazia. Isso não é erro.
- Para um método geral, veja [Quando você travar](06-quando-voce-travar.md).

## Checkpoint

Você está pronto para a próxima aula se consegue:

- [ ] Abrir um terminal e dizer em que pasta você está.
- [ ] Ir da sua pasta pessoal até `Projetos` e voltar, usando o Tab.
- [ ] Criar uma pasta nova pelo terminal e vê-la com o `ls`.

<!-- nav:start -->

---

[← Anterior: Arquivos e pastas](01-arquivos-e-pastas.md) · [Índice](../README.md) · [Próxima: Instalando o Python e um editor →](03-instalando-python-e-um-editor.md)

<!-- nav:end -->
