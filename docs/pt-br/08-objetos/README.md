# 08 · Objetos

Até agora, seus programas guardam dados em variáveis, listas e dicionários, e guardam comportamento em funções. Isso funciona, mas, conforme o programa cresce, os dados e as funções que trabalham com eles vão se afastando. Neste módulo você aprende a mantê-los juntos, em **objetos**.

Numa oficina, cada peça na prateleira carrega a própria história: do que é feita, em que etapa está, o que pode acontecer com ela em seguida. Objetos funcionam do mesmo jeito. É assim que a maioria dos programas Python de verdade é organizada, e é assim que o projeto final representa uma peça de cerâmica: um objeto que sabe o próprio nome, a argila, a etapa atual e como passar para a próxima etapa.

## O que você vai aprender

- O que é uma classe e o que é um objeto
- Como dar dados (atributos) e comportamento (métodos) a um objeto
- Como fazer um objeto aparecer de um jeito legível no `print`
- Como proteger um objeto de mudanças inválidas com `raise`
- Como salvar um objeto como dicionário (e JSON) e carregá-lo de volta
- Quando usar uma classe e quando um dicionário simples basta
- Como uma classe pode aproveitar outra (herança), e quando não fazer isso

## Aulas, em ordem

| # | Aula | Tempo |
|---|---|---|
| 1 | [Classes e objetos](01-classes.md): classes, objetos, atributos, métodos, uma etapa que só anda para frente | cerca de 90 min |
| 2 | [Herança](02-heranca.md): subclasses, `super()`, sobrescrita, `isinstance` | cerca de 50 min |

O módulo inteiro leva cerca de **2 horas e 20 minutos**. Se preferir, divida em duas ou três sessões: pare depois de *Métodos que mudam o objeto* e continue em outro dia.

## Você pode seguir para o próximo módulo quando consegue...

- [ ] Explicar a diferença entre classe e objeto com uma analogia sua
- [ ] Escrever uma classe com `__init__`, dois atributos e um método, sem consultar
- [ ] Explicar o que é `self` em uma frase
- [ ] Fazer um método recusar uma mudança inválida com `raise ValueError(...)`
- [ ] Converter um objeto em dicionário e criar um objeto a partir de um dicionário
- [ ] Dizer quando você NÃO usaria herança

<!-- nav:start -->

---

[← Anterior: Testes](../07-organizando-o-codigo/04-testes.md) · [Índice](../README.md) · [Próxima: Classes e objetos →](01-classes.md)

<!-- nav:end -->
