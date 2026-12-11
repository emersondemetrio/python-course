# Classes e objetos

> **Em uma frase:** uma classe é um modelo que descreve o que um tipo de coisa sabe (seus dados) e o que ela consegue fazer (seu comportamento), e um objeto é uma coisa de verdade feita a partir desse modelo.

**Tempo:** cerca de 90 minutos · **Você precisa de:** [módulo 07](../07-organizando-o-codigo/README.md), principalmente [exceções](../07-organizando-o-codigo/02-excecoes.md) · **Ao final você vai saber:** escrever uma classe, criar objetos, dar a eles métodos e regras, e salvá-los como dicionários

## Por que importa

Até agora, você guardou dados num lugar (variáveis, listas, dicionários) e comportamento em outro (funções). Quando um programa cresce, você começa a passar o mesmo dicionário para dez funções diferentes, e fica difícil saber quais funções pertencem a quais dados. Uma classe coloca os dados e as funções que trabalham com eles na mesma caixa. A maioria dos programas Python que você vai ler, e das bibliotecas que vai usar, é construída com classes.

## Analogia

Pense numa **receita** e num **prato**. A receita de bolo de chocolate diz quais ingredientes um bolo tem e quais passos seguir. Ela não é um bolo: não dá para comer a receita. Quando você segue a receita, você tem um bolo. Se segue três vezes, tem três bolos. Eles vêm da mesma receita, mas cada um é um bolo separado: você pode colocar velinhas num e deixar os outros sem nada.

Uma **classe** é a receita. Um **objeto** é um bolo. Quem programa em Python também diz que "um objeto é uma **instância** de uma classe", o que quer dizer só "um bolo feito com aquela receita".

## A ideia, passo a passo

### Do dicionário para a classe

Você já sabe descrever um pedido de café com um dicionário:

```python
pedido = {"item": "latte", "tamanho": "grande", "preco": 4.5}
print(pedido["item"], pedido["preco"])
```

Saída:

```text
latte 4.5
```

Aqui está a mesma coisa como classe:

```python
class Pedido:
    def __init__(self, item, tamanho, preco):
        self.item = item
        self.tamanho = tamanho
        self.preco = preco

pedido = Pedido("latte", "grande", 4.5)
print(pedido.item, pedido.preco)
```

Saída:

```text
latte 4.5
```

Linha por linha:

- `class Pedido:` começa a receita. Nomes de classe usam **PalavrasComInicialMaiúscula** (esse estilo se chama *CamelCase*), para você distinguir uma classe de uma função só de olhar.
- `def __init__(self, item, tamanho, preco):` é uma função especial dentro da classe. O Python roda essa função automaticamente toda vez que você cria um objeto novo. O nome é "init" (de *initialize*, "inicializar" em inglês) com dois sublinhados de cada lado. Em inglês, quem programa lê `__init__` como "dunder init" (dunder = **d**ouble **under**score, sublinhado duplo).
- `self.item = item` guarda o valor dentro do objeto. Um valor guardado dentro de um objeto se chama **atributo**.
- `Pedido("latte", "grande", 4.5)` cria um objeto novo. Você chama a classe como se fosse uma função. Repare que você NÃO passa o `self`: o Python faz isso por você.
- `pedido.item` lê um atributo com um ponto, em vez de `pedido["item"]` com colchetes.

### O que é `self`?

`self` é o objeto que está sendo construído ou usado naquele momento. Quando você escreve `Pedido("latte", "grande", 4.5)`, o Python cria um objeto vazio e passa esse objeto para o `__init__` como `self`. Então `self.item = item` quer dizer "guarde o item dentro **deste** objeto".

Dois objetos, cada um com os próprios dados:

```python
class Pedido:
    def __init__(self, item, tamanho, preco):
        self.item = item
        self.tamanho = tamanho
        self.preco = preco

primeiro = Pedido("latte", "grande", 4.5)
segundo = Pedido("expresso", "pequeno", 2.0)
print(primeiro.item)
print(segundo.item)
```

Saída:

```text
latte
expresso
```

Mesma receita, dois bolos diferentes.

### Métodos: funções que pertencem ao objeto

Uma função escrita dentro de uma classe se chama **método**. O primeiro parâmetro dela é sempre `self`, para ela conseguir ler os atributos do objeto.

```python
class Pedido:
    def __init__(self, item, tamanho, preco):
        self.item = item
        self.tamanho = tamanho
        self.preco = preco

    def descrever(self):
        return f"{self.item} {self.tamanho} por R$ {self.preco}"

pedido = Pedido("latte", "grande", 4.5)
print(pedido.descrever())
```

Saída:

```text
latte grande por R$ 4.5
```

Você define `descrever(self)` com `self`, mas chama como `pedido.descrever()`, sem nada dentro dos parênteses. O Python preenche o `self` com `pedido`.

### Métodos que mudam o objeto

Um método também pode mudar os atributos do objeto. Aqui, uma tarefa pode ser marcada como concluída:

```python
class Tarefa:
    def __init__(self, titulo):
        self.titulo = titulo
        self.feita = False

    def concluir(self):
        self.feita = True

tarefa = Tarefa("Comprar café")
print(tarefa.feita)
tarefa.concluir()
print(tarefa.feita)
```

Saída:

```text
False
True
```

Repare em `self.feita = False` no `__init__`: um atributo não precisa vir de um parâmetro. Você pode dar a ele um valor inicial.

### Objetos que aparecem bem no `print`: `__str__` e `__repr__`

Se você imprime um objeto sem prepará-lo antes, aparece algo pouco útil, como `<__main__.Tarefa object at 0x7f3a2c1b9e50>` (os números mudam a cada vez). Você pode dizer ao Python como mostrar o seu objeto com mais dois métodos especiais:

- `__str__`: o texto amigável, para pessoas. Usado pelo `print()` e pelo `str()`.
- `__repr__`: o texto preciso, para quem programa. Usado quando você olha o objeto dentro de uma lista, ou no Python interativo.

```python
class Tarefa:
    def __init__(self, titulo):
        self.titulo = titulo
        self.feita = False

    def __str__(self):
        marca = "x" if self.feita else " "
        return f"[{marca}] {self.titulo}"

    def __repr__(self):
        return f"Tarefa({self.titulo!r})"

tarefa = Tarefa("Comprar café")
print(tarefa)
print([tarefa])
```

Saída:

```text
[ ] Comprar café
[Tarefa('Comprar café')]
```

O `!r` dentro da f-string quer dizer "mostre este valor do jeito que alguém digitaria no código", então o texto ganha aspas em volta.

### Protegendo o objeto com `raise`

Um objeto é um bom lugar para colocar regras. Se algo não faz sentido, o método pode recusar com `raise`, exatamente como você aprendeu no módulo 07.

```python
class Pedido:
    def __init__(self, item, preco):
        if preco <= 0:
            raise ValueError("o preço deve ser maior que zero")
        self.item = item
        self.preco = preco

pedido = Pedido("latte", 4.5)
print(pedido.preco)

try:
    Pedido("café grátis", 0)
except ValueError as erro:
    print("Não foi possível criar o pedido:", erro)
```

Saída:

```text
4.5
Não foi possível criar o pedido: o preço deve ser maior que zero
```

Agora é impossível criar um pedido com preço errado. Qualquer pessoa que use a sua classe ganha essa proteção de graça.

### Uma etapa que só anda para frente

Muitas coisas de verdade passam por etapas numa ordem fixa. Um pedido de entrega é **feito**, depois **pago**, depois **enviado**, depois **entregue**. Ele nunca deveria voltar, e nunca deveria pular uma etapa. Uma classe é perfeita para isso.

```python
class Pedido:
    ETAPAS = ["feito", "pago", "enviado", "entregue"]

    def __init__(self, item):
        self.item = item
        self.situacao = "feito"

    def avancar(self):
        posicao = Pedido.ETAPAS.index(self.situacao)
        if posicao == len(Pedido.ETAPAS) - 1:
            raise ValueError(f"o pedido já foi {self.situacao}")
        self.situacao = Pedido.ETAPAS[posicao + 1]

pedido = Pedido("grãos de café")
print(pedido.situacao)
pedido.avancar()
print(pedido.situacao)
pedido.avancar()
pedido.avancar()
print(pedido.situacao)

try:
    pedido.avancar()
except ValueError as erro:
    print("Erro:", erro)
```

Saída:

```text
feito
pago
entregue
Erro: o pedido já foi entregue
```

O que tem de novo aqui:

- `ETAPAS = [...]` está escrito direto na classe, não dentro do `__init__`. É um **atributo de classe**: um valor só, compartilhado por todos os pedidos. Todo pedido usa a mesma lista de etapas, então não precisa ter uma cópia própria. Você lê com `Pedido.ETAPAS`.
- `avancar()` encontra a posição atual na lista e passa para a próxima. Não existe jeito de voltar ou pular, porque a única forma de mudar a situação é pelo `avancar()`.

O projeto final usa exatamente essa ideia para as peças de cerâmica, que vão do barro cru até a última queima no forno.

### Salvando objetos: para e de um dicionário

O JSON (módulo 06) não conhece as suas classes. Ele só conhece dicionários, listas, textos, números, `True`/`False` e `None`. Então, para salvar um objeto, você transforma ele em dicionário. Para carregar, você monta um objeto a partir do dicionário.

```python
import json

class Tarefa:
    def __init__(self, titulo, feita=False):
        self.titulo = titulo
        self.feita = feita

    def para_dicionario(self):
        return {"titulo": self.titulo, "feita": self.feita}

    @classmethod
    def de_dicionario(cls, dados):
        return cls(dados["titulo"], dados["feita"])

tarefa = Tarefa("Regar as plantas")
texto = json.dumps(tarefa.para_dicionario())
print(texto)

carregada = Tarefa.de_dicionario(json.loads(texto))
print(carregada.titulo, carregada.feita)
```

Saída:

```text
{"titulo": "Regar as plantas", "feita": false}
Regar as plantas False
```

- `para_dicionario` é um método normal.
- `de_dicionario` tem `@classmethod` escrito em cima. Essa linha é um **decorador** (uma etiqueta que muda o jeito como a função funciona). Aqui ela quer dizer: "este método pertence à classe, não a um objeto". Ele recebe a própria classe como `cls`, em vez de um objeto como `self`, porque ainda não existe objeto: estamos prestes a criar um. `cls(...)` é o mesmo que `Tarefa(...)`.

### Classe ou dicionário?

Você não precisa de uma classe para tudo. Uma regra simples:

- Use um **dicionário** quando só precisa guardar alguns valores juntos e passá-los adiante (por exemplo, um grupo de configurações, ou dados que você acabou de ler de um JSON).
- Use uma **classe** quando os dados têm **regras** (o preço precisa ser positivo, a etapa precisa seguir uma ordem) ou **comportamento** (pode ser concluído, avançado, descrito).

Se você se pega escrevendo muitas funções que recebem o mesmo tipo de dicionário, é sinal de que aquilo quer virar uma classe.

### Um atalho: `@dataclass`

Escrever um `__init__` com várias linhas `self.x = x` fica repetitivo. O Python tem um atalho na biblioteca padrão chamado **dataclass**:

```python
from dataclasses import dataclass

@dataclass
class Livro:
    titulo: str
    autor: str
    paginas: int

livro = Livro("Dom Casmurro", "Machado de Assis", 256)
print(livro.titulo)
print(livro)
```

Saída:

```text
Dom Casmurro
Livro(titulo='Dom Casmurro', autor='Machado de Assis', paginas=256)
```

O decorador `@dataclass` escreve o `__init__` e o `__repr__` para você, a partir da lista de atributos. As partes `: str` e `: int` são **dicas de tipo** (anotações sobre que tipo de valor se espera; o Python não obriga a seguir). Você ainda pode acrescentar seus próprios métodos. Aprenda primeiro as classes normais; use dataclasses quando estiver à vontade.

## Erros comuns

### Esquecer o `self` num método

<!-- error -->
```python
class Pedido:
    def __init__(self, item):
        self.item = item

    def descrever():
        return "um pedido"

pedido = Pedido("latte")
pedido.descrever()
```

```text
TypeError: Pedido.descrever() takes 0 positional arguments but 1 was given
```

A mensagem diz: "`descrever()` recebe 0 argumentos, mas 1 foi passado". O Python sempre passa o objeto como primeiro argumento de um método. O método foi definido sem parâmetros, então não há onde colocá-lo. A mensagem fala em "1" mesmo com os parênteses parecendo vazios: esse "1" é o `self` escondido. Correção: escreva sempre `self` como primeiro parâmetro.

```python
class Pedido:
    def __init__(self, item):
        self.item = item

    def descrever(self):
        return "um pedido"

pedido = Pedido("latte")
print(pedido.descrever())
```

```text
um pedido
```

### Esquecer o `self.` ao guardar um atributo

<!-- error -->
```python
class Tarefa:
    def __init__(self, titulo):
        titulo = titulo

tarefa = Tarefa("Comprar café")
print(tarefa.titulo)
```

```text
AttributeError: 'Tarefa' object has no attribute 'titulo'
```

A mensagem diz: "o objeto `Tarefa` não tem o atributo `titulo`". `titulo = titulo` só cria uma variável comum dentro do `__init__`, que desaparece quando o `__init__` termina. Nada foi guardado no objeto. Correção: `self.titulo = titulo`.

```python
class Tarefa:
    def __init__(self, titulo):
        self.titulo = titulo

tarefa = Tarefa("Comprar café")
print(tarefa.titulo)
```

```text
Comprar café
```

### Faltar um argumento ao criar o objeto

<!-- error -->
```python
class Pedido:
    def __init__(self, item, preco):
        self.item = item
        self.preco = preco

pedido = Pedido("latte")
```

```text
TypeError: Pedido.__init__() missing 1 required positional argument: 'preco'
```

A mensagem diz: "falta 1 argumento obrigatório: `preco`". Criar um objeto chama o `__init__`, então você precisa passar todos os parâmetros depois do `self`. Correção: `Pedido("latte", 4.5)`, ou dê um valor padrão ao parâmetro: `def __init__(self, item, preco=0):`.

### Erro de digitação no nome do atributo

<!-- error -->
```python
class Pedido:
    def __init__(self, item, total):
        self.item = item
        self.total = total

pedido = Pedido("latte", 4.5)
print(pedido.totl)
```

```text
AttributeError: 'Pedido' object has no attribute 'totl'. Did you mean: 'total'?
```

O Python lê o nome do atributo exatamente como você digitou. As versões recentes até sugerem o nome que você provavelmente quis dizer ("*Did you mean*" é "você quis dizer"). Corrija a grafia: `pedido.total`.

### Chamar um método sem os parênteses

<!-- no-verify -->
```python
tarefa = Tarefa("Comprar café")
print(tarefa.concluir)
```

```console
<bound method Tarefa.concluir of <__main__.Tarefa object at 0x7f3a2c1b9e50>>
```

Não aparece erro nenhum, e é isso que torna esse erro traiçoeiro. Sem `()`, você não está chamando o método, só apontando para ele (você viu a mesma coisa com `read` e `read()` ao trabalhar com arquivos). Nada acontece com a tarefa. Correção: `tarefa.concluir()`.

## Exercícios

### Preveja a saída

#### Exercício 1: Duas plantas

```python
class Planta:
    def __init__(self, nome, dias_entre_regas):
        self.nome = nome
        self.dias_entre_regas = dias_entre_regas

samambaia = Planta("samambaia", 3)
cacto = Planta("cacto", 14)
print(cacto.nome, cacto.dias_entre_regas)
print(samambaia.dias_entre_regas + cacto.dias_entre_regas)
```

<details>
<summary>Ver resposta</summary>

```text
cacto 14
17
```

Cada objeto guarda os próprios atributos. `samambaia.dias_entre_regas` é 3 e `cacto.dias_entre_regas` é 14.

</details>

#### Exercício 2: Mudando o estado

```python
class Contador:
    def __init__(self):
        self.valor = 0

    def somar(self):
        self.valor = self.valor + 1

a = Contador()
b = Contador()
a.somar()
a.somar()
b.somar()
print(a.valor, b.valor)
```

<details>
<summary>Ver resposta</summary>

```text
2 1
```

`a` e `b` são objetos separados. Chamar `somar()` em `a` não mexe em `b`.

</details>

#### Exercício 3: `__str__`

```python
class Filme:
    def __init__(self, titulo, ano):
        self.titulo = titulo
        self.ano = ano

    def __str__(self):
        return f"{self.titulo} ({self.ano})"

filme = Filme("Central do Brasil", 1998)
print(filme)
print("Meu favorito: " + str(filme))
```

<details>
<summary>Ver resposta</summary>

```text
Central do Brasil (1998)
Meu favorito: Central do Brasil (1998)
```

Tanto o `print()` quanto o `str()` usam o `__str__`.

</details>

### Conserte o erro

#### Exercício 4: O self esquecido

Este código deveria imprimir `Olá, eu sou a Ana`, mas quebra. Conserte.

<!-- error -->
```python
class Pessoa:
    def __init__(self, nome):
        self.nome = nome

    def saudar():
        return f"Olá, eu sou a {self.nome}"

ana = Pessoa("Ana")
print(ana.saudar())
```

```text
TypeError: Pessoa.saudar() takes 0 positional arguments but 1 was given
```

<details>
<summary>Dica</summary>

Todo método precisa de um primeiro parâmetro para receber o objeto.

</details>

<details>
<summary>Ver resposta</summary>

```python
class Pessoa:
    def __init__(self, nome):
        self.nome = nome

    def saudar(self):
        return f"Olá, eu sou a {self.nome}"

ana = Pessoa("Ana")
print(ana.saudar())
```

```text
Olá, eu sou a Ana
```

`saudar` precisa do `self` para conseguir ler `self.nome`.

</details>

#### Exercício 5: O total que nunca muda

Este carrinho de compras deveria imprimir `7.5`, mas imprime `0`. Encontre o erro.

```python
class Carrinho:
    def __init__(self):
        self.total = 0

    def adicionar(self, preco):
        total = self.total + preco

carrinho = Carrinho()
carrinho.adicionar(5)
carrinho.adicionar(2.5)
print(carrinho.total)
```

```text
0
```

<details>
<summary>Ver resposta</summary>

```python
class Carrinho:
    def __init__(self):
        self.total = 0

    def adicionar(self, preco):
        self.total = self.total + preco

carrinho = Carrinho()
carrinho.adicionar(5)
carrinho.adicionar(2.5)
print(carrinho.total)
```

```text
7.5
```

`total = ...` criou uma variável temporária dentro do método. Para mudar o objeto, você precisa escrever `self.total = ...`.

</details>

### Escreva você

#### Exercício 6: Um livro com descrição

Escreva uma classe `Livro` com os atributos `titulo`, `autor` e `paginas`, e um método `descrever()` que devolve um texto como `Dom Casmurro, de Machado de Assis, 256 páginas`. Crie um livro e imprima a descrição.

<details>
<summary>Ver resposta</summary>

```python
class Livro:
    def __init__(self, titulo, autor, paginas):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas

    def descrever(self):
        return f"{self.titulo}, de {self.autor}, {self.paginas} páginas"

livro = Livro("Dom Casmurro", "Machado de Assis", 256)
print(livro.descrever())
```

```text
Dom Casmurro, de Machado de Assis, 256 páginas
```

</details>

#### Exercício 7: Uma conta bancária com regras

Escreva uma classe `Conta` que começa com `saldo` 0. Acrescente:

- `depositar(valor)`: soma ao saldo. Se `valor` for 0 ou menos, `raise ValueError("o depósito deve ser positivo")`.
- `sacar(valor)`: tira do saldo. Se não houver dinheiro suficiente, `raise ValueError("saldo insuficiente")`.

Teste: deposite 100, saque 30, imprima o saldo, depois tente sacar 500 e imprima a mensagem de erro.

<details>
<summary>Ver resposta</summary>

```python
class Conta:
    def __init__(self):
        self.saldo = 0

    def depositar(self, valor):
        if valor <= 0:
            raise ValueError("o depósito deve ser positivo")
        self.saldo = self.saldo + valor

    def sacar(self, valor):
        if valor > self.saldo:
            raise ValueError("saldo insuficiente")
        self.saldo = self.saldo - valor

conta = Conta()
conta.depositar(100)
conta.sacar(30)
print(conta.saldo)

try:
    conta.sacar(500)
except ValueError as erro:
    print("Erro:", erro)
```

```text
70
Erro: saldo insuficiente
```

</details>

#### Exercício 8: Uma receita com etapas

Um bolo passa por estas etapas, em ordem: `"misturando"`, `"assando"`, `"esfriando"`, `"pronto"`. Escreva uma classe `Bolo` com um `nome` e uma `etapa` que começa em `"misturando"`, e um método `proxima_etapa()` que passa para a etapa seguinte. Se o bolo já estiver `"pronto"`, o método deve fazer `raise ValueError("o bolo já está pronto")`. Acrescente um `__str__` que devolve um texto como `Bolo de cenoura: assando`.

<details>
<summary>Dica</summary>

Olhe o exemplo do `Pedido` com `ETAPAS` e `.index()`.

</details>

<details>
<summary>Ver resposta</summary>

```python
class Bolo:
    ETAPAS = ["misturando", "assando", "esfriando", "pronto"]

    def __init__(self, nome):
        self.nome = nome
        self.etapa = "misturando"

    def proxima_etapa(self):
        posicao = Bolo.ETAPAS.index(self.etapa)
        if posicao == len(Bolo.ETAPAS) - 1:
            raise ValueError("o bolo já está pronto")
        self.etapa = Bolo.ETAPAS[posicao + 1]

    def __str__(self):
        return f"{self.nome}: {self.etapa}"

bolo = Bolo("Bolo de cenoura")
bolo.proxima_etapa()
print(bolo)
bolo.proxima_etapa()
bolo.proxima_etapa()
print(bolo)

try:
    bolo.proxima_etapa()
except ValueError as erro:
    print("Erro:", erro)
```

```text
Bolo de cenoura: assando
Bolo de cenoura: pronto
Erro: o bolo já está pronto
```

</details>

#### Exercício 9: Salvar e carregar um contato

Escreva uma classe `Contato` com `nome` e `telefone`. Acrescente `para_dicionario()` e um `@classmethod` chamado `de_dicionario(cls, dados)`. Depois transforme um contato em texto JSON, imprima, carregue de volta num objeto novo e imprima o nome.

<details>
<summary>Ver resposta</summary>

```python
import json

class Contato:
    def __init__(self, nome, telefone):
        self.nome = nome
        self.telefone = telefone

    def para_dicionario(self):
        return {"nome": self.nome, "telefone": self.telefone}

    @classmethod
    def de_dicionario(cls, dados):
        return cls(dados["nome"], dados["telefone"])

contato = Contato("Bruno", "555-0101")
texto = json.dumps(contato.para_dicionario())
print(texto)

copia = Contato.de_dicionario(json.loads(texto))
print(copia.nome)
```

```text
{"nome": "Bruno", "telefone": "555-0101"}
Bruno
```

</details>

## Revisão

#### Revisão 1: Dicionários (módulo 06)

O que este código imprime?

```python
estoque = {"farinha": 2, "açúcar": 0, "ovos": 6}
for nome, quantidade in estoque.items():
    if quantidade == 0:
        print(f"Comprar mais {nome}")
```

<details>
<summary>Ver resposta</summary>

```text
Comprar mais açúcar
```

O `.items()` entrega cada chave e valor como um par. Só o `açúcar` tem 0.

</details>

#### Revisão 2: Exceções (módulo 07)

O que este código imprime?

```python
def ler_idade(texto):
    try:
        return int(texto)
    except ValueError:
        return None

print(ler_idade("42"))
print(ler_idade("quarenta"))
```

<details>
<summary>Ver resposta</summary>

```text
42
None
```

`int("quarenta")` gera um `ValueError`, que é capturado, então a função devolve `None`.

</details>

#### Revisão 3: Compreensões (módulo 06)

Reescreva este laço como uma compreensão de lista e imprima o resultado.

```python
precos = [10, 25, 8, 40]
caros = []
for preco in precos:
    if preco > 20:
        caros.append(preco)
print(caros)
```

<details>
<summary>Ver resposta</summary>

```python
precos = [10, 25, 8, 40]
caros = [preco for preco in precos if preco > 20]
print(caros)
```

```text
[25, 40]
```

</details>

## Resumo

- Uma **classe** é um modelo (a receita); um **objeto** é uma coisa feita a partir dela (o bolo).
- O `__init__` roda quando você cria um objeto; `self.nome = valor` guarda um **atributo** naquele objeto.
- Um **método** é uma função dentro de uma classe; o primeiro parâmetro é sempre `self`, mas você nunca passa ele.
- O `__str__` controla o que o `print()` mostra; os métodos podem proteger o objeto com `raise`.
- Use uma classe quando os dados têm regras ou comportamento; um dicionário serve bem só para guardar valores.

## Se você travar

- **`TypeError: ... takes 0 positional arguments but 1 was given`** quase sempre quer dizer que falta o `self` como primeiro parâmetro de um método.
- **`AttributeError: '...' object has no attribute '...'`** quer dizer que o objeto nunca guardou aquele nome. Confira se o `__init__` diz `self.nome = nome`, e não só `nome = nome`, e confira a grafia.
- **Seu objeto aparece como `<__main__.Alguma object at 0x...>`:** acrescente um método `__str__` (veja *Objetos que aparecem bem no `print`*).
- Se o `self` ainda parece estranho, releia *O que é `self`?* e rode o exemplo dos dois pedidos, trocando os valores. Depois veja [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Você pode seguir para a próxima aula se consegue:

- [ ] Explicar a diferença entre classe e objeto com uma analogia sua
- [ ] Escrever uma classe com `__init__`, dois atributos e um método, sem consultar
- [ ] Fazer um método recusar um valor inválido com `raise ValueError(...)`

<!-- nav:start -->

---

[← Anterior: 08 · Objetos](README.md) · [Índice](../README.md) · [Próxima: Herança →](02-heranca.md)

<!-- nav:end -->
