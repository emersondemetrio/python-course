# 08 · Objects

So far, your programs keep data in variables, lists and dictionaries, and keep behavior in functions. That works, but as a program grows, the data and the functions that work on it drift apart. In this module you learn to keep them together, in **objects**.

In a workshop, every piece on the shelf carries its own story: what it is made of, what stage it is in, what can happen to it next. Objects work the same way. They are how most real Python programs are organized, and they are how the final project represents a ceramic piece: one object that knows its name, its clay, its current stage, and how to move to the next stage.

## What you will learn

- What a class is, and what an object is
- How to give an object data (attributes) and behavior (methods)
- How to make an object print nicely
- How to protect an object from invalid changes with `raise`
- How to save an object as a dictionary (and JSON) and load it back
- When to use a class and when a simple dictionary is enough
- How one class can build on another (inheritance), and when not to do that

## Lessons, in order

| # | Lesson | Time |
|---|---|---|
| 1 | [Classes and objects](01-classes.md): classes, objects, attributes, methods, a status that only moves forward | about 90 min |
| 2 | [Inheritance](02-inheritance.md): subclasses, `super()`, overriding, `isinstance` | about 50 min |

The whole module takes about **2 hours and 20 minutes**. Split it across two or three sittings if you prefer: stop after *Methods that change the object* and continue another day.

## You are ready for the next module when you can...

- [ ] Explain the difference between a class and an object with your own analogy
- [ ] Write a class with `__init__`, two attributes and one method, without looking
- [ ] Explain what `self` is in one sentence
- [ ] Make a method refuse an invalid change using `raise ValueError(...)`
- [ ] Convert an object to a dictionary and create an object from a dictionary
- [ ] Say when you would NOT use inheritance

<!-- nav:start -->

---

[← Previous: Testing](../07-organizing-code/04-testing.md) · [Index](../README.md) · [Next: Classes and objects →](01-classes.md)

<!-- nav:end -->
