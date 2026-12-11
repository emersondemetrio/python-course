# Installing Python and an editor

> **In one sentence:** you install two tools, Python (the program that runs your code) and a code editor (the program where you write it), and then check that the terminal can find Python.

**Time:** about 40 minutes · **You need:** [The terminal](02-the-terminal.md) · **You will be able to:** install Python and a code editor, check them from the terminal, and open your `Projects` folder in the editor

## Why it matters

Installing is the step where most people learning alone get stuck, because the screens look different on every computer and the errors are confusing. Go slowly, read every screen before clicking, and check each step before moving on. You only do this once.

## Analogy

Python is the **kiln**: the thing that actually transforms your work. The editor is the **workbench**: where you shape the piece before it goes in. You need both, and they are separate things. You can write Python in any editor, and the editor needs Python installed to run your code.

## The idea, step by step

### Step 1: Install Python

Python is free and comes from [python.org](https://www.python.org/). Pick your system below.

#### Windows

The recommended way is the **Python install manager**. You can get it in two ways, and they are identical:

- **Microsoft Store (easiest):** open the Microsoft Store app, search for **Python Install Manager**, and click **Install**.
- **python.org:** go to [python.org/downloads](https://www.python.org/downloads/), download the Python install manager for Windows, double-click the file and choose **Install**.

When it finishes:

1. **Close** any terminal you have open, and open a **new** PowerShell window. A terminal only learns about new programs when it starts.
2. Type `python` and press Enter.
3. The first time, the install manager may tell you it needs to install a Python version, and it may ask whether to add a folder to your **PATH** (you'll see what that is below). Read each question and answer yes (type `y` and press Enter) to the suggested options.
4. When you see a line starting with `>>>`, Python is running. Type `exit()` and press Enter to leave.

> **Older guides** on the internet tell you to download a "Windows installer" and check a box called **Add python.exe to PATH**. That installer still works for older versions, but the install manager is the current recommended way. If you already installed Python that way and `python --version` works, keep it.

#### macOS

1. Go to [python.org/downloads](https://www.python.org/downloads/) and click the yellow **Download Python** button. A `.pkg` file is downloaded.
2. Double-click it and click **Continue** and **Install** through the screens, like any other Mac app.
3. Open a **new** Terminal window.

On macOS the command is usually `python3`, not `python`. Wherever this course says `python`, type `python3` on a Mac.

#### Linux

Python is almost always installed already. Open a terminal and try `python3 --version`. If it says "command not found", install it with your system's package manager, for example on Ubuntu:

```bash
sudo apt install python3
```

### Step 2: Check that it worked

In a **new** terminal window, type:

```powershell
PS C:\Users\ana> python --version
Python 3.15.0
```

On macOS and Linux:

```bash
$ python3 --version
Python 3.15.0
```

Your number may be different. Anything starting with `Python 3.12` or higher is fine for this course. If you see a version number, Python is installed and the terminal can find it.

On Windows, `py --version` also works. `py` is a shortcut that comes with the install manager.

### What is the PATH?

When you type `python`, how does the terminal know where the Python program is? It looks through a list of folders called the **PATH**. If the folder where Python lives is on that list, the command works. If not, you get an error like this:

```powershell
PS C:\Users\ana> python --version
python : The term 'python' is not recognized as the name of a cmdlet, function, script file, or operable program.
```

This **doesn't** mean Python is missing. It means the terminal doesn't know **where** it is. Think of it like a phone book: Python is there, but its number isn't listed.

How to fix it, in order:

1. **Close the terminal and open a new one.** This fixes it surprisingly often.
2. Try `py --version` instead (Windows).
3. Run `python` once and accept when it offers to add a folder to the PATH.
4. Restart the computer.
5. Still stuck? Search the web for the exact error message plus "Windows" and "Python install manager".

### Step 3: Install a code editor

You could write code in Notepad, but a **code editor** helps a lot: it colors the code so it's easier to read, warns you about mistakes, and has a terminal built in. This course works with either of these (both are free):

- **VS Code:** [code.visualstudio.com](https://code.visualstudio.com/)
- **Cursor:** [cursor.com](https://cursor.com/) (VS Code with AI features added; everything works the same way)

Download the version for your system and install it.

**On Windows**, during installation, keep the box **Add to PATH** checked (it usually is by default). It lets you open the editor from the terminal by typing `code .` (or `cursor .`).

**On macOS**, drag the app into the **Applications** folder. Then open the editor, press Cmd + Shift + P, type `shell command`, and choose **Shell Command: Install 'code' command in PATH** (in Cursor: `Install 'cursor' command`).

### Step 4: Add two extensions

Extensions are small add-ons for the editor. You need two:

1. Open the editor.
2. Click the **Extensions** icon on the left side bar (it looks like four small squares), or press Ctrl + Shift + X.
3. Search for **Python** and install the one published by **Microsoft**. It helps the editor understand Python code.
4. Search for **Ruff** and install the one published by **Astral**. It points out mistakes and keeps your code neatly formatted.

### Step 5: Open your Projects folder

Always open a **folder** in the editor, not a single file. That way you see all your files on the left and the built-in terminal starts in the right place.

1. In the editor, click **File → Open Folder**.
2. Choose your `Projects` folder (or `Projects\python-course` if you created it), and click **Select Folder** (or **Open**).
3. If the editor asks "Do you trust the authors of the files in this folder?", click **Yes, I trust the authors**. They are your own files.

On the left you now see the **Explorer** panel with your folder's contents.

### Step 6: The built-in terminal

Open the terminal inside the editor: menu **Terminal → New Terminal**, or press **Ctrl + `** (the backtick key, usually below Esc).

A terminal panel appears at the bottom of the editor. Look at the prompt: it already shows the path of the folder you opened. Type `python --version` there to check it works inside the editor too.

From now on, you can do everything in one window: write code at the top, run it at the bottom.

## Common mistakes

### "python is not recognized" right after installing

**Why:** the terminal was opened **before** the installation, so it still has the old PATH.

**Fix:** close every terminal (including the one inside the editor) and open a new one.

### On Windows, typing `python` opens the Microsoft Store

**Why:** Windows has a placeholder "python" that sends you to the Store when Python isn't installed yet.

**Fix:** install the Python Install Manager from the Store (Step 1), then open a new terminal.

### On a Mac, `python` says "command not found"

**Why:** on macOS the command is `python3`.

**Fix:** type `python3 --version`, and use `python3` wherever the course says `python`.

### Opening a single file instead of a folder

You double-click a `.py` file. The editor opens it, but the left panel is empty and the built-in terminal starts in some other folder.

**Fix:** use **File → Open Folder** and choose the folder.

## Exercises

### Predict the output

#### Exercise 1: Which version?

You type `python --version` and see `Python 3.9.6`. Can you use it for this course?

<details>
<summary>Show answer</summary>

It's too old. This course needs Python 3.12 or higher. Install a newer version (Step 1). On a Mac, check that you typed `python3`: some Macs have an old Python built in.

</details>

#### Exercise 2: Not recognized

You install Python, then go back to the terminal you had open all along and type `python --version`. You get "not recognized". What is the first thing to try?

<details>
<summary>Show answer</summary>

Close that terminal and open a new one. A terminal only knows about programs that were installed before it started.

</details>

### Fix the bug

#### Exercise 3: The empty side panel

You opened `hello.py` by double-clicking it. The editor shows the code, but the Explorer panel on the left is empty, and the built-in terminal starts in `C:\Users\ana` instead of `C:\Users\ana\Projects`. What should you do instead?

<details>
<summary>Show answer</summary>

Open the **folder**, not the file: **File → Open Folder** and choose `Projects`. Or, from a terminal already in `Projects`, type `code .` (or `cursor .`).

</details>

### Write it

#### Exercise 4: Check your workbench

Do this on your computer and write down the results in a notes file or on paper:

1. In a new terminal, run `python --version` (or `python3 --version`).
2. Open your `Projects` folder in the editor.
3. Open the built-in terminal and run `pwd`.
4. In the built-in terminal, run `python --version` again.

<details>
<summary>Show answer</summary>

You should see something like this:

```powershell
PS C:\Users\ana\Projects> python --version
Python 3.15.0
PS C:\Users\ana\Projects> pwd

Path
----
C:\Users\ana\Projects
```

The important parts: a version 3.12 or higher, and `pwd` showing your `Projects` folder. If any step fails, read the "If you get stuck" section below.

</details>

## Review

#### Review 1: Where does the built-in terminal start?

You opened `C:\Users\ana\Projects\python-course` in the editor. Which folder does the built-in terminal start in?

<details>
<summary>Show answer</summary>

```text
C:\Users\ana\Projects\python-course
```

The built-in terminal starts in the folder you opened. You can confirm with `pwd` (see [The terminal](02-the-terminal.md)).

</details>

#### Review 2: What is `.`?

What does the `.` mean in `code .`?

<details>
<summary>Show answer</summary>

"This folder, right here". `code .` opens the editor in the folder the terminal is in.

</details>

## Recap

- **Python** runs your code. On Windows, install it with the **Python install manager** (Microsoft Store or python.org). On macOS, use the installer from python.org. On Linux it's usually already there.
- Check it with `python --version` (`python3 --version` on macOS and Linux). You need 3.12 or higher.
- **"Not recognized"** means a **PATH** problem, not a missing Python. First fix: open a new terminal.
- Install **VS Code** or **Cursor**, plus the **Python** and **Ruff** extensions.
- Always open a **folder** in the editor. The built-in terminal (Ctrl + `) starts there.

## If you get stuck

- **"The term 'python' is not recognized":** open a new terminal, then try `py --version`, then restart the computer. See "What is the PATH?" above.
- **The install manager asks questions you don't understand:** the suggested answers are fine. If it asks to add something to PATH, say yes.
- **Your screens look different from the steps here:** installers change over time. Look for the same idea (install, add to PATH, open a new terminal) rather than the exact button names.
- **Nothing works after 30 minutes:** stop, take a break, and come back. Then search the exact error message. See [When you get stuck](06-when-you-get-stuck.md).

## Checkpoint

You are ready for the next lesson if you can:

- [ ] Run `python --version` (or `python3 --version`) in a new terminal and see 3.12 or higher.
- [ ] Open your `Projects` folder in the editor and see its files on the left.
- [ ] Open the built-in terminal and confirm with `pwd` that it's in your `Projects` folder.

<!-- nav:start -->

---

[← Previous: The terminal](02-the-terminal.md) · [Index](../README.md) · [Next: Your first program →](04-your-first-program.md)

<!-- nav:end -->
