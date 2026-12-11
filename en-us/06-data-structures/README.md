# 06 · Data structures

Every workshop has its shelves and drawers: each material in its place, labeled, so you can find it at the right moment. This module is about Python's shelves.

So far you have stored information in single variables and in lists. Lists are great for "a bunch of things in order", but real data usually has more shape. A recipe has a name, a time and a list of ingredients. A contact has a name, a phone and an email. In this module you learn the tools Python gives you to store data with shape, and how to save that data to a file in a format that other programs understand.

## What you will learn

- How to store information as **key and value** pairs (dictionaries).
- How to use **tuples** for small groups of values that do not change.
- How to use **sets** to remove duplicates and compare groups.
- How to save and load your data as **JSON**, the most common data format on the internet.
- How to build a new list from an old one in a single line (**comprehensions**).

## Lessons, in order

| # | Lesson | Time |
|---|---|---|
| 1 | [Dictionaries](01-dictionaries.md) | about 60 min |
| 2 | [Tuples and sets](02-tuples-and-sets.md) | about 45 min |
| 3 | [JSON](03-json.md) | about 50 min |
| 4 | [Comprehensions](04-comprehensions.md) | about 40 min |

The whole module takes about **3 to 4 hours**. It does not have to be one day: one lesson a day is great.

Take your time with dictionaries. They are the most important topic of this module, and you will use them in every module that follows.

## You are ready for the next module when you

- [ ] can create a dictionary, read a value, add a new key and change an existing one.
- [ ] can explain the difference between `contacts["Ana"]` and `contacts.get("Ana")`.
- [ ] can loop over a dictionary with `.items()` and print every key and value.
- [ ] can count how many times each word appears in a list, using a dictionary.
- [ ] can store a list of records (a list of dictionaries) and find one by name.
- [ ] can save a list of dictionaries to a `.json` file and load it back.
- [ ] can turn a `for` loop with `.append()` into a list comprehension, and back.

<!-- nav:start -->

---

[← Previous: Markdown](../05-git-and-github/03-markdown.md) · [Index](../README.md) · [Next: Dictionaries →](01-dictionaries.md)

<!-- nav:end -->
