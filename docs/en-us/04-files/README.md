# 04 · Files

Every workshop keeps a notebook: which clay was used, what went into the kiln, what came out. Until now, everything your programs knew disappeared the moment they finished. In this module your programs get their own notebook: they will save text into files and read it back later, even after you close the terminal or turn off the computer.

## What you will learn

- The difference between a file **name** (a string) and the **file itself**
- How to open a file with `open` and `with`
- The three main modes: read (`"r"`), write (`"w"`) and append (`"a"`)
- How to read a whole file, or one line at a time
- How to write text and why you need `"\n"`
- What to do when the file does not exist yet
- How to build a complete program out of small functions and a `main()`

## Lessons (in order)

| # | Lesson | Time |
|---|---|---|
| 1 | [Files](01-files.md): opening, reading and writing files | about 60 min |
| 2 | [Project: Quick Notes](02-project-notebook.md): a program that saves your notes in a file | about 60 to 90 min |

The whole module takes 2 to 3 study sessions of about 1 hour. Take a break between the two lessons: the project is easier with the first lesson fresh but rested.

## Before you start

You should be comfortable with:

- variables and f-strings ([First steps](../01-first-steps/README.md))
- lists and `for` loops ([Decisions and loops](../02-decisions-and-loops/README.md))
- writing and calling functions with parameters and `return` ([Functions](../03-functions/README.md))

If any of these feels shaky, go back to it first. Files use all of them.

## You are ready for the next module when you can...

- [ ] Explain, in your own words, why `name = "notes.txt"` does not open anything
- [ ] Open a file with `with open(...) as file:` without looking it up
- [ ] Say which mode to use to **add** a line without deleting what is already there
- [ ] Read a file and print each line numbered, starting from 1
- [ ] Explain why lines get "glued together" when you forget `"\n"`
- [ ] Finish the notes program from [Project: Quick Notes](02-project-notebook.md) and explain what `main()` does

<!-- nav:start -->

---

[← Previous: Reading errors: Python is trying to help](../03-functions/03-reading-errors.md) · [Index](../README.md) · [Next: Files →](01-files.md)

<!-- nav:end -->
