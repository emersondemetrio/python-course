# Class 4: recap and a program with a menu

> **Today:** first we check what you remember from classes 1 to 3. Then we take your notes program from class 3 and give it a menu, so it keeps running until you choose to quit.

## Plan

| Time | Part | What we do |
|---|---|---|
| 10 min | [1. Warm-up](#1-warm-up-predict-the-output) | Read code and say what it prints, before running it |
| 15 min | [2. Your own program](#2-explain-your-own-program) | You explain your class 3 program, line by line |
| 5 min | [3. The six ideas](#3-the-six-ideas-to-remember) | A short cheat sheet of what we have seen |
| 25 min | [4. New: a menu](#4-new-a-program-with-a-menu) | `main()` and a `while` loop |
| 5 min | [5. Homework](#5-homework) | What to practice alone |

## 1. Warm-up: predict the output

Read each program. Say out loud, or write in your notes, **exactly** what it prints. Only then open the answer, or copy the code into a file and run it.

#### Warm-up 1: f-strings

```python
name = "Bia"
age = 39
print(f"{name} is {age} years old")
print("{name} is {age} years old")
```

<details>
<summary>Show answer</summary>

```text
Bia is 39 years old
{name} is {age} years old
```

The second line has no `f` before the quotes, so Python prints the braces as normal text.

</details>

#### Warm-up 2: text and numbers

```python
cups = 3
print("Cups: " + str(cups))
print("Cups:", cups)
```

<details>
<summary>Show answer</summary>

```text
Cups: 3
Cups: 3
```

`+` only joins text with text, so the number needs `str()`. With a comma, `print` converts it for you and adds a space.

</details>

#### Warm-up 3: a list and a for loop

```python
groceries = ["rice", "beans", "coffee"]
for index, item in enumerate(groceries):
    print(index, item)
```

<details>
<summary>Show answer</summary>

```text
0 rice
1 beans
2 coffee
```

Counting starts at 0. To start at 1, write `enumerate(groceries, start=1)`.

</details>

#### Warm-up 4: defining is not calling

```python
def say_hi():
    print("Hi!")

print("Start")
say_hi
print("End")
```

<details>
<summary>Show answer</summary>

```text
Start
End
```

`say_hi` without parentheses only *names* the function. It never runs, so "Hi!" never appears. Calling it needs the parentheses: `say_hi()`.

</details>

#### Warm-up 5: print or return?

```python
def double_print(n):
    print(n * 2)

def double_return(n):
    return n * 2

a = double_print(5)
b = double_return(5)
print(a)
print(b)
```

<details>
<summary>Show answer</summary>

```text
10
None
10
```

`double_print` shows 10 on the screen but gives nothing back, so `a` is `None`. `double_return` shows nothing but gives 10 back, so `b` is 10.

</details>

#### Warm-up 6: parameter and argument

```python
def welcome(person):
    print(f"Welcome, {person}!")

guest = "Rui"
welcome(guest)
welcome("Lia")
```

<details>
<summary>Show answer</summary>

```text
Welcome, Rui!
Welcome, Lia!
```

`person` is the **parameter**: the name the function uses inside. `guest` and `"Lia"` are **arguments**: the values you give it when you call it.

</details>

## 2. Explain your own program

Open the program you wrote in class 3, the one that saves what you type into a text file and shows the file. Don't run it yet. Answer these, pointing at the lines:

1. Which line holds the **name** of the file? Is that line the file itself?
2. Which lines **define** functions, and which lines **call** them?
3. In each function, what are the **parameters**? In each call, what are the **arguments**?
4. Where does the file get opened? Which mode is used to read, and which to add a line? What would `"w"` do instead?
5. What is the difference between `file.read` and `file.read()`?
6. Why does the text you write need `"\n"` at the end?
7. Now run it. Did it do what you said it would?

## 3. The six ideas to remember

| Idea | Example | Remember |
|---|---|---|
| Variable | `name = "Bia"` | A name for a value. The last assignment wins. |
| f-string | `f"Hi, {name}"` | The `f` turns `{name}` into the value. |
| List and for | `for item in groceries:` | The loop runs once per item. Index starts at 0. |
| Define and call | `def greet():` / `greet()` | `def` only teaches Python. `()` makes it run. |
| Return | `return n * 2` | Gives a value back to whoever called the function. |
| Files | `with open(name, "a", encoding="utf-8") as file:` | `"r"` reads, `"a"` adds to the end, `"w"` erases and writes. |

## 4. New: a program with a menu

Right now your program does one thing and stops. Today it will show a menu, do what you choose, and **come back to the menu** until you type `q`.

```console
PS C:\Users\you\Projects\notes> python notes.py
[a] add a note   [s] show notes   [q] quit
Choose: a
Write your note: Buy coffee
Saved.
[a] add a note   [s] show notes   [q] quit
Choose: s
1. Buy coffee
[a] add a note   [s] show notes   [q] quit
Choose: q
Bye!
```

Build it in small steps. Run the program after every step.

### Step 1: two functions, one job each

Write `add_note(file_name, note)`, which adds one line to the file, and `show_notes(file_name)`, which prints every line numbered from 1.

<details>
<summary>Hint</summary>

To number the lines, read the file and split it into a list of lines: `file.read().splitlines()`. Then use `enumerate(lines, start=1)`.

</details>

<details>
<summary>Show the code</summary>

<!-- no-verify -->
```python
def add_note(file_name, note):
    with open(file_name, "a", encoding="utf-8") as file:
        file.write(note + "\n")


def show_notes(file_name):
    with open(file_name, "r", encoding="utf-8") as file:
        lines = file.read().splitlines()
    for number, line in enumerate(lines, start=1):
        print(f"{number}. {line}")
```

</details>

### Step 2: `main()` controls the flow

In class 3 the calls were spread around the file. Now **one** function, `main()`, decides what happens and in which order. The file ends with a single call to `main()`.

<details>
<summary>Show the code</summary>

<!-- no-verify -->
```python
def main():
    file_name = "notes.txt"
    note = input("Write your note: ")
    add_note(file_name, note)
    show_notes(file_name)


main()
```

</details>

Why bother? When something goes wrong, you read `main()` first and see the whole story of the program in a few lines.

### Step 3: repeat with `while`

`while True:` repeats its block forever. `break` is the way out: it stops the loop right there.

Try this tiny example first:

<!-- no-verify -->
```python
while True:
    answer = input("Type q to quit: ")
    if answer == "q":
        break
    print("You typed", answer)
print("Out of the loop!")
```

```console
Type q to quit: hello
You typed hello
Type q to quit: q
Out of the loop!
```

Now put the menu inside `main()`: show the options, read the choice with `input`, and use `if` / `elif` to call the right function.

<details>
<summary>Hint</summary>

The shape is: `while True:`, then `print` the menu, then `choice = input("Choose: ")`, then `if choice == "a": ...`, `elif choice == "s": ...`, `elif choice == "q":` with a `break`.

</details>

<details>
<summary>Show the code</summary>

<!-- no-verify -->
```python
def main():
    file_name = "notes.txt"
    while True:
        print("[a] add a note   [s] show notes   [q] quit")
        choice = input("Choose: ")
        if choice == "a":
            note = input("Write your note: ")
            add_note(file_name, note)
            print("Saved.")
        elif choice == "s":
            show_notes(file_name)
        elif choice == "q":
            print("Bye!")
            break


main()
```

</details>

### Step 4: when the person types something else

Run the program and type `x`. What happens? Add an `else` that prints `Unknown option, try again.`

<details>
<summary>Show the code</summary>

Add this after the last `elif` block, at the same indentation as the `if`:

<!-- no-verify -->
```python
        else:
            print("Unknown option, try again.")
```

</details>

### Extra, if there is time

- Choose `s` before adding any note. The program crashes with `FileNotFoundError`, because the file doesn't exist yet. Can you avoid it by adding an empty note file first, or by only showing notes after the first `a`? (Module 7 shows the proper fix, `try` / `except`.)
- Ignore empty notes: if the person just presses Enter, print `Nothing to save.` instead of saving.

## 5. Homework

Do these alone before the next class. Use the hints one at a time, and write in your notes what you learned.

1. [mod-extra 08: numbered to-do list](../mod-extra/08-numbered-todo-list.md)
2. [mod-extra 12: temperature converter](../mod-extra/12-temperature-converter.md)
3. [mod-extra 15: mood diary](../mod-extra/15-mood-diary.md), the closest to today's program

Then add one new line to your notes file: **what `while True` and `break` do, in your own words.**
