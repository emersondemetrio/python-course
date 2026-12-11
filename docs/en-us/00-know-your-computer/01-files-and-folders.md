# Files and folders

> **In one sentence:** everything on your computer is a file, files live inside folders, and every file and folder has an address called a path.

**Time:** about 30 minutes · **You need:** nothing, this is the first lesson · **You will be able to:** see file extensions, read a path, create a `Projects` folder, and name files so programs never trip on them

## Why it matters

When you program, you create files, open files, and tell programs where files are. If you are not sure where a file is or what it is really called, everything else becomes confusing: the terminal "can't find" it, Python "can't open" it. Ten minutes understanding files and folders saves you hours later.

## Analogy

Think of a big filing cabinet. Each **drawer** is a folder. Inside a drawer you find sheets of paper (files) and smaller folders, which can have even smaller folders inside them.

To tell someone where a sheet is, you give directions: "top drawer, the blue folder, the second sheet". On a computer those directions are called a **path**.

## The idea, step by step

### What is a file?

A **file** is a named piece of information stored on your computer: a photo, a song, a document, a program. Every file has a **name**, and almost every file name ends with an **extension**:

```text
holiday.jpg        a photo
budget.xlsx        a spreadsheet
notes.txt          plain text
hello.py           a Python program
```

The **extension** is the part after the last dot. It tells the computer (and you) what kind of file it is and which program should open it. A file called `hello.py` and one called `hello.txt` can contain exactly the same text, but your computer treats them differently because of the extension.

### Show the extensions (important)

By default, Windows **hides** extensions. You see `hello` when the file is really `hello.py`, or worse, `hello.py` when the file is really `hello.py.txt`. That last case is a classic beginner trap: Python files saved by mistake as text files.

Turn extensions on once, and leave them on:

- **Windows 11:** open File Explorer (the folder icon on the taskbar, or Windows key + E). Click **View** at the top, then **Show**, then check **File name extensions**.
- **Windows 10:** open File Explorer, click the **View** tab, and check **File name extensions**.
- **macOS:** open Finder, click **Finder** in the menu bar, then **Settings** (or **Preferences**), go to **Advanced**, and check **Show all filename extensions**.

After this, look at a few files in your Documents folder. You should now see endings like `.pdf`, `.docx`, `.jpg`.

### What is a folder?

A **folder** (also called a **directory**) is a container for files and other folders. Folders inside folders form a tree:

```text
ana                      (your home folder)
├── Desktop
├── Documents
│   └── recipes.docx
├── Downloads
└── Pictures
    └── kiln-firing.jpg
```

### Your home folder

Every user on a computer has a **home folder**, named after the user. Your Desktop, Documents and Downloads folders live inside it.

```text
C:\Users\ana          (Windows)
/Users/ana            (macOS)
/home/ana             (Linux)
```

In this course, everything you build will live inside your home folder.

### Paths: the address of a file

A **path** lists every folder you pass through to reach a file, from the top:

```text
C:\Users\ana\Documents\recipes.docx        (Windows)
/Users/ana/Documents/recipes.docx          (macOS)
```

Read it like directions: start at the `C:` drive, go into `Users`, then `ana`, then `Documents`, and there is `recipes.docx`. Windows separates the parts with a backslash `\`, macOS and Linux with a forward slash `/`.

To see the path of a file:

- **Windows:** in File Explorer, click the address bar at the top. It turns into the full path of the folder. Or right-click a file, hold Shift, and choose **Copy as path**.
- **macOS:** in Finder, choose **View → Show Path Bar**. The path appears at the bottom of the window.

### Absolute and relative paths

The paths above are **absolute**: they start from the very top, so they work from anywhere.

A **relative** path starts from where you are **now**. If you are already inside `C:\Users\ana\Documents`, then the relative path `recipes.docx` points to the same file. It is like saying "the second sheet in this drawer" to someone who already has the drawer open.

You will use relative paths all the time in the terminal and in Python. Remember: a relative path only makes sense if you know where you are standing.

### Create your Projects folder

Pick **one** place for everything you do in this course. Create a folder called `Projects` inside your home folder:

- **Windows:** open File Explorer, click your user name in the left panel (or go to `C:\Users\your-name`), right-click an empty area, choose **New → Folder**, and name it `Projects`.
- **macOS:** open Finder, press Cmd + Shift + H to go to your home folder, then **File → New Folder**, and name it `Projects`.

From now on, every file of this course goes inside `Projects`. In lesson 5 you will see why this one decision saves so much trouble.

### Names that never cause trouble

Programs, terminals and Python can trip on unusual characters in names. Follow these rules for anything related to code:

- **No spaces.** Use `-` or `_` instead: `python-course`, `shopping_list.py`.
- **No accents or special characters:** no `ç`, `ã`, `é`, `!`, `?`, `&`.
- **Lowercase** (except `Projects`, which is fine as it is).
- **Descriptive:** `shopping_list.py` says what is inside. `test2_final_new.py` does not.

| Avoid | Prefer |
|---|---|
| `My Projects` | `Projects` |
| `lesson 1.py` | `lesson_01.py` |
| `glazes & colors.txt` | `glazes.txt` |
| `final FINAL v2.py` | `shopping_list.py` |

### Shortcuts worth learning now

These work almost everywhere: in File Explorer, Finder, your editor and your browser. On macOS, use Cmd instead of Ctrl.

| Shortcut | What it does |
|---|---|
| Ctrl + C | Copy |
| Ctrl + V | Paste |
| Ctrl + X | Cut |
| Ctrl + Z | Undo the last action |
| Ctrl + S | Save |
| Ctrl + F | Find text |
| Alt + Tab (Cmd + Tab on macOS) | Switch between open windows |

Ctrl + Z is your best friend. Deleted something by mistake? Ctrl + Z.

## Common mistakes

### The file that is secretly `.txt`

You save a file as `hello.py` in Notepad, but Windows saves it as `hello.py.txt`. With extensions hidden, it looks like `hello.py`, and Python later says it cannot find it.

**Why:** Notepad adds `.txt` unless told otherwise, and Windows hid the extension.

**Fix:** turn on **File name extensions** (see above), and write code in a code editor (lesson 3), not in Notepad.

### Saving in a random place

You save one file on the Desktop, the next in Downloads, the next in Documents. A week later, you can't find any of them.

**Why:** there is no single place to look.

**Fix:** everything goes in `Projects`. If you already have files spread around, move them now.

### Confusing the file name with the folder name

You have a folder called `recipes` and a file called `recipes.txt` inside it. They are two different things with similar names.

**Fix:** look at the extension (now visible) and the icon. Folders have no extension.

## Exercises

### Predict the output

#### Exercise 1: What kind of file?

What kind of file is each of these, based only on the extension?

```text
kiln-schedule.xlsx
glaze-notes.txt
studio.jpg
greet.py
course.md
```

<details>
<summary>Show answer</summary>

- `.xlsx`: a spreadsheet (Excel)
- `.txt`: plain text
- `.jpg`: a photo
- `.py`: a Python program
- `.md`: a Markdown text file (you will write these in lesson 5)

</details>

#### Exercise 2: Read the path

Look at this path:

```text
C:\Users\ana\Projects\python-course\greet.py
```

1. What is the name of the file?
2. Which folder is the file directly inside?
3. What is the user's name?

<details>
<summary>Show answer</summary>

1. `greet.py`
2. `python-course`
3. `ana` (the folder inside `Users`)

</details>

#### Exercise 3: Relative path

You are inside `C:\Users\ana\Projects`. What is the relative path to the file `C:\Users\ana\Projects\python-course\greet.py`?

<details>
<summary>Show answer</summary>

```text
python-course\greet.py
```

On macOS or Linux: `python-course/greet.py`. You are already in `Projects`, so you only describe the rest of the way.

</details>

### Fix the bug

#### Exercise 4: Bad names

Rename each one so it follows the rules.

```text
Minha Lista.py
café & bolo.txt
aula 1
```

<details>
<summary>Show answer</summary>

```text
my_list.py
coffee_and_cake.txt
lesson-01
```

No spaces, no accents, no `&`, lowercase. In Python file names, prefer `_`. In folder names, `-` or `_` are both fine.

</details>

### Write it

#### Exercise 5: Set up your Projects folder

1. Turn on file name extensions.
2. Create the folder `Projects` in your home folder.
3. Inside it, create a folder `python-course`.
4. Find the full path of `python-course` and write it down.

<details>
<summary>Show answer</summary>

On Windows, the path will look like this (with your user name):

```text
C:\Users\ana\Projects\python-course
```

On macOS:

```text
/Users/ana/Projects/python-course
```

If your path has `OneDrive` in it (for example `C:\Users\ana\OneDrive\Projects`), that's fine. It means Windows is syncing that folder to the cloud. Just remember the full path.

</details>

## Review

This is the first lesson, so there is nothing to review yet. Come back to this lesson whenever a path confuses you.

## Recap

- A **file** has a name and an **extension** (`.py`, `.txt`, `.jpg`) that says what kind of file it is. Turn extensions **on**.
- A **folder** (directory) holds files and other folders. Your **home folder** holds them all.
- A **path** is a file's address. **Absolute** paths start from the top. **Relative** paths start from where you are.
- Everything for this course goes in **one** `Projects` folder.
- Names: **no spaces, no accents, lowercase**, descriptive.

## If you get stuck

- **You can't find the "File name extensions" option:** your Windows version may label it differently. Search the web for "show file extensions" plus your Windows version (10 or 11).
- **Your home folder shows `OneDrive`:** that is normal on many Windows computers. Use the path exactly as File Explorer shows it.
- **You are not sure whether something is a file or a folder:** folders have no extension, and double-clicking one shows its contents instead of opening a program.
- For a general method, see [When you get stuck](06-when-you-get-stuck.md).

## Checkpoint

You are ready for the next lesson if you can:

- [ ] See the extension of every file in a folder.
- [ ] Say the full path of your `Projects` folder.
- [ ] Explain the difference between an absolute and a relative path in one sentence.

<!-- nav:start -->

---

[← Previous: 00 · Know your computer](README.md) · [Index](../README.md) · [Next: The terminal →](02-the-terminal.md)

<!-- nav:end -->
