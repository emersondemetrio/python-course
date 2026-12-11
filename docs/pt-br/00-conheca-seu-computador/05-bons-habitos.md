# Bons hábitos

> **Em uma frase:** programar não é só escrever código, é também ter pequenos hábitos (onde os arquivos ficam, como se organizam, como você anota) que deixam o seu trabalho fácil de achar, rodar e lembrar.

**Tempo:** cerca de 30 minutos · **Você precisa de:** [Seu primeiro programa](04-seu-primeiro-programa.md) · **Ao final você vai saber:** organizar os arquivos do curso, abrir o editor pelo terminal e fazer anotações em Markdown

## Por que importa

A maior parte da frustração de quem aprende sozinho não vem do Python. Vem de "onde eu salvei aquele arquivo?", "por que o terminal não acha minha pasta?", "o que foi que eu aprendi semana passada?". Umas poucas regras simples, decididas uma vez só, fazem esses problemas sumirem.

## Analogia

Pense num ateliê bem cuidado. As ferramentas ficam sempre penduradas no mesmo lugar. Os potes de esmalte têm etiqueta. Você nunca para para pensar "onde eu guardo o pincel?", porque essa resposta foi decidida há muito tempo.

Essa é a ideia de **convenção acima de configuração** (em inglês, *convention over configuration*): em vez de tomar uma decisão nova toda vez, você segue uma regra combinada. Menos decisões, mais energia para o trabalho de verdade.

## A ideia, passo a passo

### Uma casa para todos os seus projetos

Em [Arquivos e pastas](01-arquivos-e-pastas.md) você criou uma pasta `Projetos` na sua pasta pessoal. Aqui está a regra que vem junto: **todo arquivo do curso e todo projeto vão dentro de `Projetos`. Sempre.**

```text
C:\Users\ana\Projetos        (Windows)
/Users/ana/Projetos          (macOS)
```

A primeira coisa que você faz em toda sessão de estudo é abrir `Projetos` (no editor, ou com `cd Projetos` no terminal).

### Convenção acima de configuração

Você acabou de seguir uma convenção: "projetos moram em `Projetos`". Não existe motivo técnico para esse nome específico. O valor está em **fazer sempre a mesma coisa**, para nunca precisar decidir nem lembrar.

Quem programa usa convenções em tudo: arquivos Python terminam em `.py`, o arquivo principal de documentação de um projeto se chama `README.md`, as pastas com testes se chamam `tests`. Quando todo mundo segue as mesmas convenções, qualquer pessoa abre um projeto e se acha.

### Organizando as pastas

Dentro de `Projetos`, dê a cada assunto ou projeto a sua própria pasta e, dentro de um curso, uma pasta por módulo:

```text
Projetos/
├── curso-python/
│   ├── 00-conheca-seu-computador/
│   │   ├── ola.py
│   │   └── sobre_mim.py
│   ├── 01-primeiros-passos/
│   │   └── tipos_de_dados.py
│   └── anotacoes/
│       ├── terminal.md
│       └── python.md
└── atelie-de-ceramica/
```

Lembre das regras de nomes da aula 1: sem espaços, sem acentos, em minúsculas. Em arquivos Python, use `_` entre as palavras (`sobre_mim.py`), porque mais adiante, no módulo 07, você vai querer usar um arquivo Python dentro de outro, e isso só funciona com nomes assim.

### Abrindo o editor pelo terminal

Você já conhece o **File → Open Folder**. Existe um jeito mais rápido, pelo terminal:

```powershell
PS C:\Users\ana> cd Projetos\curso-python
PS C:\Users\ana\Projetos\curso-python> code .
```

Lembre: `.` quer dizer "esta pasta". Então `code .` quer dizer "abra o editor aqui". No Cursor, o comando é `cursor .`. (Se o comando não for reconhecido, veja o passo 3 de [Instalando o Python e um editor](03-instalando-python-e-um-editor.md).)

Atalhos úteis no editor (Cmd no lugar de Ctrl no macOS):

- **Ctrl + B** mostra ou esconde o painel lateral com os arquivos.
- **Ctrl + S** salva o arquivo atual.
- **Ctrl + '** abre o terminal embutido.
- **Ctrl + P** acha um arquivo digitando parte do nome.

### Anotações em Markdown

Estudando sozinho, as suas anotações são a voz do professor quando você volta uma semana depois. Escreva **com as suas palavras**: explicar uma coisa é o melhor teste de que você entendeu.

**Markdown** é um jeito simples de formatar texto usando caracteres comuns. Os arquivos terminam em `.md`. Este curso inteiro é escrito em Markdown.

```markdown
# Título grande

## Título menor

Texto normal. **Texto em negrito.**

- Um item de lista
- Outro item de lista

Código no meio de uma frase: `print("oi")`
```

Para um bloco de código, coloque três crases antes e depois, com o nome da linguagem:

````markdown
```python
print("Olá")
```
````

No VS Code e no Cursor, aperte **Ctrl + Shift + V** para abrir a **pré-visualização** (*preview*) e ver o resultado formatado.

Uma pasta `anotacoes` com um arquivo por assunto funciona bem. Depois de cada aula, acrescente três ou quatro linhas: o que você aprendeu, um exemplo e o que confundiu você.

### Git e GitHub, em duas frases

- O **Git** é uma ferramenta que guarda o histórico do seu projeto, como pontos de salvamento para onde você pode voltar a qualquer momento.
- O **GitHub** é um site onde você guarda esse histórico na internet, para ficar seguro e para compartilhar.

Você vai aprender os dois direitinho no [módulo 05](../05-git-e-github/README.md). Se quiser, já crie uma conta gratuita em [github.com](https://github.com/).

## Erros comuns

### Salvar arquivos em qualquer lugar

Você salva o `ola.py` na Área de Trabalho num dia, em Downloads no outro, em Documentos na semana seguinte. Depois o terminal "não acha" os seus arquivos.

**Como resolver:** tudo vai em `Projetos`. Se você já tem arquivos espalhados, mova agora.

### Espaços nos nomes

```powershell
PS C:\Users\ana\Projetos> python meu programa.py
python: can't open file 'C:\\Users\\ana\\Projetos\\meu': [Errno 2] No such file or directory
```

**Por quê:** o terminal partiu `meu programa.py` em duas partes, e o Python tentou abrir um arquivo chamado `meu`.

**Como resolver:** renomeie o arquivo para `meu_programa.py`.

### Anotações que copiam a aula

Você copia parágrafos inteiros da aula para as anotações. Uma semana depois, eles não dizem nada para você.

**Como resolver:** feche a aula e escreva de memória, com as suas palavras. Depois confira na aula e corrija o que errou.

## Exercícios

### Preveja o resultado

#### Exercício 1: O que o `code .` abre?

Você está em `C:\Users\ana\Projetos\curso-python\01-primeiros-passos` e digita `code .`. Qual pasta abre no editor?

<details>
<summary>Ver resposta</summary>

```text
C:\Users\ana\Projetos\curso-python\01-primeiros-passos
```

O `.` sempre quer dizer "a pasta em que eu estou agora".

</details>

#### Exercício 2: Pré-visualização em Markdown

Como isto aparece na pré-visualização?

```markdown
# Esmaltes

- celadon
- **azul cobalto**
```

<details>
<summary>Ver resposta</summary>

Um título grande "Esmaltes", seguido de uma lista com dois itens: "celadon" em texto normal e "azul cobalto" em **negrito**.

</details>

### Conserte o erro

#### Exercício 3: A pasta bagunçada

Sua pasta `Projetos` está assim. Reorganize e renomeie para seguir as regras.

```text
Projetos/
├── Aula 1/
│   └── Olá Mundo.py
└── anotações python.md
```

<details>
<summary>Ver resposta</summary>

```text
Projetos/
└── curso-python/
    ├── 00-conheca-seu-computador/
    │   └── ola_mundo.py
    └── anotacoes/
        └── python.md
```

Sem espaços, sem acentos, em minúsculas, `_` nos nomes de arquivos Python, o curso ganhou a própria pasta e as anotações ganharam a delas.

</details>

### Escreva você

#### Exercício 4: Monte a pasta do curso

Usando só o terminal:

1. Vá para a sua pasta pessoal.
2. Entre em `Projetos`.
3. Crie uma pasta `curso-python` (se ainda não tiver) e entre nela.
4. Crie as pastas `00-conheca-seu-computador` e `anotacoes`.
5. Mova o `ola.py` e o `sobre_mim.py` para `00-conheca-seu-computador` (dá para arrastar no painel lateral do editor).
6. Abra o editor aqui.

<details>
<summary>Ver resposta</summary>

```powershell
cd ~
cd Projetos
mkdir curso-python
cd curso-python
mkdir 00-conheca-seu-computador
mkdir anotacoes
code .
```

Se o `mkdir curso-python` disser que a pasta já existe, tudo bem, é só continuar. Para mover arquivos no editor, arraste no painel Explorer até a pasta.

</details>

#### Exercício 5: Seu primeiro arquivo de anotações

Crie `anotacoes/terminal.md` com:

- um título `# Terminal`,
- uma lista dos comandos que você conhece, cada um com uma explicação curta com as suas palavras,
- um bloco de código mostrando como rodar um arquivo Python.

Abra a pré-visualização para conferir.

<details>
<summary>Ver resposta</summary>

````markdown
# Terminal

- `pwd`: mostra a pasta em que eu estou
- `ls`: lista o que tem dentro da pasta
- `cd pasta`: entra numa pasta
- `cd ..`: sobe uma pasta
- `mkdir nome`: cria uma pasta

## Rodando Python

```powershell
python ola.py
```
````

O seu vai ser diferente, e deve ser: a ideia é escrever com as **suas** palavras.

</details>

## Revisão

#### Revisão 1: Nome bom ou nome ruim?

Para cada nome, diga se segue as regras, e conserte os que não seguem.

```text
lista_de_compras.py
Minhas Receitas
café.py
2a tentativa.py
```

<details>
<summary>Ver resposta</summary>

| Nome | Ok? | Melhor |
|---|---|---|
| `lista_de_compras.py` | Sim | |
| `Minhas Receitas` | Não: espaço e maiúsculas | `receitas` |
| `café.py` | Não: acento | `cafe.py` |
| `2a tentativa.py` | Não: espaço e começa com número | `segunda_tentativa.py` |

Veja [Arquivos e pastas](01-arquivos-e-pastas.md).

</details>

#### Revisão 2: A bolinha branca

Você mudou o arquivo, rodou, e a versão antiga rodou. O que aconteceu?

<details>
<summary>Ver resposta</summary>

Você não salvou. A bolinha branca na aba do editor quer dizer mudanças não salvas. Aperte Ctrl + S e rode de novo (veja [Seu primeiro programa](04-seu-primeiro-programa.md)).

</details>

## Resumo

- Todos os projetos moram numa **única** pasta `Projetos`. Isso é **convenção acima de configuração**: decida uma vez, nunca mais pense nisso.
- Cada curso ou projeto tem a sua pasta, e cada módulo tem uma pasta dentro dela.
- Abra o editor numa **pasta** com `code .` ou `cursor .`.
- Faça anotações em **Markdown** (`.md`), **com as suas palavras**: `#` para títulos, `-` para listas, crases para código. Pré-visualize com Ctrl + Shift + V.
- O **Git** guarda o histórico do projeto, o **GitHub** guarda na internet. Chega no módulo 05.

## Se você travar

- **`code .` ou `cursor .` "não é reconhecido":** o comando do editor não está no PATH. Reinstale com **Add to PATH** marcado (Windows), ou instale o comando de shell (macOS). Enquanto isso, use **File → Open Folder**.
- **A pré-visualização do Markdown não abre:** confira se o nome do arquivo termina em `.md` e se as extensões estão visíveis.
- Para um método geral, veja [Quando você travar](06-quando-voce-travar.md).

## Checkpoint

Você está pronto para a próxima aula se consegue:

- [ ] Dizer onde mora cada arquivo deste curso, sem procurar.
- [ ] Abrir a pasta do curso no editor pelo terminal.
- [ ] Escrever uma anotação em Markdown com título, lista e bloco de código, e vê-la na pré-visualização.

<!-- nav:start -->

---

[← Anterior: Seu primeiro programa](04-seu-primeiro-programa.md) · [Índice](../README.md) · [Próxima: Quando você travar →](06-quando-voce-travar.md)

<!-- nav:end -->
