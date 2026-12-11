# O que é um LLM

> **Em uma frase:** Um **modelo de linguagem grande** (LLM, do inglês Large Language Model) é um programa treinado com uma quantidade enorme de texto que, dado um texto, prevê qual texto deveria vir em seguida.

**Tempo:** cerca de 45 minutos · **Você precisa de:** [Criando uma API](../10-web/03-criando-uma-api.md) · **Ao final você vai saber:** explicar como um LLM produz texto, o que são tokens, no que os modelos são bons e ruins, e quanto eles custam.

## Por que importa

Ferramentas como o Claude e o ChatGPT são LLMs. Elas conseguem resumir, traduzir, sugerir ideias e escrever código. Mas também erram de jeitos muito diferentes dos programas comuns. Se você entender o que acontece lá dentro, mesmo que por alto, vai usá-las bem e vai saber quando não confiar nelas.

## Analogia

Imagine alguém que leu milhões de livros, sites, receitas e conversas e ficou extremamente bom em um jogo só: "continue este texto". Se você escreve "O melhor jeito de conservar manjericão fresco é", essa pessoa continua com uma frase muito plausível.

Na maioria das vezes, a resposta plausível também é a correta, porque os livros que ela leu estavam quase sempre certos. Mas às vezes ela continua com algo que **parece** certo e não é. Ela não está mentindo: nunca "foi conferir". Ela só continuou o texto do jeito mais provável.

## A ideia, passo a passo

### Prevendo o próximo pedaço de texto

Durante o **treinamento**, o modelo lê uma quantidade enorme de texto e ajusta milhões (ou bilhões) de números internos para ficar cada vez melhor em adivinhar a próxima palavra. Depois do treinamento, esses números ficam fixos. Quando você envia uma mensagem, ele:

1. Lê todo o texto que você enviou.
2. Prevê o próximo pedacinho de texto.
3. Junta esse pedaço ao texto e prevê o seguinte.
4. Repete até decidir que a resposta está completa.

É por isso que as respostas aparecem palavra por palavra nos aplicativos de chat: o modelo realmente as produz um pedaço de cada vez.

Aqui está um "modelo de linguagem" minúsculo em Python puro. Ele conta qual palavra vem depois de cada palavra em algumas frases e depois sempre escolhe a palavra seguinte mais comum. Os LLMs de verdade são muitíssimo mais sofisticados, mas a ideia central (aprender com texto, prever o que vem depois) é a mesma:

```python
texto = "o gato sentou no tapete o gato comeu o peixe o gato sentou no sofá"
palavras = texto.split()

proximas = {}
for i in range(len(palavras) - 1):
    atual = palavras[i]
    seguinte = palavras[i + 1]
    if atual not in proximas:
        proximas[atual] = {}
    proximas[atual][seguinte] = proximas[atual].get(seguinte, 0) + 1

print(proximas["o"])
print(proximas["gato"])

def mais_provavel_depois(palavra):
    opcoes = proximas[palavra]
    return max(opcoes, key=opcoes.get)

frase = ["o"]
for _ in range(4):
    frase.append(mais_provavel_depois(frase[-1]))
print(" ".join(frase))
```

Saída:

```text
{'gato': 3, 'peixe': 1}
{'sentou': 2, 'comeu': 1}
o gato sentou no tapete
```

Ele nunca "entendeu" gatos. Só aprendeu que "gato" aparece muito depois de "o". Um LLM aprende padrões muito mais ricos (gramática, fatos, estilos, passos de raciocínio), mas continua aprendendo padrões a partir de texto.

### Tokens: como o modelo enxerga o texto

Os modelos não leem letras nem palavras inteiras. Eles leem **tokens**: pedacinhos de texto. Um token pode ser uma palavra curta inteira (`gato`), um pedaço de uma palavra mais longa (`in` + `acredit` + `ável`), um espaço ou um sinal de pontuação.

Uma regra aproximada para o inglês: **1 token tem mais ou menos 4 caracteres, ou cerca de três quartos de uma palavra**. O português costuma usar alguns tokens a mais para a mesma ideia.

Os tokens importam por dois motivos:

- **Custo:** os provedores cobram por token, tanto pelo que você envia (entrada) quanto pelo que o modelo escreve (saída).
- **Limites:** cada modelo só consegue lidar com um certo número de tokens de uma vez, a chamada **janela de contexto**. Ela é grande (muitas vezes centenas de milhares de tokens), mas não é infinita.

Você pode fazer uma estimativa grosseira com o Python:

```python
def estimar_tokens(texto):
    return round(len(texto) / 4)

prompt = "Sugira três receitas fáceis de jantar com arroz, ovos e espinafre."
print(len(prompt), "caracteres")
print("Cerca de", estimar_tokens(prompt), "tokens")
```

Saída:

```text
66 caracteres
Cerca de 16 tokens
```

Isso é só uma estimativa. O painel do provedor mostra o número exato de cada chamada.

### No que os LLMs são bons

- Escrever e reescrever textos: resumos, e-mails, explicações mais simples.
- Transformar texto bagunçado em estrutura: "aqui está uma anotação, me dê a data, o nome e o valor em JSON".
- Gerar ideias e sugestões.
- Explicar coisas, inclusive código e mensagens de erro.
- Traduzir entre idiomas.

### No que os LLMs são ruins

- **Fatos exatos que ninguém deu a eles.** Podem inventar nomes, datas, links ou títulos de livros. Isso se chama **alucinação**: uma resposta confiante e falsa.
- **Contas exatas com números grandes.** Eles preveem um texto que parece um resultado. Para contas, use o Python.
- **Acontecimentos recentes.** O modelo só conhece o que estava no texto do treinamento, que para em uma certa data (a **data de corte do conhecimento**).
- **Ser igual toda vez.** A mesma pergunta pode receber respostas um pouco diferentes. Programas normalmente precisam de um comportamento previsível.

A regra prática: **use o modelo para linguagem e ideias, use código comum para fatos, contas e regras.**

### Ele não conhece os seus dados

O modelo nunca viu os seus arquivos, o seu banco de dados nem as suas anotações. Se você pergunta "quais das minhas plantas precisam de água?", ele não tem como saber. Você precisa **enviar os dados dentro da mensagem**, por exemplo: "Estas são as minhas plantas e quando reguei cada uma pela última vez: ... Quais precisam de água?"

Essa é a ideia mais importante para o resto deste módulo: o seu programa em Python lê os seus dados, transforma tudo em texto e coloca no prompt.

### Ele não se lembra entre uma chamada e outra

Cada chamada à API é independente. O modelo não se lembra da chamada anterior, a não ser que você envie as mensagens anteriores de novo. Os aplicativos de chat parecem lembrar porque reenviam a conversa inteira toda vez (e é também por isso que conversas longas custam mais).

### Custo

Os provedores publicam um preço por **milhão de tokens**, e a entrada costuma ser mais barata que a saída. Modelos pequenos e rápidos são muito mais baratos que os grandes. Como exemplo, com números inventados mas realistas (em dólares, a moeda em que a maioria dos provedores cobra):

```python
preco_entrada_por_milhao = 1.00  # dólares
preco_saida_por_milhao = 5.00    # dólares

tokens_entrada = 800
tokens_saida = 300

custo = (tokens_entrada / 1_000_000) * preco_entrada_por_milhao + (tokens_saida / 1_000_000) * preco_saida_por_milhao
print(f"Uma chamada: US$ {custo:.4f}")
print(f"1000 chamadas: US$ {custo * 1000:.2f}")
```

Saída:

```text
Uma chamada: US$ 0.0023
1000 chamadas: US$ 2.30
```

Uma chamada é quase de graça. Um laço que chama o modelo milhares de vezes, não. Confira sempre os preços atuais no site do seu provedor e defina um limite de gastos na sua conta. Repare também que o Python escreve os números com ponto, e não com vírgula.

### Privacidade

Tudo o que você coloca em um prompt é enviado para os servidores do provedor. Antes de enviar dados, pergunte:

- Isso é uma informação pessoal sobre alguém (nomes, telefones, saúde, dinheiro)?
- O dono desses dados ficaria à vontade com eles saindo do meu computador?

Envie só o que o modelo precisa. Leia a política de dados do seu provedor. Nunca envie senhas ou chaves de API em um prompt.

## Erros comuns

### Confiar em um fato sem conferir

Se uma resposta traz um fato específico (uma data, um preço, uma citação, um link), trate como uma **sugestão a conferir**, e não como verdade. Peça as fontes e confira você.

### Pedir ao modelo uma conta que o seu programa sabe fazer

<!-- no-verify -->
```python
prompt = "Quanto é 1847.35 + 922.10 + 3310.75?"
```

O modelo pode acertar, ou não. O Python acerta sempre, de graça:

```python
print(round(1847.35 + 922.10 + 3310.75, 2))
```

Saída:

```text
6080.2
```

### Esperar que ele conheça os seus dados

Perguntar "o que eu comprei na semana passada?" vai gerar uma resposta inventada ou um educado "não sei". Envie os dados no prompt.

## Exercícios

### Preveja a saída

#### Exercício 1: Contando as próximas palavras

Usando a ideia do modelo minúsculo desta aula, o que este código imprime?

<!-- no-verify -->
```python
palavras = "eu gosto de chá eu gosto de café eu amo chá".split()

depois_de_eu = {}
for i in range(len(palavras) - 1):
    if palavras[i] == "eu":
        seguinte = palavras[i + 1]
        depois_de_eu[seguinte] = depois_de_eu.get(seguinte, 0) + 1

print(depois_de_eu)
```

<details>
<summary>Ver resposta</summary>

```python
palavras = "eu gosto de chá eu gosto de café eu amo chá".split()

depois_de_eu = {}
for i in range(len(palavras) - 1):
    if palavras[i] == "eu":
        seguinte = palavras[i + 1]
        depois_de_eu[seguinte] = depois_de_eu.get(seguinte, 0) + 1

print(depois_de_eu)
```

Saída:

```text
{'gosto': 2, 'amo': 1}
```

Depois de "eu", a palavra "gosto" aparece duas vezes e "amo" uma vez. Um modelo treinado com esse texto continuaria "eu" com "gosto" na maioria das vezes.

</details>

### Conserte o erro

#### Exercício 2: O trabalho errado para a IA

Um programa precisa saber se um pedido de 3 itens a 12.50 cada passa de 30. O código atual manda a pergunta para um LLM. Reescreva para não precisar de IA nenhuma.

<!-- no-verify -->
```python
prompt = "Um pedido tem 3 itens a 12.50 cada. O total passa de 30? Responda sim ou não."
resposta = perguntar_ao_llm(prompt)
```

<details>
<summary>Ver resposta</summary>

```python
quantidade = 3
preco = 12.50
total = quantidade * preco

if total > 30:
    print(f"Sim, o total é {total}")
else:
    print(f"Não, o total é {total}")
```

Saída:

```text
Sim, o total é 37.5
```

Contas e regras fixas pertencem ao código comum: ele é exato, instantâneo e de graça.

</details>

### Escreva você

#### Exercício 3: Calculadora de custo

Escreva uma função `custo_da_chamada(tokens_entrada, tokens_saida, preco_entrada, preco_saida)` em que os preços estão em dólares por milhão de tokens. Ela devolve o custo de uma chamada. Imprima o custo de uma chamada com 2000 tokens de entrada e 500 de saída, com os preços 1.00 e 5.00, formatado com 4 casas decimais.

<details>
<summary>Ver resposta</summary>

```python
def custo_da_chamada(tokens_entrada, tokens_saida, preco_entrada, preco_saida):
    return tokens_entrada / 1_000_000 * preco_entrada + tokens_saida / 1_000_000 * preco_saida

custo = custo_da_chamada(2000, 500, 1.00, 5.00)
print(f"US$ {custo:.4f}")
```

Saída:

```text
US$ 0.0045
```

O sublinhado em `1_000_000` serve só para deixar o número mais fácil de ler. O Python ignora.

</details>

#### Exercício 4: Regras ou IA?

Para cada funcionalidade, decida: regras em Python puro, ou um LLM? Escreva o motivo em uma frase.

1. Avisar quando uma planta está sem água há mais de 7 dias.
2. Escrever uma mensagem de aniversário simpática para uma cliente.
3. Calcular o total de uma lista de compras.
4. Transformar uma anotação bagunçada ("jantar c/ Ana sex 20h no Lume") em um evento de agenda com data, hora e lugar.
5. Ordenar livros pelo ano de publicação.

<details>
<summary>Ver resposta</summary>

1. **Regras.** É uma comparação fixa de datas, exata e de graça.
2. **LLM.** Texto criativo e variado é o que os modelos fazem bem.
3. **Regras.** É matemática.
4. **LLM.** Transformar linguagem humana bagunçada em estrutura é um ótimo uso, mas confira o resultado antes de salvar.
5. **Regras.** Ordenar é exato; o `sorted` do Python faz isso perfeitamente.

</details>

## Revisão

#### Revisão 1: O item mais comum (módulo 6)

Escreva uma função `mais_comum(itens)` que devolve o item que mais aparece em uma lista. (Você viu um truque para isso nesta aula.)

<details>
<summary>Ver resposta</summary>

```python
def mais_comum(itens):
    contagem = {}
    for item in itens:
        contagem[item] = contagem.get(item, 0) + 1
    return max(contagem, key=contagem.get)

print(mais_comum(["chá", "café", "chá", "água", "chá"]))
```

Saída:

```text
chá
```

O `max(contagem, key=contagem.get)` olha cada chave e escolhe aquela com o maior valor.

</details>

#### Revisão 2: Formatando dinheiro (módulo 1)

Imprima `Total: R$ 6.50` usando uma f-string, a partir da variável `total = 6.5`.

<details>
<summary>Ver resposta</summary>

```python
total = 6.5
print(f"Total: R$ {total:.2f}")
```

Saída:

```text
Total: R$ 6.50
```

O `:.2f` quer dizer "mostre como número decimal, com 2 casas depois do ponto".

</details>

## Resumo

- Um LLM é treinado com muito texto e produz as respostas prevendo o próximo pedaço de texto, um pedaço de cada vez.
- Ele lê e escreve **tokens** (cerca de 4 caracteres cada, em inglês); você paga por token.
- Ele pode **alucinar**: soar seguro e estar errado. Confira os fatos e use código comum para contas e regras.
- Ele não conhece os seus dados e não se lembra das chamadas anteriores: envie em cada prompt o que ele precisa.
- Tudo o que vai em um prompt sai do seu computador. Envie só o necessário.

## Se você travar

- Se o código do modelo minúsculo confundir você, adicione `print(proximas)` depois do laço e olhe: é só um dicionário de dicionários, como no [módulo 6](../06-estruturas-de-dados/01-dicionarios.md).
- `KeyError` no `mais_provavel_depois`: essa palavra nunca apareceu com outra palavra logo depois dela no texto.
- Na dúvida se uma tarefa precisa de IA? Faça esta pergunta: "eu conseguiria escrever a resposta com alguns `if`?" Se sim, use os `if`.
- Ainda sem saída? Siga os passos de [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Você pode seguir para a próxima aula se consegue, sem olhar:

- [ ] Explicar em duas frases por que um LLM pode soar seguro e ainda assim estar errado.
- [ ] Estimar quantos tokens tem um prompt de 400 caracteres.
- [ ] Dar um exemplo de tarefa em que um LLM ajuda e outro em que Python puro é melhor.

<!-- nav:start -->

---

[← Anterior: 11 · IA](README.md) · [Índice](../README.md) · [Próxima: Chamando um LLM →](02-chamando-um-llm.md)

<!-- nav:end -->
