# Herança

> **Em uma frase:** herança permite que uma classe nova comece com tudo o que outra classe já tem, e depois acrescente ou mude só o que é diferente.

**Tempo:** cerca de 50 minutos · **Você precisa de:** [Classes e objetos](01-classes.md) · **Ao final você vai saber:** criar uma classe que aproveita outra, reutilizar a classe-mãe com `super()`, e decidir quando herança é (e quando não é) uma boa ideia

## Por que importa

Às vezes você tem dois tipos de coisa quase iguais. Uma loja vende produtos, e alguns produtos são alimentos (têm data de validade) enquanto outros não são. Sem herança, você copiaria a classe `Produto` inteira para uma classe `Alimento` e teria que manter as duas cópias iguais para sempre. Com herança, `Alimento` reaproveita `Produto` e só acrescenta a data de validade. Você também vai ver herança o tempo todo em bibliotecas: muitas ferramentas pedem que você "crie uma classe que herda da nossa".

## Analogia

Pense numa **receita básica e suas variações**. Você tem uma receita de pão simples. Um pão com queijo é "pão simples, mais queijo". Ninguém reescreve a receita inteira do pão no cartão do pão com queijo: o cartão diz "siga a receita do pão simples, depois acrescente 100 g de queijo antes de assar".

Em Python, o pão simples é a **classe-mãe** (também chamada de *classe base* ou *superclasse*). O pão com queijo é a **classe-filha** (também chamada de *subclasse*). A filha **herda** tudo da mãe e depois acrescenta ou muda alguns passos.

Um teste rápido para saber se herança faz sentido: diga a frase "um(a) **filha** é um(a) **mãe**". "Pão com queijo é um pão": sim. "Alimento é um produto": sim. "Um carro é um motor": não (um carro **tem** um motor), então nada de herança aí.

## A ideia, passo a passo

### Uma classe-mãe

Vamos começar com um produto simples:

```python
class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def descrever(self):
        return f"{self.nome}: R$ {self.preco}"

caneta = Produto("caneta", 1.5)
print(caneta.descrever())
```

Saída:

```text
caneta: R$ 1.5
```

### Uma classe-filha

Para criar uma classe que herda, coloque o nome da mãe entre parênteses depois do nome da classe nova:

```python
class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def descrever(self):
        return f"{self.nome}: R$ {self.preco}"

class Alimento(Produto):
    pass

pao = Alimento("pão", 3.0)
print(pao.descrever())
```

Saída:

```text
pão: R$ 3.0
```

`class Alimento(Produto):` se lê como "Alimento é um tipo de Produto". O corpo é só `pass` (que quer dizer "nada aqui"), e mesmo assim `Alimento` já tem `__init__`, `nome`, `preco` e `descrever()`: herdou tudo.

### Acrescentando algo novo com `super().__init__`

Alimento precisa de um atributo a mais: a data de validade. A filha ganha o próprio `__init__` e, dentro dele, pede para a mãe fazer a parte dela primeiro:

```python
class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def descrever(self):
        return f"{self.nome}: R$ {self.preco}"

class Alimento(Produto):
    def __init__(self, nome, preco, validade):
        super().__init__(nome, preco)
        self.validade = validade

leite = Alimento("leite", 1.2, "2026-12-01")
print(leite.nome, leite.preco, leite.validade)
```

Saída:

```text
leite 1.2 2026-12-01
```

`super()` quer dizer "a classe-mãe". Então `super().__init__(nome, preco)` roda o `__init__` da mãe, que guarda `nome` e `preco`. Depois a filha guarda o que é novo. É o passo "siga a receita do pão simples, depois acrescente o queijo".

### Mudando um comportamento: sobrescrever

Se a filha escreve um método com o mesmo nome de um método da mãe, a versão da filha vence. Isso se chama **sobrescrever** (em inglês, *override*).

```python
class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def descrever(self):
        return f"{self.nome}: R$ {self.preco}"

class Alimento(Produto):
    def __init__(self, nome, preco, validade):
        super().__init__(nome, preco)
        self.validade = validade

    def descrever(self):
        return f"{self.nome}: R$ {self.preco} (validade {self.validade})"

itens = [Produto("caneta", 1.5), Alimento("leite", 1.2, "2026-12-01")]
for item in itens:
    print(item.descrever())
```

Saída:

```text
caneta: R$ 1.5
leite: R$ 1.2 (validade 2026-12-01)
```

Olhe o laço: ele chama `descrever()` em cada item sem se importar com a classe dele. Cada objeto responde do seu jeito. Essa é uma das ideias mais úteis de programar com objetos.

### Reaproveitando a mãe dentro da sobrescrita

A versão de `descrever` do `Alimento` repete o texto da mãe. Dá para reaproveitar com `super()` de novo:

```python
class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def descrever(self):
        return f"{self.nome}: R$ {self.preco}"

class Alimento(Produto):
    def __init__(self, nome, preco, validade):
        super().__init__(nome, preco)
        self.validade = validade

    def descrever(self):
        basico = super().descrever()
        return f"{basico} (validade {self.validade})"

print(Alimento("leite", 1.2, "2026-12-01").descrever())
```

Saída:

```text
leite: R$ 1.2 (validade 2026-12-01)
```

Agora, se você mudar o jeito como a mãe descreve os produtos, os alimentos mudam junto.

### Conferindo o tipo do objeto: `isinstance`

`isinstance(objeto, Classe)` responde `True` ou `False`: "este objeto é um tipo desta classe?". Um objeto da classe-filha também conta como da classe-mãe:

```python
class Produto:
    pass

class Alimento(Produto):
    pass

caneta = Produto()
leite = Alimento()
print(isinstance(leite, Alimento))
print(isinstance(leite, Produto))
print(isinstance(caneta, Alimento))
```

Saída:

```text
True
True
False
```

Leite é alimento, e alimento é produto, então leite também é produto. Uma caneta é produto, mas não é alimento.

Você vai usar `isinstance` principalmente ao capturar erros (todas as exceções são classes que herdam de `Exception`) e de vez em quando quando uma lista mistura tipos diferentes de objeto. Se você se pegar escrevendo muitos `if isinstance(...)`, normalmente é sinal de que deveria sobrescrever um método.

### Quando NÃO usar herança

Herança é poderosa, e quem está começando costuma usar demais. Prefira soluções simples:

- **Se só um valor muda, use um atributo, não uma subclasse.** Um café pequeno e um grande não são classes diferentes; são uma classe `Pedido` com um atributo `tamanho`.
- **Se é "tem um", e não "é um", guarde um objeto dentro do outro.** Um pedido tem um cliente; ele não é um cliente. Escreva `self.cliente = cliente`.
- **Mantenha raso.** Um nível (mãe e filha) costuma bastar. Cadeias longas (`A` → `B` → `C` → `D`) são difíceis de ler, porque para entender `D` você precisa ler as quatro classes.

Uma boa regra: comece sem herança. Acrescente só quando perceber duas classes que são cópias uma da outra com uma pequena diferença.

## Erros comuns

### Esquecer de chamar `super().__init__`

<!-- error -->
```python
class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

class Alimento(Produto):
    def __init__(self, nome, preco, validade):
        self.validade = validade

leite = Alimento("leite", 1.2, "2026-12-01")
print(leite.nome)
```

```text
AttributeError: 'Alimento' object has no attribute 'nome'
```

Quando a filha tem o próprio `__init__`, o `__init__` da mãe NÃO roda sozinho. Ninguém guardou `nome` e `preco`. Correção: acrescente `super().__init__(nome, preco)` como primeira linha do `__init__` da filha.

### Passar o `self` para o `super().__init__`

<!-- error -->
```python
class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

class Alimento(Produto):
    def __init__(self, nome, preco, validade):
        super().__init__(self, nome, preco)
        self.validade = validade

leite = Alimento("leite", 1.2, "2026-12-01")
```

```text
TypeError: Produto.__init__() takes 3 positional arguments but 4 were given
```

A mensagem diz: "recebe 3 argumentos, mas 4 foram passados". O `super()` já sabe com qual objeto está trabalhando, então o `self` é passado automaticamente. Escrever de novo manda um argumento a mais. Correção: `super().__init__(nome, preco)`.

### Usar herança para "tem um"

<!-- no-verify -->
```python
class Cliente:
    def __init__(self, nome):
        self.nome = nome

class Pedido(Cliente):   # um pedido NÃO é um cliente
    def __init__(self, nome, item):
        super().__init__(nome)
        self.item = item
```

Isso roda, mas o desenho está errado e vai confundir você mais tarde (um pedido tem telefone? histórico de compras?). Um pedido **tem** um cliente. Guarde o cliente como atributo:

```python
class Cliente:
    def __init__(self, nome):
        self.nome = nome

class Pedido:
    def __init__(self, cliente, item):
        self.cliente = cliente
        self.item = item

ana = Cliente("Ana")
pedido = Pedido(ana, "latte")
print(pedido.cliente.nome, pedido.item)
```

```text
Ana latte
```

## Exercícios

### Preveja a saída

#### Exercício 1: Quem responde?

```python
class Animal:
    def som(self):
        return "..."

class Cachorro(Animal):
    def som(self):
        return "Au au"

class Peixe(Animal):
    pass

for bicho in [Cachorro(), Peixe()]:
    print(bicho.som())
```

<details>
<summary>Ver resposta</summary>

```text
Au au
...
```

`Cachorro` sobrescreve `som`. `Peixe` não, então usa a versão da mãe.

</details>

#### Exercício 2: isinstance

```python
class Veiculo:
    pass

class Bicicleta(Veiculo):
    pass

bicicleta = Bicicleta()
carro = Veiculo()
print(isinstance(bicicleta, Veiculo), isinstance(carro, Bicicleta))
```

<details>
<summary>Ver resposta</summary>

```text
True False
```

Toda bicicleta é um veículo, mas nem todo veículo é uma bicicleta.

</details>

### Conserte o erro

#### Exercício 3: O título que sumiu

Isto deveria imprimir `Podcast: Papo de Café, 45 min`. Encontre e conserte o erro.

<!-- error -->
```python
class Midia:
    def __init__(self, titulo):
        self.titulo = titulo

class Podcast(Midia):
    def __init__(self, titulo, minutos):
        self.minutos = minutos

    def descrever(self):
        return f"Podcast: {self.titulo}, {self.minutos} min"

episodio = Podcast("Papo de Café", 45)
print(episodio.descrever())
```

```text
AttributeError: 'Podcast' object has no attribute 'titulo'
```

<details>
<summary>Ver resposta</summary>

```python
class Midia:
    def __init__(self, titulo):
        self.titulo = titulo

class Podcast(Midia):
    def __init__(self, titulo, minutos):
        super().__init__(titulo)
        self.minutos = minutos

    def descrever(self):
        return f"Podcast: {self.titulo}, {self.minutos} min"

episodio = Podcast("Papo de Café", 45)
print(episodio.descrever())
```

```text
Podcast: Papo de Café, 45 min
```

O `__init__` da filha precisa chamar o da mãe com `super().__init__(titulo)`.

</details>

### Escreva você

#### Exercício 4: Funcionários e gerentes

Escreva uma classe `Funcionario` com `nome` e `salario`, e um método `anual()` que devolve `salario * 12`. Depois escreva `Gerente(Funcionario)`, que também recebe um `bonus` e sobrescreve `anual()` para devolver o valor anual da mãe mais o bônus. Imprima o valor anual de um funcionário com salário 3000 e de um gerente com salário 5000 e bônus 10000.

<details>
<summary>Dica</summary>

Dentro de `Gerente.anual`, use `super().anual()` para pegar o valor anual normal.

</details>

<details>
<summary>Ver resposta</summary>

```python
class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = salario

    def anual(self):
        return self.salario * 12

class Gerente(Funcionario):
    def __init__(self, nome, salario, bonus):
        super().__init__(nome, salario)
        self.bonus = bonus

    def anual(self):
        return super().anual() + self.bonus

print(Funcionario("Bia", 3000).anual())
print(Gerente("Caio", 5000, 10000).anual())
```

```text
36000
70000
```

</details>

#### Exercício 5: Herdar ou não?

Para cada par, decida: o segundo deveria ser uma subclasse do primeiro, um atributo dele, ou nenhum dos dois? Responda com uma frase.

1. `Livro` e `LivroDigital`
2. `Carro` e `Roda`
3. `Cafe` e `CafeGrande`

<details>
<summary>Ver resposta</summary>

1. **Subclasse.** Um livro digital é um livro, com coisas a mais, como o tamanho do arquivo.
2. **Atributo.** Um carro tem rodas; uma roda não é um carro. Use `self.rodas = [...]`.
3. **Nenhum dos dois.** Um café grande é a mesma coisa com outro valor. Use uma classe `Cafe` só, com um atributo `tamanho`.

</details>

## Revisão

#### Revisão 1: Classes (aula anterior)

O que este código imprime?

```python
class Luminaria:
    def __init__(self):
        self.ligada = False

    def alternar(self):
        self.ligada = not self.ligada

luminaria = Luminaria()
luminaria.alternar()
luminaria.alternar()
luminaria.alternar()
print(luminaria.ligada)
```

<details>
<summary>Ver resposta</summary>

```text
True
```

Cada `alternar()` inverte o valor: False → True → False → True.

</details>

#### Revisão 2: Módulos (módulo 07)

Você tem um arquivo `loja.py` com uma classe `Produto` dentro. Escreva a linha que importa a classe em outro arquivo da mesma pasta.

<details>
<summary>Ver resposta</summary>

<!-- no-verify -->
```python
from loja import Produto
```

`loja` é o nome do arquivo sem o `.py`; `Produto` é o nome que está dentro dele.

</details>

## Resumo

- `class Filha(Mae):` cria uma classe que herda tudo de `Mae`.
- No `__init__` da filha, chame `super().__init__(...)` primeiro, para a mãe guardar a parte dela.
- Escrever na filha um método com o mesmo nome **sobrescreve** a versão da mãe; `super().metodo()` reaproveita a versão original.
- `isinstance(objeto, Classe)` confere o tipo de um objeto; um objeto da filha também conta como da mãe.
- Use herança só para "é um". Para "tem um", guarde um objeto como atributo. Na dúvida, mantenha simples.

## Se você travar

- **`AttributeError: '...' object has no attribute 'nome'`** numa classe-filha normalmente quer dizer que o `__init__` da filha esqueceu o `super().__init__(...)`.
- **`TypeError: ... takes 3 positional arguments but 4 were given`** depois de `super().__init__(self, ...)`: tire o `self`, o `super()` passa ele para você.
- Na dúvida se deve herdar? Diga em voz alta a frase "uma *filha* é uma *mãe*". Se soar errado, use um atributo.
- Ainda sem saída? Veja [Quando você travar](../00-conheca-seu-computador/06-quando-voce-travar.md).

## Checkpoint

Você pode seguir para a próxima aula se consegue:

- [ ] Escrever uma classe-filha cujo `__init__` chama `super().__init__(...)` e acrescenta um atributo
- [ ] Sobrescrever um método e reaproveitar a versão da mãe com `super()`
- [ ] Dar um exemplo de "é um" (herança) e um de "tem um" (atributo)

<!-- nav:start -->

---

[← Anterior: Classes e objetos](01-classes.md) · [Índice](../README.md) · [Próxima: 09 · Bancos de dados →](../09-bancos-de-dados/README.md)

<!-- nav:end -->
