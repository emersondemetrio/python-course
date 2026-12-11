# Arquivos e pastas

> **Em uma frase:** tudo no computador é arquivo, os arquivos ficam dentro de pastas, e cada arquivo e cada pasta têm um endereço chamado caminho.

**Tempo:** cerca de 30 minutos · **Você precisa de:** nada, esta é a primeira aula · **Ao final você vai saber:** ver as extensões dos arquivos, ler um caminho, criar uma pasta `Projetos` e dar nomes que nunca atrapalham os programas

## Por que importa

Quando você programa, você cria arquivos, abre arquivos e diz aos programas onde os arquivos estão. Se você não tem certeza de onde um arquivo está ou de como ele realmente se chama, todo o resto vira confusão: o terminal "não acha", o Python "não consegue abrir". Dez minutos entendendo arquivos e pastas economizam horas depois.

## Analogia

Pense num arquivo de aço, desses de escritório. Cada **gaveta** é uma pasta. Dentro da gaveta tem folhas de papel (arquivos) e pastas menores, que podem ter pastas ainda menores dentro.

Para dizer a alguém onde está uma folha, você dá o caminho: "gaveta de cima, pasta azul, segunda folha". No computador, essas instruções se chamam **caminho**.

## A ideia, passo a passo

### O que é um arquivo?

Um **arquivo** é uma informação guardada no computador com um nome: uma foto, uma música, um documento, um programa. Todo arquivo tem um **nome**, e quase todo nome de arquivo termina com uma **extensão**:

```text
ferias.jpg         uma foto
orcamento.xlsx     uma planilha
anotacoes.txt      texto simples
ola.py             um programa em Python
```

A **extensão** é a parte depois do último ponto. Ela diz ao computador (e a você) que tipo de arquivo é aquele e qual programa deve abri-lo. Um arquivo chamado `ola.py` e outro chamado `ola.txt` podem ter exatamente o mesmo texto dentro, mas o computador trata os dois de forma diferente por causa da extensão.

### Mostre as extensões (importante)

Por padrão, o Windows **esconde** as extensões. Você vê `ola` quando o arquivo na verdade é `ola.py` ou, pior, vê `ola.py` quando o arquivo na verdade é `ola.py.txt`. Esse último caso é uma armadilha clássica de quem está começando: um arquivo Python salvo sem querer como arquivo de texto.

Ligue as extensões uma vez e deixe sempre ligadas:

- **Windows 11:** abra o Explorador de Arquivos (o ícone de pasta na barra de tarefas, ou tecla Windows + E). Clique em **Exibir** no topo, depois em **Mostrar**, e marque **Extensões de nomes de arquivos**.
- **Windows 10:** abra o Explorador de Arquivos, clique na guia **Exibir** e marque **Extensões de nomes de arquivos**.
- **macOS:** abra o Finder, clique em **Finder** na barra de menus, depois em **Ajustes** (ou **Preferências**), vá em **Avançado** e marque **Mostrar todas as extensões de nomes de arquivos**.

Depois disso, olhe alguns arquivos da sua pasta Documentos. Agora você deve ver finais como `.pdf`, `.docx`, `.jpg`.

### O que é uma pasta?

Uma **pasta** (também chamada de **diretório**) é um recipiente para arquivos e outras pastas. Pastas dentro de pastas formam uma árvore:

```text
ana                      (sua pasta pessoal)
├── Desktop
├── Documents
│   └── receitas.docx
├── Downloads
└── Pictures
    └── queima-no-forno.jpg
```

Repare que, mesmo com o Windows em português, muitas pastas do sistema têm o nome real em inglês (`Desktop`, `Documents`, `Pictures`). O Explorador de Arquivos mostra "Área de Trabalho", "Documentos" e "Imagens", mas no terminal você vai ver os nomes em inglês. São as mesmas pastas.

### Sua pasta pessoal

Cada usuário do computador tem uma **pasta pessoal** (em inglês, *home*), com o nome do usuário. A Área de Trabalho, os Documentos e os Downloads ficam dentro dela.

```text
C:\Users\ana          (Windows)
/Users/ana            (macOS)
/home/ana             (Linux)
```

Neste curso, tudo o que você construir vai morar dentro da sua pasta pessoal.

### Caminhos: o endereço de um arquivo

Um **caminho** lista todas as pastas pelas quais você passa até chegar ao arquivo, desde o topo:

```text
C:\Users\ana\Documents\receitas.docx        (Windows)
/Users/ana/Documents/receitas.docx          (macOS)
```

Leia como instruções: comece no disco `C:`, entre em `Users`, depois em `ana`, depois em `Documents`, e lá está `receitas.docx`. O Windows separa as partes com barra invertida `\`. O macOS e o Linux, com barra normal `/`.

Para ver o caminho de um arquivo:

- **Windows:** no Explorador de Arquivos, clique na barra de endereço lá em cima. Ela vira o caminho completo da pasta. Ou clique com o botão direito num arquivo segurando Shift e escolha **Copiar como caminho**.
- **macOS:** no Finder, escolha **Visualizar → Mostrar Barra de Caminho**. O caminho aparece embaixo da janela.

### Caminhos absolutos e relativos

Os caminhos acima são **absolutos**: começam lá do topo, então funcionam de qualquer lugar.

Um caminho **relativo** começa de onde você está **agora**. Se você já está dentro de `C:\Users\ana\Documents`, o caminho relativo `receitas.docx` aponta para o mesmo arquivo. É como dizer "a segunda folha desta gaveta" para alguém que já está com a gaveta aberta.

Você vai usar caminhos relativos o tempo todo no terminal e no Python. Lembre: um caminho relativo só faz sentido se você sabe onde está.

### Crie sua pasta Projetos

Escolha **um** lugar para tudo o que você fizer neste curso. Crie uma pasta chamada `Projetos` dentro da sua pasta pessoal:

- **Windows:** abra o Explorador de Arquivos, clique no seu nome de usuário no painel da esquerda (ou vá até `C:\Users\seu-nome`), clique com o botão direito numa área vazia, escolha **Novo → Pasta** e dê o nome `Projetos`.
- **macOS:** abra o Finder, aperte Cmd + Shift + H para ir à sua pasta pessoal, depois **Arquivo → Nova Pasta**, e dê o nome `Projetos`.

A partir de agora, todo arquivo deste curso vai dentro de `Projetos`. Na aula 5 você vai ver por que essa única decisão evita tanta dor de cabeça.

### Nomes que nunca dão problema

Programas, terminais e o próprio Python podem tropeçar em caracteres incomuns nos nomes. Siga estas regras para tudo que tiver a ver com código:

- **Sem espaços.** Use `-` ou `_` no lugar: `curso-python`, `lista_de_compras.py`.
- **Sem acentos nem caracteres especiais:** nada de `ç`, `ã`, `é`, `!`, `?`, `&`.
- **Letras minúsculas** (com exceção de `Projetos`, que pode ficar assim).
- **Nomes que descrevem o conteúdo:** `lista_de_compras.py` diz o que tem dentro. `teste2_final_novo.py` não diz nada.

| Evite | Prefira |
|---|---|
| `Meus Projetos` | `Projetos` |
| `aula 1.py` | `aula_01.py` |
| `esmaltes & cores.txt` | `esmaltes.txt` |
| `final FINAL v2.py` | `lista_de_compras.py` |

### Atalhos que valem a pena aprender agora

Eles funcionam em quase todo lugar: no Explorador de Arquivos, no Finder, no editor e no navegador. No macOS, use Cmd no lugar de Ctrl.

| Atalho | O que faz |
|---|---|
| Ctrl + C | Copiar |
| Ctrl + V | Colar |
| Ctrl + X | Recortar |
| Ctrl + Z | Desfazer a última ação |
| Ctrl + S | Salvar |
| Ctrl + F | Procurar um texto |
| Alt + Tab (Cmd + Tab no macOS) | Alternar entre as janelas abertas |

O Ctrl + Z é o seu melhor amigo. Apagou algo sem querer? Ctrl + Z.

## Erros comuns

### O arquivo que, escondido, é `.txt`

Você salva um arquivo como `ola.py` no Bloco de Notas, mas o Windows grava `ola.py.txt`. Com as extensões escondidas, ele parece `ola.py`, e depois o Python diz que não encontra o arquivo.

**Por quê:** o Bloco de Notas acrescenta `.txt` se você não disser o contrário, e o Windows escondeu a extensão.

**Como resolver:** ligue as **Extensões de nomes de arquivos** (veja acima) e escreva código num editor de código (aula 3), não no Bloco de Notas.

### Salvar em qualquer lugar

Você salva um arquivo na Área de Trabalho, o próximo em Downloads, o outro em Documentos. Uma semana depois, não acha nenhum.

**Por quê:** não existe um único lugar para procurar.

**Como resolver:** tudo vai em `Projetos`. Se você já tem arquivos espalhados, mova agora.

### Confundir o nome do arquivo com o nome da pasta

Você tem uma pasta chamada `receitas` e um arquivo chamado `receitas.txt` dentro dela. São duas coisas diferentes com nomes parecidos.

**Como resolver:** olhe a extensão (agora visível) e o ícone. Pastas não têm extensão.

## Exercícios

### Preveja o resultado

#### Exercício 1: Que tipo de arquivo?

Que tipo de arquivo é cada um, olhando só a extensão?

```text
agenda-do-forno.xlsx
notas-de-esmalte.txt
atelie.jpg
saudacao.py
curso.md
```

<details>
<summary>Ver resposta</summary>

- `.xlsx`: uma planilha (Excel)
- `.txt`: texto simples
- `.jpg`: uma foto
- `.py`: um programa em Python
- `.md`: um arquivo de texto em Markdown (você vai escrever esses na aula 5)

</details>

#### Exercício 2: Leia o caminho

Olhe este caminho:

```text
C:\Users\ana\Projetos\curso-python\saudacao.py
```

1. Qual é o nome do arquivo?
2. Em qual pasta o arquivo está diretamente?
3. Qual é o nome do usuário?

<details>
<summary>Ver resposta</summary>

1. `saudacao.py`
2. `curso-python`
3. `ana` (a pasta dentro de `Users`)

</details>

#### Exercício 3: Caminho relativo

Você está dentro de `C:\Users\ana\Projetos`. Qual é o caminho relativo até o arquivo `C:\Users\ana\Projetos\curso-python\saudacao.py`?

<details>
<summary>Ver resposta</summary>

```text
curso-python\saudacao.py
```

No macOS ou Linux: `curso-python/saudacao.py`. Você já está em `Projetos`, então só descreve o resto do caminho.

</details>

### Conserte o erro

#### Exercício 4: Nomes ruins

Renomeie cada um para seguir as regras.

```text
Minha Lista.py
café & bolo.txt
aula 1
```

<details>
<summary>Ver resposta</summary>

```text
minha_lista.py
cafe_e_bolo.txt
aula-01
```

Sem espaços, sem acentos, sem `&`, tudo minúsculo. Em arquivos Python, prefira `_`. Em nomes de pastas, tanto `-` quanto `_` servem.

</details>

### Escreva você

#### Exercício 5: Monte sua pasta Projetos

1. Ligue as extensões de nomes de arquivos.
2. Crie a pasta `Projetos` na sua pasta pessoal.
3. Dentro dela, crie uma pasta `curso-python`.
4. Descubra o caminho completo de `curso-python` e anote.

<details>
<summary>Ver resposta</summary>

No Windows, o caminho vai ficar parecido com este (com o seu nome de usuário):

```text
C:\Users\ana\Projetos\curso-python
```

No macOS:

```text
/Users/ana/Projetos/curso-python
```

Se o seu caminho tem `OneDrive` no meio (por exemplo `C:\Users\ana\OneDrive\Projetos`), tudo bem. Isso quer dizer que o Windows está sincronizando essa pasta com a nuvem. Só lembre do caminho completo.

</details>

## Revisão

Esta é a primeira aula, então ainda não há o que revisar. Volte a esta aula sempre que um caminho confundir você.

## Resumo

- Um **arquivo** tem nome e **extensão** (`.py`, `.txt`, `.jpg`), que diz que tipo de arquivo ele é. Deixe as extensões **visíveis**.
- Uma **pasta** (diretório) guarda arquivos e outras pastas. Sua **pasta pessoal** guarda todas elas.
- Um **caminho** é o endereço de um arquivo. Caminhos **absolutos** começam do topo. Caminhos **relativos** começam de onde você está.
- Tudo deste curso vai numa **única** pasta `Projetos`.
- Nomes: **sem espaços, sem acentos, em minúsculas**, descrevendo o conteúdo.

## Se você travar

- **Não acha a opção "Extensões de nomes de arquivos":** sua versão do Windows pode chamar de outro jeito. Pesquise na internet "mostrar extensões de arquivos" mais a versão do Windows (10 ou 11).
- **Sua pasta pessoal aparece com `OneDrive`:** isso é normal em muitos computadores com Windows. Use o caminho exatamente como o Explorador de Arquivos mostra.
- **Não sabe se algo é arquivo ou pasta:** pastas não têm extensão, e dar dois cliques numa pasta mostra o conteúdo dela em vez de abrir um programa.
- Para um método geral, veja [Quando você travar](06-quando-voce-travar.md).

## Checkpoint

Você está pronto para a próxima aula se consegue:

- [ ] Ver a extensão de todos os arquivos de uma pasta.
- [ ] Dizer o caminho completo da sua pasta `Projetos`.
- [ ] Explicar em uma frase a diferença entre um caminho absoluto e um relativo.

<!-- nav:start -->

---

[← Anterior: 00 · Conheça seu computador](README.md) · [Índice](../README.md) · [Próxima: O terminal →](02-o-terminal.md)

<!-- nav:end -->
