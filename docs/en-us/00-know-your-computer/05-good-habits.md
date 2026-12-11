# Good habits

> **In one sentence:** programming is not only writing code, it's also small habits (where files live, how they are organized, how you take notes) that make your work easy to find, run and remember.

**Time:** about 30 minutes · **You need:** [Your first program](04-your-first-program.md) · **You will be able to:** organize your course files, open the editor from the terminal, and take notes in Markdown

## Why it matters

Most frustration while learning alone doesn't come from Python. It comes from "where did I save that file?", "why can't the terminal find my folder?", "what did I learn last week?". A few simple rules, decided once, make these problems disappear.

## Analogy

Think of a well-kept workshop. Tools always hang in the same place. Jars of glaze are labeled. You never stop to think "where do I put the brush?", because the answer was decided long ago.

That's the idea behind **convention over configuration**: instead of making a new decision every time, you follow an agreed rule. Fewer decisions means more energy for the real work.

## The idea, step by step

### One home for all your projects

In [Files and folders](01-files-and-folders.md) you created a `Projects` folder in your home folder. Here is the rule that goes with it: **every course file and every project goes inside `Projects`. Always.**

```text
C:\Users\ana\Projects        (Windows)
/Users/ana/Projects          (macOS)
```

The first thing you do in every study session is open `Projects` (in the editor, or with `cd Projects` in the terminal).

### Convention over configuration

You just followed a convention: "projects live in `Projects`". There is no technical reason for this specific name. The value is in **always doing the same thing**, so you never have to decide or remember.

Programmers use conventions everywhere: Python files end in `.py`, the main documentation file of a project is called `README.md`, folders that hold tests are called `tests`. When everyone follows the same conventions, anyone can open a project and find their way around.

### Organizing folders

Inside `Projects`, give each topic or project its own folder, and inside a course, one folder per module:

```text
Projects/
├── python-course/
│   ├── 00-know-your-computer/
│   │   ├── hello.py
│   │   └── about_me.py
│   ├── 01-first-steps/
│   │   └── data_types.py
│   └── notes/
│       ├── terminal.md
│       └── python.md
└── ceramics-studio/
```

Remember the naming rules from lesson 1: no spaces, no accents, lowercase. For Python files, use `_` between words (`about_me.py`), because later, in module 07, you will want to use one Python file from another, and that only works with names like this.

### Opening the editor from the terminal

You already know **File → Open Folder**. There is a faster way, from the terminal:

```powershell
PS C:\Users\ana> cd Projects\python-course
PS C:\Users\ana\Projects\python-course> code .
```

Remember: `.` means "this folder". So `code .` means "open the editor here". With Cursor, the command is `cursor .`. (If the command is not recognized, see step 3 of [Installing Python and an editor](03-installing-python-and-an-editor.md).)

Useful shortcuts in the editor (Cmd instead of Ctrl on macOS):

- **Ctrl + B** shows or hides the side panel with the files.
- **Ctrl + S** saves the current file.
- **Ctrl + `** opens the built-in terminal.
- **Ctrl + P** finds a file by typing part of its name.

### Taking notes in Markdown

Learning alone, your notes are your teacher's voice when you come back a week later. Write them **in your own words**: explaining something is the best test that you understood it.

**Markdown** is a simple way to format text using plain characters. Files end in `.md`. This whole course is written in Markdown.

```markdown
# Big title

## Smaller title

Normal text. **Bold text.**

- A list item
- Another list item

Code inside a sentence: `print("hi")`
```

For a block of code, put three backticks before and after it, with the language name:

````markdown
```python
print("Hello")
```
````

In VS Code and Cursor, press **Ctrl + Shift + V** to open the **preview** and see the formatted result.

A `notes` folder with one file per topic works well. After each lesson, add three or four lines: what you learned, an example, and anything that confused you.

### Git and GitHub, in two sentences

- **Git** is a tool that saves the history of your project, like save points you can go back to at any moment.
- **GitHub** is a website where you store that history online, to keep it safe and share it.

You will learn both properly in [module 05](../05-git-and-github/README.md). If you like, create a free account at [github.com](https://github.com/) now.

## Common mistakes

### Saving files in random places

You save `hello.py` on the Desktop one day, in Downloads the next, and in Documents the week after. Then the terminal "can't find" your files.

**Fix:** everything goes in `Projects`. If you already have files spread around, move them now.

### Spaces in names

```powershell
PS C:\Users\ana\Projects> python my program.py
python: can't open file 'C:\\Users\\ana\\Projects\\my': [Errno 2] No such file or directory
```

**Why:** the terminal split `my program.py` into two parts, and Python tried to open a file called `my`.

**Fix:** rename the file to `my_program.py`.

### Notes that copy the lesson

You copy whole paragraphs from the lesson into your notes. A week later they mean nothing to you.

**Fix:** close the lesson and write from memory, in your words. Then check the lesson and correct what you got wrong.

## Exercises

### Predict the output

#### Exercise 1: What does `code .` open?

You are in `C:\Users\ana\Projects\python-course\01-first-steps` and type `code .`. Which folder opens in the editor?

<details>
<summary>Show answer</summary>

```text
C:\Users\ana\Projects\python-course\01-first-steps
```

The `.` always means "the folder I am in right now".

</details>

#### Exercise 2: Markdown preview

How will this look in the preview?

```markdown
# Glazes

- celadon
- **cobalt blue**
```

<details>
<summary>Show answer</summary>

A big title "Glazes", followed by a list with two items: "celadon" in normal text and "cobalt blue" in **bold**.

</details>

### Fix the bug

#### Exercise 3: The messy folder

Your `Projects` folder looks like this. Reorganize and rename things so they follow the rules.

```text
Projects/
├── Aula 1/
│   └── Olá Mundo.py
└── anotações python.md
```

<details>
<summary>Show answer</summary>

```text
Projects/
└── python-course/
    ├── 00-know-your-computer/
    │   └── hello_world.py
    └── notes/
        └── python.md
```

No spaces, no accents, lowercase, `_` in Python file names, the course has its own folder, and the notes got their own folder.

</details>

### Write it

#### Exercise 4: Set up your course folder

Using only the terminal:

1. Go to your home folder.
2. Go into `Projects`.
3. Create a folder `python-course` (if you don't have it yet) and go into it.
4. Create the folders `00-know-your-computer` and `notes`.
5. Move your `hello.py` and `about_me.py` into `00-know-your-computer` (you can drag them in the editor's side panel).
6. Open the editor here.

<details>
<summary>Show answer</summary>

```powershell
cd ~
cd Projects
mkdir python-course
cd python-course
mkdir 00-know-your-computer
mkdir notes
code .
```

If `mkdir python-course` says the folder already exists, that's fine, just continue. To move files in the editor, drag them in the Explorer panel onto the folder.

</details>

#### Exercise 5: Your first notes file

Create `notes/terminal.md` with:

- a title `# Terminal`,
- a list of the commands you know, each with a short explanation in your own words,
- a code block showing how to run a Python file.

Open the preview to check it.

<details>
<summary>Show answer</summary>

````markdown
# Terminal

- `pwd`: shows the folder I'm in
- `ls`: lists what's inside the folder
- `cd folder`: goes into a folder
- `cd ..`: goes up one folder
- `mkdir name`: creates a folder

## Running Python

```powershell
python hello.py
```
````

Yours will be different, and it should be: the point is to write it in **your** words.

</details>

## Review

#### Review 1: Good name or bad name?

For each name, say whether it follows the rules, and fix the ones that don't.

```text
shopping_list.py
Minhas Receitas
café.py
2nd try.py
```

<details>
<summary>Show answer</summary>

| Name | OK? | Better |
|---|---|---|
| `shopping_list.py` | Yes | |
| `Minhas Receitas` | No: space and capital letters | `recipes` |
| `café.py` | No: accent | `coffee.py` |
| `2nd try.py` | No: space, starts with a number | `second_try.py` |

See [Files and folders](01-files-and-folders.md).

</details>

#### Review 2: White dot

You changed your file, ran it, and the old version ran. What happened?

<details>
<summary>Show answer</summary>

You didn't save. The white dot on the editor tab means unsaved changes. Press Ctrl + S and run again (see [Your first program](04-your-first-program.md)).

</details>

## Recap

- All projects live in **one** `Projects` folder. That's **convention over configuration**: decide once, never think about it again.
- Give each course or project its own folder, and each module its own folder inside it.
- Open the editor on a **folder** with `code .` or `cursor .`.
- Take notes in **Markdown** (`.md`), **in your own words**: `#` for titles, `-` for lists, backticks for code. Preview with Ctrl + Shift + V.
- **Git** keeps the history of your project, **GitHub** keeps it online. Coming in module 05.

## If you get stuck

- **`code .` or `cursor .` is "not recognized":** the editor's command isn't in the PATH. Reinstall with **Add to PATH** checked (Windows), or install the shell command (macOS). Until then, use **File → Open Folder**.
- **The Markdown preview doesn't open:** make sure the file name ends in `.md` and that extensions are visible.
- For a general method, see [When you get stuck](06-when-you-get-stuck.md).

## Checkpoint

You are ready for the next lesson if you can:

- [ ] Say where every file of this course lives, without searching.
- [ ] Open your course folder in the editor from the terminal.
- [ ] Write a Markdown note with a title, a list and a code block, and see it in the preview.

<!-- nav:start -->

---

[← Previous: Your first program](04-your-first-program.md) · [Index](../README.md) · [Next: When you get stuck →](06-when-you-get-stuck.md)

<!-- nav:end -->
