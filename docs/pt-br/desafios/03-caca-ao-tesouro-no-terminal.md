# 03. Caça ao tesouro no terminal

Monte um pequeno conjunto de pastas e arquivos usando só o terminal, e depois ache o caminho entre eles.

**Você vai praticar:** `pwd`, `ls`, `cd`, `cd ..`, `mkdir`, `echo`, `cat`, `Tab`, `history`, `clear` / `Ctrl+L`

**Dificuldade:** ★☆☆

**Faça depois do:** [módulo 00 · Conheça seu computador](../00-conheca-seu-computador/README.md)

## A tarefa

Hoje não tem Python: tudo acontece no terminal (o PowerShell, no Windows). Não use o mouse nem o editor.

1. Vá até a sua pasta `Projetos`. Confira onde você está com `pwd`.
2. Crie uma pasta `desafios` (se ainda não tiver) e entre nela.
3. Dentro de `desafios`, crie uma pasta chamada `tesouro` e entre nela.
4. Dentro de `tesouro`, crie duas pastas: `cozinha` e `jardim`. Confira com `ls` que as duas estão lá.
5. Entre em `jardim` e crie um arquivo com uma pista:
   `echo "A chave fica embaixo do vaso azul" > pista.txt`
6. Volte um nível, entre em `cozinha` e crie outro arquivo:
   `echo "Procure no jardim" > bilhete.txt`
7. Volte para `tesouro`. Sem entrar em nenhuma pasta, mostre o conteúdo dos dois arquivos com `cat`.
8. Use o `Tab` para completar nomes de pasta pelo menos duas vezes.
9. Rode `history` e veja tudo o que você fez. Depois limpe a tela.

## Como deve ficar

Quando você roda `pwd` dentro de `tesouro`, o caminho termina assim (o começo é a sua própria pasta de usuário):

```text
...\Projetos\desafios\tesouro
```

Da pasta `tesouro`, os dois comandos `cat` mostram:

```text
A chave fica embaixo do vaso azul
Procure no jardim
```

## Dicas

<details>
<summary>Dica 1</summary>

`mkdir nome` cria uma pasta. `cd nome` entra nela. `cd ..` sobe um nível.

</details>

<details>
<summary>Dica 2</summary>

O `cat` aceita um caminho, não só o nome de um arquivo: a partir de `tesouro`, um arquivo dentro de `jardim` é `jardim/pista.txt`.

</details>

<details>
<summary>Dica 3</summary>

Se perdeu? Rode `pwd` para ver onde você está e `ls` para ver o que tem em volta. Esse é sempre o primeiro passo.

</details>

## Confira seu trabalho

- [ ] Você não usou o mouse nenhuma vez.
- [ ] O `ls` dentro de `tesouro` mostra `cozinha` e `jardim`.
- [ ] Os dois `cat` funcionaram a partir da pasta `tesouro`.
- [ ] Você consegue explicar a diferença entre `cd jardim` e `cd ..`.

## Vá além

- Crie uma terceira pasta `sotao` com um arquivo `tesouro.txt` e mude o `bilhete.txt` para que as pistas levem até ele. (Usar `>` de novo no mesmo arquivo substitui o conteúdo.)
- Abra a pasta `tesouro` inteira no editor com `cursor .` e confira se está tudo onde você esperava.

<!-- nav:start -->

---

[← Anterior: 02. O mesmo resultado, de três jeitos](02-mesmo-resultado-tres-jeitos.md) · [Índice](../README.md) · [Próxima: 04. Cupom de compras →](04-cupom-de-compras.md)

<!-- nav:end -->
