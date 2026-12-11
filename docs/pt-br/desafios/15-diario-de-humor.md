# 15. Diário de humor

Um diário bem pequeno: cada vez que você roda, ele pergunta como você está, guarda a resposta num arquivo e mostra todas as anotações até agora, numeradas.

**Você vai praticar:** `input`, funções com parâmetros, `open` com `with`, os modos `"a"` e `"r"`, `write` e `"\n"`, `read`, `enumerate`

**Dificuldade:** ★★★

**Faça depois do:** [módulo 04 · Arquivos](../04-arquivos/README.md)

## A tarefa

Crie `diario.py`. Organize o programa em funções, como o programa de anotações do [módulo 04](../04-arquivos/02-projeto-caderno.md):

1. `salvar_humor(nome_arquivo, humor)`: abre o arquivo no modo de **acrescentar** e escreve o humor numa linha só dele.
2. `mostrar_diario(nome_arquivo)`: abre o arquivo no modo de **leitura**, mostra o título `SEU DIÁRIO` e depois todas as linhas, numeradas a partir do 1.
3. Depois das funções, a parte principal do programa:
   - pergunta `Como você está se sentindo hoje? ` com `input`
   - chama `salvar_humor` com o nome de arquivo `diario.txt` e a resposta
   - mostra `Salvo!` e uma linha em branco
   - chama `mostrar_diario`

Rode o programa três vezes, respondendo `com sono`, depois `feliz` e depois `em paz`.

## Como deve ficar

Na terceira vez:

```console
PS C:\Users\voce\Projetos\desafios> python diario.py
Como você está se sentindo hoje? em paz
Salvo!

SEU DIÁRIO
1. com sono
2. feliz
3. em paz
```

## Dicas

<details>
<summary>Dica 1</summary>

O nome do arquivo é só um texto. O arquivo só é aberto dentro das funções, com `with open(nome_arquivo, "a", encoding="utf-8") as diario:`. O `encoding="utf-8"` garante que os acentos sejam gravados direitinho no Windows.

</details>

<details>
<summary>Dica 2</summary>

Sem o `"\n"`, todos os humores ficam grudados na mesma linha: `com sonofelizem paz`.

</details>

<details>
<summary>Dica 3</summary>

O `read()` entrega o arquivo inteiro como um texto só. O `.splitlines()` transforma esse texto numa lista, com um item por linha, que você pode usar com o `enumerate`.

</details>

## Confira seu trabalho

- [ ] Depois de rodar três vezes, `cat diario.txt` no terminal mostra três linhas.
- [ ] Rodar de novo não apaga as anotações antigas.
- [ ] O programa só abre o arquivo dentro das funções.
- [ ] Um `print()` sem nada dentro faz a linha em branco.

## Vá além

- Guarde o humor junto com uma observação curta: faça duas perguntas e escreva `em paz - manhã tranquila`.
- O que acontece se você apagar o `diario.txt` e rodar o programa? E se trocar o `"a"` por `"w"`? Teste e depois volte ao que era.

<!-- nav:start -->

---

[← Anterior: 14. Contador de letras](14-contador-de-letras.md) · [Índice](../README.md) · [Próxima: 16. Sua própria folha de consulta →](16-folha-de-consulta.md)

<!-- nav:end -->
