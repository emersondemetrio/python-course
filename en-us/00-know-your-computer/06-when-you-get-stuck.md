# When you get stuck

> **In one sentence:** getting stuck is a normal part of programming, and a simple method (read the error, look inside your code, explain it, search, ask well, rest) gets you unstuck without anyone next to you.

**Time:** about 30 minutes · **You need:** [Good habits](05-good-habits.md) · **You will be able to:** read an error message from the bottom up, recognize the six most common beginner errors, and use search and AI to understand a problem without getting the answer handed to you

## Why it matters

Studying alone, there is nobody to look over your shoulder when something breaks. That's fine: professional programmers also spend a big part of their day stuck, and what makes them good isn't that they never get stuck, it's that they have a **method** for getting unstuck. This lesson gives you that method. Every lesson of the course links back here.

## Analogy

When a piece cracks in the kiln, a potter doesn't throw away the craft. They look at the crack: where it is, what shape it has. A crack at the base says one thing (uneven thickness), a crack at the rim says another (dried too fast). The crack is information.

An error message is the crack in your code. It tells you where and, very often, why.

## The idea, step by step

### The method, in six steps

When something doesn't work, go through these steps in order. Most problems are solved at step 1 or 2.

1. **Read the error, from the bottom up.**
2. **Look inside:** use `print` to see what your code is really doing.
3. **Explain it out loud**, line by line (the rubber duck).
4. **Search** the exact error message.
5. **Ask an AI to explain**, not to fix.
6. **Take a break**, then come back.

### Step 1: Read the error from the bottom up

A Python error message is called a **traceback**. It always has the same shape:

```text
Traceback (most recent call last):
  File "C:\Users\ana\Projects\shop.py", line 3, in <module>
    print("Total: " + 3)
          ~~~~~~~~~~^~~
TypeError: can only concatenate str (not "int") to str
```

Read it **from the bottom up**:

1. **The last line** is the most important: the **type** of error (`TypeError`) and a **description**.
2. **Just above it:** the line of code that failed, often with `^` or `~` marks pointing at the exact spot.
3. **Above that:** the **file** and the **line number** (`line 3`).

Then go to that line in your editor. The problem is on that line or, sometimes, on the line just before it.

Don't panic at long tracebacks. You will see them in later modules, with many lines. The rule is the same: last line first, then find the line number that points to **your** file.

### The six most common errors

You will meet these again and again. Some use things you'll learn in the next modules: read them now, and come back to this page when you meet them.

#### SyntaxError: Python can't understand what you wrote

<!-- error -->
```python
print("Hello)
```

```text
SyntaxError: unterminated string literal (detected at line 1)
```

Something breaks the grammar of Python: a missing quote, parenthesis or colon. **Look for:** what's missing on that line, or the line before.

#### NameError: Python doesn't know that name

<!-- error -->
```python
pront("Hello")
```

```text
NameError: name 'pront' is not defined. Did you mean: 'print'?
```

A typo, a capital letter where there shouldn't be one, or a name used before it was created. **Look for:** the spelling. Python often suggests the right name.

#### IndentationError: the spaces at the start of a line are wrong

<!-- error -->
```python
    print("Hi")
```

```text
IndentationError: unexpected indent
```

In Python, the spaces at the start of a line (the **indentation**) have meaning, as you will see in module 02. Here a line starts with spaces for no reason. **Look for:** lines that don't line up with the ones around them.

#### TypeError: mixing things that don't go together

<!-- error -->
```python
print("Cups: " + 3)
```

```text
TypeError: can only concatenate str (not "int") to str
```

You tried to combine two kinds of values that don't combine, here text and a number. You will learn about kinds of values (**types**) in module 01. **Look for:** what kind of value each part is.

#### ValueError: right kind, wrong value

<!-- error -->
```python
int("ten")
```

```text
ValueError: invalid literal for int() with base 10: 'ten'
```

`int` turns text into a number, but only text made of digits, like `"10"`. `"ten"` is text, but not a number Python can read. **Look for:** the actual value that arrived. `print` it.

#### FileNotFoundError: the file isn't where Python is looking

<!-- error -->
```python
open("glazes.txt")
```

```text
FileNotFoundError: [Errno 2] No such file or directory: 'glazes.txt'
```

You will open files in module 04. This error means Python looked for the file in the folder the terminal is in, and it wasn't there. **Look for:** a typo in the name, or the terminal being in a different folder (`pwd`).

### Step 2: Look inside with `print`

Often there's no error, but the result is wrong. Then you need to see what your code is really doing. The simplest tool: add `print` lines to show values along the way.

```python
price = 12
quantity = 3
print("price is", price)
print("quantity is", quantity)
print("total is", price * quantity)
```

Output:

```text
price is 12
quantity is 3
total is 36
```

When one of those lines shows something you didn't expect, you've found where the problem starts. Remove the extra prints when you're done.

### Step 3: The rubber duck

Programmers have a famous trick: explain your code, line by line, out loud, to a rubber duck (or a plant, or a mug). "This line creates the price. This line... wait, this line uses the wrong name."

It sounds silly, but it works. Explaining forces you to read what is **really** written, not what you **think** you wrote.

### Step 4: Search the exact error

Copy the **last line** of the error and paste it into a search engine, with the word "python":

```text
python TypeError: can only concatenate str (not "int") to str
```

Remove the parts that belong only to you (your file names, your variable names). Someone has had the same error before you, guaranteed. Look for answers that **explain** why it happens, not just code to copy.

### Step 5: Ask an AI to explain, not to fix

AI assistants (like Claude or ChatGPT) are great tutors, if you use them as tutors. If you ask "fix my code", you get working code and learn nothing. Ask them to **explain** instead.

Good questions:

```text
I'm learning Python and I'm a beginner. I got this error:
TypeError: can only concatenate str (not "int") to str
Explain what it means in simple words. Don't fix my code, I want to fix it myself.
```

```text
Here is my code and what I expected it to print. It prints something else.
Give me a hint about where to look, but not the answer.
```

```text
I just learned about the terminal. Ask me 3 questions to check if I understood it.
```

Always say you are a beginner, paste the exact error, and say what you expected. And remember: AI can be wrong. If an explanation doesn't make sense, ask again in a different way, or check it against the lesson.

### Step 6: Take a break

If you have been stuck for more than 20 or 30 minutes, stop. Walk, drink water, do something else. Your brain keeps working on the problem in the background, and very often the answer appears as soon as you sit down again. This isn't giving up, it's part of the method.

## Common mistakes

### Reading only the first line of the traceback

The first line is always `Traceback (most recent call last):`. It says nothing about your problem.

**Fix:** start from the **last** line.

### Changing many things at once

You try five fixes at the same time. Now it works, but you don't know which fix mattered, or it breaks in a new way.

**Fix:** change **one** thing, run, look at the result. Then the next.

### Copying code you don't understand

You paste an answer from the internet or an AI. It works today. Next week, a similar problem appears and you're back to zero.

**Fix:** before pasting, make sure you can explain each line. If you can't, ask for an explanation first.

## Exercises

### Predict the output

#### Exercise 1: Which error?

Without running it, which type of error will each one give?

<!-- no-verify -->
```python
print("Clay"
```

<!-- no-verify -->
```python
Print("Clay")
```

<!-- no-verify -->
```python
print("Bowls: " + 4)
```

<details>
<summary>Show answer</summary>

1. `SyntaxError`: the parenthesis is never closed.
2. `NameError`: `Print` with a capital P doesn't exist.
3. `TypeError`: you can't join text and a number with `+`.

</details>

#### Exercise 2: Where is the problem?

```text
Traceback (most recent call last):
  File "C:\Users\ana\Projects\studio.py", line 7, in <module>
    print("Pieces: " + 12)
          ~~~~~~~~~~~^~~~
TypeError: can only concatenate str (not "int") to str
```

Which file, which line, and what kind of problem?

<details>
<summary>Show answer</summary>

- File: `studio.py`
- Line: 7
- Problem: a `TypeError`, text and a number joined with `+`.

</details>

### Fix the bug

#### Exercise 3: Look inside

This program should print the total weight of clay for 4 bowls of 350 grams each, but the result looks wrong. Add `print` lines to find out why, then fix it.

<!-- no-verify -->
```python
bowls = 4
grams_per_bowl = 350
total = bowls + grams_per_bowl
print("Total grams:", total)
```

<details>
<summary>Hint</summary>

Print `bowls`, `grams_per_bowl` and `total` separately. Which one is not what you expected? Look at the operation that creates it.

</details>

<details>
<summary>Show answer</summary>

```python
bowls = 4
grams_per_bowl = 350
total = bowls * grams_per_bowl
print("Total grams:", total)
```

Output:

```text
Total grams: 1400
```

The program used `+` (add) instead of `*` (multiply), so it printed 354. There was no error message: the code was valid, just wrong. That's exactly when printing values helps.

</details>

### Write it

#### Exercise 4: Write a good question

You ran this and got an error:

<!-- no-verify -->
```python
print("Hello, world!"
```

Write the message you would send to an AI to **understand** the error, without asking it to fix the code.

<details>
<summary>Show answer</summary>

One good version:

```text
I'm a beginner learning Python. I ran this line:
print("Hello, world!"
and got: SyntaxError: '(' was never closed
What does this error mean? Please explain it, but don't give me the corrected line.
```

It says you're a beginner, shows the exact code and the exact error, and asks for an explanation instead of a fix.

</details>

## Review

#### Review 1: Wrong folder

You run `python hello.py` and get `can't open file ... No such file or directory`. Which two terminal commands help you find out why?

<details>
<summary>Show answer</summary>

`pwd` (where am I?) and `ls` (what is here?). See [The terminal](02-the-terminal.md).

</details>

#### Review 2: Not saved

You fixed a bug, ran the program, and got the same error again. What's the first thing to check?

<details>
<summary>Show answer</summary>

Whether you saved the file (the white dot on the tab). See [Your first program](04-your-first-program.md).

</details>

## Recap

- The method: **read the error, look inside, explain it, search, ask to explain, take a break**.
- Read a traceback **from the bottom up**: error type, the failing line, the line number.
- The six common errors: `SyntaxError`, `NameError`, `IndentationError`, `TypeError`, `ValueError`, `FileNotFoundError`.
- No error but a wrong result? **Print** the values along the way.
- Ask AI to **explain**, not to fix. Say you're a beginner and paste the exact error.

## If you get stuck

- **On this lesson itself:** that's fine. Come back to it when you meet each error for real. It will make more sense then.
- **The error type isn't in the list above:** search for its name plus "python" and "beginner".
- **You've been stuck for more than 30 minutes:** step 6. Really.

## Checkpoint

You are ready for the next module if you can:

- [ ] Point at the error type, the failing line and the line number in a traceback.
- [ ] Name at least four of the six common errors and say what causes each one.
- [ ] Write a question for an AI that asks for an explanation instead of a fix.

<!-- nav:start -->

---

[← Previous: Good habits](05-good-habits.md) · [Index](../README.md) · [Next: 01 · First steps →](../01-first-steps/README.md)

<!-- nav:end -->
