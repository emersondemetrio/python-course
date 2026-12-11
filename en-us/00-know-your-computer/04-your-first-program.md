# Your first program

> **In one sentence:** you write instructions in a `.py` file, save it, and ask Python to run it from the terminal; Python reads the file one line at a time, from top to bottom.

**Time:** about 40 minutes · **You need:** [Installing Python and an editor](03-installing-python-and-an-editor.md) · **You will be able to:** create, save and run a Python file, use the interactive mode for quick tests, write comments, and read a simple error message

## Why it matters

Before learning *what* to write, you need to know *where* to write it, how to run it, and what to do when Python complains. These three things happen in every single exercise of this course, so it's worth getting comfortable with them now.

## Analogy

Think of a recipe and a cook.

- The **recipe** is your `.py` file: a list of instructions written in a language the cook understands.
- The **cook** is the Python **interpreter**: a program that reads the recipe line by line and does what it says.

Writing a recipe doesn't make dinner. Someone has to read it and cook. In the same way, **writing code doesn't run it**. You have to ask Python to read the file.

And if the recipe says "add 2 cups of slat", the cook stops and says "I don't know what slat is". That is an **error message**. It's not an insult, it's the cook telling you exactly where they got confused.

## The idea, step by step

### Python is a language and a program

The word "Python" means two things:

- A **programming language**: a set of words and rules to write instructions.
- A **program** installed on your computer, called the **interpreter**, that reads those instructions and runs them.

When you type `python` in the terminal, you are starting the interpreter.

### Create your first file

1. Open your `Projects` folder in the editor (**File → Open Folder**).
2. In the Explorer panel on the left, hover over the folder name and click the **New File** icon (a page with a `+`). Or use **File → New File**.
3. Name it `hello.py` and press Enter.
4. Type this line in the file:

```python
print("Hello, world!")
```

Output:

```text
Hello, world!
```

`print` is an instruction that shows something on the screen. The text goes inside parentheses and quotes.

The `.py` at the end of the name is the **extension** (you saw these in [Files and folders](01-files-and-folders.md)). It tells the computer and your editor that this is a Python file.

### Save, then run

Typing in the editor changes the file **only in the editor's memory** until you save it. A white dot on the tab, next to the file name, means "there are unsaved changes".

1. Save with **Ctrl + S** (Cmd + S on macOS). The white dot disappears.
2. Open the built-in terminal (**Ctrl + `**). It starts in the folder you opened.
3. Run the file by typing `python` followed by the file name:

```powershell
PS C:\Users\ana\Projects> python hello.py
Hello, world!
```

On macOS and Linux, type `python3 hello.py`.

Congratulations: that's your first program. If you forget to save, Python runs the **old** version of the file, and you will wonder why your change "didn't work".

> Later, in module 07, you will meet a tool called **uv** and run files with `uv run hello.py`. The idea is exactly the same.

### Top to bottom, one line at a time

Python reads your file from the first line to the last, in order.

```python
print("Wedge the clay")
print("Shape the bowl")
print("Fire it in the kiln")
```

Output:

```text
Wedge the clay
Shape the bowl
Fire it in the kiln
```

Change the order of the lines, and the order of the output changes too.

### The interactive mode (REPL)

If you type `python` **without** a file name, Python opens its **interactive mode**, also called the **REPL** (Read, Evaluate, Print, Loop). It reads one line, runs it, shows the result, and waits for the next one.

```console
PS C:\Users\ana> python
Python 3.15.0 ... on win32
Type "help", "copyright", "credits" or "license" for more information.
>>> 2 + 3
5
>>> print("Hi")
Hi
>>> exit()
PS C:\Users\ana>
```

The `>>>` is Python's own prompt. It means "type a Python line".

| | REPL (`python`) | File (`python hello.py`) |
|---|---|---|
| Good for | Quick experiments, checking one thing | Real programs |
| Code is saved? | No, it disappears when you exit | Yes, it's in the file |
| How to leave | `exit()` | It ends by itself |

In this course you will mostly write **files**. Use the REPL as a scratch pad.

### Syntax: the grammar of Python

**Syntax** is the set of rules for how code must be written: where the parentheses go, where the quotes go, which words are special. Python is strict about it. A missing quote or parenthesis means Python can't even start running your file.

```python
print("Coffee")
print("Tea")
```

Output:

```text
Coffee
Tea
```

Every opening `(` needs a closing `)`. Every opening `"` needs a closing `"`.

### Comments: notes for humans

A line that starts with `#` is a **comment**. Python ignores it completely. Comments are notes for you and for other people reading the code.

```python
# This program greets the person using it
print("Good morning!")  # a comment can also go at the end of a line
```

Output:

```text
Good morning!
```

The colors your editor uses for comments are only there to help you read. They don't change what the code does.

### Reading an error message

When something is wrong, Python stops and shows an error. It looks scary, but it follows a pattern:

```text
Traceback (most recent call last):
  File "C:\Users\ana\Projects\hello.py", line 2, in <module>
    pront("Hello")
    ^^^^^
NameError: name 'pront' is not defined. Did you mean: 'print'?
```

Read it **from the bottom up**:

1. **Last line:** the type of error (`NameError`) and a description. Python even suggests the fix here: "Did you mean: 'print'?"
2. **Above it:** the line of code that caused the problem, with `^^^^^` pointing to the exact spot.
3. **Above that:** the file name and the **line number** (`line 2`).

Errors are information, not failure. Every programmer sees dozens of them every day. Lesson 6, [When you get stuck](06-when-you-get-stuck.md), goes deeper.

## Common mistakes

### Forgetting to close the quotes

<!-- error -->
```python
print("Hello)
```

```text
SyntaxError: unterminated string literal (detected at line 1)
```

**Why:** the text started with `"` but never ended, so Python doesn't know where the text stops.

**Fix:** close the quotes.

```python
print("Hello")
```

```text
Hello
```

### Forgetting to close the parenthesis

<!-- error -->
```python
print("Hello"
```

```text
SyntaxError: '(' was never closed
```

**Why:** every `(` needs a matching `)`.

**Fix:** `print("Hello")`.

### A typo in a name

<!-- error -->
```python
pront("Hello")
```

```text
NameError: name 'pront' is not defined. Did you mean: 'print'?
```

**Why:** Python only knows the words it knows. `pront` means nothing to it.

**Fix:** read the suggestion in the last line, and write `print`.

### Capital letters

<!-- error -->
```python
Print("Hello")
```

```text
NameError: name 'Print' is not defined. Did you mean: 'print'?
```

**Why:** Python is **case sensitive**: `Print` and `print` are different names.

**Fix:** use lowercase, `print`.

### Running a file from the wrong folder

```powershell
PS C:\Users\ana> python hello.py
python: can't open file 'C:\\Users\\ana\\hello.py': [Errno 2] No such file or directory
```

**Why:** you are in `C:\Users\ana`, but the file is in `C:\Users\ana\Projects`. Python looks for the file in the folder the terminal is in.

**Fix:** go to the right folder first (`cd Projects`), then run `python hello.py`.

### Typing `python` alone and getting stuck

```console
PS C:\Users\ana\Projects> python
Python 3.15.0 ...
>>>
```

**Why:** without a file name, Python opens the REPL. Your file didn't run.

**Fix:** type `exit()` and press Enter to leave, then run `python hello.py`.

### Running before saving

You change `print("Hello")` to `print("Goodbye")`, run the file, and still see `Hello`.

**Why:** the change wasn't saved. Look for the white dot on the editor tab.

**Fix:** Ctrl + S, then run again.

## Exercises

### Predict the output

#### Exercise 1: Order matters

What does this print?

```python
print("Lunch")
print("Breakfast")
print("Dinner")
```

<details>
<summary>Show answer</summary>

```text
Lunch
Breakfast
Dinner
```

Python runs the lines in the order they are written, not in the order that makes sense to us.

</details>

#### Exercise 2: Comments

What does this print?

```python
# print("one")
print("two")
# print("three")
print("four")
```

<details>
<summary>Show answer</summary>

```text
two
four
```

Lines starting with `#` are comments, so Python skips them.

</details>

#### Exercise 3: Reading an error

Look at this error:

```text
Traceback (most recent call last):
  File "C:\Users\ana\Projects\shop.py", line 4, in <module>
    prnt("Milk")
    ^^^^
NameError: name 'prnt' is not defined. Did you mean: 'print'?
```

In which file is the problem, on which line, and how do you fix it?

<details>
<summary>Show answer</summary>

- File: `shop.py`
- Line: 4
- Fix: change `prnt` to `print`.

Reading from the bottom up gives you everything you need.

</details>

### Fix the bug

#### Exercise 4: Three small problems

This file has three mistakes, one per line. Fix them.

<!-- no-verify -->
```python
print("Apples)
Print("Bananas")
print("Cherries"
```

<details>
<summary>Show answer</summary>

```python
print("Apples")
print("Bananas")
print("Cherries")
```

Output:

```text
Apples
Bananas
Cherries
```

Line 1 was missing the closing quote, line 2 had a capital `P`, line 3 was missing the closing parenthesis. Python stops at the **first** error it finds, so you would see these errors one at a time.

</details>

### Write it

#### Exercise 5: About me

Create a file called `about_me.py` that prints three lines: your name, your city, and your favorite food. Add a comment at the top explaining what the program does. Then run it from the terminal.

<details>
<summary>Show answer</summary>

```python
# Prints a short introduction about me
print("My name is Ana")
print("I live in Lisbon")
print("I love pasta")
```

Output:

```text
My name is Ana
I live in Lisbon
I love pasta
```

To run it: save with Ctrl + S, make sure the terminal is in the file's folder, and type `python about_me.py`.

</details>

#### Exercise 6: REPL vs file

1. Open the REPL (type `python` alone) and calculate `7 * 6`. Then leave the REPL.
2. Create a file `multiply.py` with `print(7 * 6)` and run it.

What is the difference between what you had to type in each case?

<details>
<summary>Show answer</summary>

In the REPL:

```console
>>> 7 * 6
42
>>> exit()
```

In the file:

```python
print(7 * 6)
```

```text
42
```

The REPL shows the result of an expression automatically. In a file, nothing is shown unless you use `print`. Also, the REPL code is gone after `exit()`, while the file stays saved.

</details>

## Review

#### Review 1: From the terminal

You are in `C:\Users\ana` and your file `hello.py` is in `C:\Users\ana\Projects`. Write the two commands to run it.

<details>
<summary>Show answer</summary>

```powershell
cd Projects
python hello.py
```

See [The terminal](02-the-terminal.md) if this was hard.

</details>

#### Review 2: Not recognized

You type `python hello.py` and the terminal says `The term 'python' is not recognized`. Is the problem in your file?

<details>
<summary>Show answer</summary>

No. The terminal can't find the Python program itself. The problem is the **PATH**. Your file was never even opened. See [Installing Python and an editor](03-installing-python-and-an-editor.md).

</details>

## Recap

- Python is a **language** and also a **program** (the interpreter) that runs `.py` files.
- **Writing is not running.** Save with Ctrl + S, then run with `python file.py` from the file's folder.
- Python reads the file **top to bottom**, one line at a time.
- `python` alone opens the **REPL** (`>>>`), good for quick experiments. Leave with `exit()`.
- Read errors **from the bottom up**: error type, the line of code, the line number.

## If you get stuck

- **"can't open file ... No such file or directory":** the terminal is in a different folder than your file. Run `pwd` and `ls`, then `cd` to the right folder.
- **Your change "doesn't work":** look for the white dot on the tab. Save and run again.
- **`SyntaxError`:** look for a missing `"` or `)` on the line Python points to, or on the line just before it.
- For a general method, see [When you get stuck](06-when-you-get-stuck.md).

## Checkpoint

You are ready for the next lesson if you can:

- [ ] Create a new `.py` file in the editor, save it, and run it from the built-in terminal.
- [ ] Explain why a change might not appear when you run the file.
- [ ] Point at the error type and the line number in an error message.

<!-- nav:start -->

---

[← Previous: Installing Python and an editor](03-installing-python-and-an-editor.md) · [Index](../README.md) · [Next: Good habits →](05-good-habits.md)

<!-- nav:end -->
