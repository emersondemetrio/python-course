# Markdown

> **Em uma frase:** Markdown é um jeito de escrever texto simples com alguns símbolos (como `#` e `*`) que viram títulos, listas, links e código bem formatados na hora de mostrar.

**Tempo:** cerca de 40 minutos · **Você precisa de:** [GitHub](02-github.md) · **Ao final você vai saber:** escrever arquivos README e anotações com títulos, listas, links, código e tabelas

## Por que importa

Todo projeto no GitHub tem um `README.md`, e o `.md` quer dizer Markdown. Este curso é escrito em Markdown. Muitos apps de notas, ferramentas de chat e sites de documentação também usam. E é o formato perfeito para as suas anotações de estudo: você escreve rápido, em texto simples, e mesmo assim fica tudo organizado.

## Analogia

Pense nas marcações que alguém faz ao revisar um rascunho: sublinhe isto, transforme isto em título, coloque isto em lista. Ou nos códigos curtos que um ceramista risca embaixo de uma peça de teste para que, meses depois, qualquer pessoa saiba a argila e o esmalte só de olhar. O Markdown é a mesma ideia. Você escreve o texto com marcações pequenas, e a tela (o GitHub, a pré-visualização do editor) aplica a formatação para você. O arquivo continua legível mesmo sem formatação.

## A ideia, passo a passo

Crie um arquivo chamado `treino.md` numa pasta de treino e abra no editor. No Cursor (e no VS Code), aperte `Ctrl+Shift+V` (no macOS, `Cmd+Shift+V`) para abrir a **pré-visualização**, ou clique com o botão direito na aba do arquivo e escolha "Open Preview". Deixe a pré-visualização aberta ao lado enquanto testa cada exemplo.

### Títulos

Comece uma linha com `#` e um espaço. Mais `#` quer dizer um título menor:

```markdown
# Título principal
## Seção
### Subseção
```

Use um título com um `#` só no topo do arquivo, e `##` para as seções. Não esqueça o espaço: `#Título` não vira título na maioria dos lugares.

### Parágrafos e quebras de linha

Texto escrito em linhas seguidas vira **um** parágrafo só. Para começar um parágrafo novo, deixe uma **linha em branco**:

```markdown
Este é o primeiro parágrafo.
Esta linha se junta ao primeiro parágrafo.

Este é um segundo parágrafo.
```

### Destaques

```markdown
*itálico* ou _itálico_
**negrito**
`código no meio de uma frase`
~~riscado~~
```

Use crases (`` ` ``) para tudo que for código, comando ou nome de arquivo: "rode `git status`", "abra o `notas.py`".

### Listas

Listas com marcadores usam `-` (ou `*`). Listas numeradas usam `1.`, `2.`, e assim por diante. Indente com espaços para fazer uma sublista:

```markdown
- leite
- ovos
  - 6 para o bolo
  - 6 para o café da manhã
- pão

1. Abra o terminal
2. Vá para a pasta do projeto
3. Rode o programa
```

Uma **lista de tarefas** (com caixinhas) funciona no GitHub:

```markdown
- [x] Instalar o Python
- [ ] Terminar o módulo 05
```

### Links e imagens

```markdown
[Site do Python](https://www.python.org)
[Próxima aula](02-github.md)
![Uma tigela de cerâmica](imagens/tigela.png)
```

- Um link é `[texto que aparece](endereço)`. O endereço pode ser um site ou outro arquivo do mesmo repositório.
- Uma imagem é igual, com um `!` na frente. O texto entre colchetes descreve a imagem para quem não consegue vê-la.

### Blocos de código

Para várias linhas de código, coloque três crases numa linha antes e depois. Escreva o nome da linguagem logo depois das crases de abertura para ganhar cores:

````markdown
```python
nome = "Ana"
print(f"Olá, {nome}!")
```

```powershell
python notas.py
```
````

Sem o nome da linguagem também funciona, mas sem cores.

### Tabelas

```markdown
| Comando      | O que faz                   |
|--------------|-----------------------------|
| `git status` | Mostra a situação           |
| `git add .`  | Coloca as mudanças na caixa |
```

A primeira linha é o cabeçalho, a segunda (com tracinhos) separa o cabeçalho, e cada linha seguinte é uma linha da tabela. As colunas não precisam estar perfeitamente alinhadas no texto; na tela elas aparecem alinhadas.

### Seções escondidas com `<details>`

Este curso esconde as respostas dos exercícios para você tentar primeiro. Isso é feito com duas tags de HTML que o GitHub entende dentro do Markdown:

````markdown
<details>
<summary>Ver resposta</summary>

A resposta vai aqui. Ela pode ter **negrito**, listas e código:

```python
print("olá")
```

</details>
````

- O `<summary>` é o texto em que você clica.
- **Deixe uma linha em branco** depois de `</summary>` e antes de `</details>`. Sem elas, o Markdown de dentro aparece como símbolos crus no GitHub.

Isso também é ótimo para as suas anotações: escreva uma pergunta e esconda a resposta embaixo dela, para se testar depois.

### Pré-visualizar e fazer o commit

Escreva, confira a pré-visualização, salve. Arquivos Markdown entram em commits e pushes como qualquer outro arquivo. No GitHub, qualquer arquivo `.md` aparece formatado quando você clica nele, e o `README.md` aparece na página principal do repositório.

## Erros comuns

### Sem espaço depois do `#`

```markdown
#Notas
```

Aparece como texto simples, `#Notas`. **Correção:** `# Notas`.

### Lista grudada num parágrafo

```markdown
Minha lista de compras:
- leite
- ovos
```

Alguns lugares mostram certinho, outros juntam tudo no parágrafo. **Correção:** deixe uma linha em branco antes da lista.

### Bloco de código que nunca fecha

Se você esquecer as três crases de fechamento, **tudo** o que vem depois vira código. **Correção:** toda abertura com ```` ``` ```` precisa de um fechamento com ```` ``` ```` numa linha própria.

### `<details>` sem linhas em branco

````markdown
<details><summary>Ver resposta</summary>**negrito** e `código` aqui</details>
````

No GitHub, você vai ver os `**` e as crases crus. **Correção:** acrescente uma linha em branco depois de `</summary>` e antes de `</details>`.

## Exercícios

Escreva cada resposta no seu `treino.md` e confira na pré-visualização.

### Preveja a saída

#### Exercício 1: Como vai aparecer?

Descreva como isto aparece na tela:

```markdown
## Tarefas

Comprar **café** e `rodar notas.py`.

1. Lavar
2. Secar
```

<details>
<summary>Ver resposta</summary>

Um título de seção "Tarefas". Depois, um parágrafo em que "café" está em negrito e "rodar notas.py" aparece com letra de código. Depois, uma lista numerada com "Lavar" e "Secar".

</details>

### Conserte o erro

#### Exercício 2: Três problemas

Este texto tem três problemas de formatação. Encontre e conserte.

````markdown
#Minhas Receitas
Ingredientes:
- farinha
- açúcar
```python
print("assar")
````

<details>
<summary>Ver resposta</summary>

````markdown
# Minhas Receitas

Ingredientes:

- farinha
- açúcar

```python
print("assar")
```
````

1. Faltava o espaço depois do `#`.
2. Faltava a linha em branco antes da lista (e depois do título).
3. O bloco de código nunca foi fechado.

</details>

### Escreva você

#### Exercício 3: As suas anotações dos módulos

Crie o arquivo `anotacoes/python.md` (ou acrescente nele, se você já tem um) com:

- um título com `#`
- uma seção `##` para cada módulo que você já estudou
- em cada seção, uma lista com 3 coisas que você aprendeu
- pelo menos um bloco de código com um pequeno exemplo em Python

<details>
<summary>Ver resposta</summary>

````markdown
# Minhas anotações de Python

## Módulo 04: Arquivos

- `with open(nome, "a", encoding="utf-8") as arquivo:` abre um arquivo e fecha sozinho
- `"w"` apaga, `"a"` escreve no final
- `arquivo.read().splitlines()` dá uma lista de linhas

```python
with open("notas.txt", "a", encoding="utf-8") as arquivo:
    arquivo.write("comprar café\n")
```

## Módulo 05: Git e GitHub

- `git add .` e depois `git commit -m "mensagem"`
- `git push` envia os commits para o GitHub
- `git status` na dúvida
````

</details>

#### Exercício 4: Uma tabela de consulta do Git

Escreva uma tabela com duas colunas, "Comando" e "O que faz", com pelo menos cinco comandos do Git deste módulo.

<details>
<summary>Ver resposta</summary>

```markdown
| Comando                  | O que faz                                      |
|--------------------------|------------------------------------------------|
| `git init`               | Inicia um repositório nesta pasta              |
| `git status`             | Mostra o que mudou e o que está preparado      |
| `git add .`              | Coloca todas as mudanças na área de preparação |
| `git commit -m "msg"`    | Salva um commit com uma mensagem               |
| `git log --oneline`      | Lista os commits, um por linha                 |
| `git push`               | Envia os commits para o GitHub                 |
```

</details>

#### Exercício 5: Um teste para você mesmo com `<details>`

Escreva uma pergunta sobre arquivos com a resposta escondida dentro de um bloco `<details>`. Envie para o GitHub e confira que a resposta abre quando você clica.

<details>
<summary>Ver resposta</summary>

````markdown
**Pergunta:** Qual modo acrescenta num arquivo sem apagar o que já existe?

<details>
<summary>Resposta</summary>

O modo `"a"` (append, acrescentar).

</details>
````

</details>

## Revisão

#### Revisão 1: mensagens de commit ([Git básico](01-git-basico.md))

Você acabou de acrescentar uma seção "Como rodar" no seu README. Escreva uma boa mensagem de commit para isso.

<details>
<summary>Ver resposta</summary>

Algo como `Adiciona a seção de como rodar ao README`. Começa com um verbo e diz o que o commit faz.

</details>

#### Revisão 2: textos (módulo 01)

O que isto mostra?

```python
titulo = "notas"
print("# " + titulo.upper())
print(f"Total: {len(titulo)} letras")
```

<details>
<summary>Ver resposta</summary>

Saída:

```text
# NOTAS
Total: 5 letras
```

O `.upper()` devolve o texto em maiúsculas, e o `len` conta os caracteres.

</details>

## Resumo

- `#`, `##`, `###` fazem títulos; deixe uma linha em branco entre parágrafos e antes de listas.
- `**negrito**`, `*itálico*`, `` `código` ``; `[texto](link)` e `![descrição](imagem.png)`.
- Blocos de código usam três crases com o nome da linguagem, e precisam ser fechados.
- Tabelas usam `|` e uma linha de tracinhos embaixo do cabeçalho.
- `<details>` e `<summary>` escondem conteúdo; deixe linhas em branco dentro deles para o Markdown continuar funcionando.

## Se você travar

- **A formatação aparece como símbolos crus**: confira se tem espaço depois do `#`, linha em branco antes das listas e linhas em branco dentro do `<details>`.
- **Tudo depois de certo ponto virou código**: um bloco de código foi aberto com três crases e nunca foi fechado.
- **Você não encontra a pré-visualização**: no Cursor ou no VS Code, aperte `Ctrl+Shift+V` com o arquivo `.md` aberto (no macOS, `Cmd+Shift+V`).
- Ainda sem saída? Siga os passos de [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Você pode seguir para o próximo módulo se consegue, sem olhar:

- [ ] Escrever um README com um título, um parágrafo, uma lista e um link
- [ ] Escrever um bloco de código Python que aparece colorido no GitHub
- [ ] Esconder uma resposta dentro de um `<details>` de um jeito que o texto formatado continue aparecendo

<!-- nav:start -->

---

[← Anterior: GitHub](02-github.md) · [Índice](../README.md) · [Próxima: 06 · Estruturas de dados →](../06-estruturas-de-dados/README.md)

<!-- nav:end -->
