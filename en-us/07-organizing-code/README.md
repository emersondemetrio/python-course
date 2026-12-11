# 07 · Organizing code

In a growing workshop, there comes a time to organize the workbench: every tool in its place, a notebook with the recipes that worked, and the habit of testing each material before using it on an important piece. This module is that tidying up, for code.

Your programs are getting bigger. When everything lives in one long file, it gets hard to find things, hard to change one part without breaking another, and hard to know if it still works. This module is about the habits that professional programmers use to keep code under control: splitting it into files, handling errors on purpose, testing it automatically, and installing other people's code safely.

None of these topics adds a new "power" to your programs. They make your programs easier to grow, and that is what separates a script from a project.

## What you will learn

- How to split your code into several files (**modules**) and folders (**packages**), and import between them.
- How to handle errors on purpose with `try` and `except`, and how to signal errors with `raise`.
- How to create a project, install libraries and run your code with **uv**, and keep your code clean with **ruff**.
- How to write small programs that check your other programs (**tests**), and run them with `pytest`.

## Lessons, in order

| # | Lesson | Time |
|---|---|---|
| 1 | [Modules](01-modules.md) | about 50 min |
| 2 | [Exceptions](02-exceptions.md) | about 50 min |
| 3 | [uv and ruff](03-uv-and-ruff.md) | about 60 min |
| 4 | [Testing](04-testing.md) | about 60 min |

The whole module takes about **4 hours**. The uv and ruff lesson has a lot to do in the terminal: save some unhurried time for it.

The uv and ruff lesson comes before testing on purpose: `pytest` is a library, and uv is how you install it.

## You are ready for the next module when you

- [ ] can move a function to another file and import it with `from file import function`.
- [ ] can explain what `if __name__ == "__main__":` is for.
- [ ] can catch a specific error, like `ValueError`, without hiding all the others.
- [ ] can use `raise` in your own function and explain why it is better than returning a fake value.
- [ ] can write a test file with two or three tests and run it with `pytest`.
- [ ] can create a project with `uv init`, add a library with `uv add`, run code with `uv run`, and check and format it with ruff.

<!-- nav:start -->

---

[← Previous: Comprehensions](../06-data-structures/04-comprehensions.md) · [Index](../README.md) · [Next: Modules →](01-modules.md)

<!-- nav:end -->
