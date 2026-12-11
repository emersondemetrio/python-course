# The terminal

> **In one sentence:** the terminal is a window where you give the computer instructions by typing text commands instead of clicking.

**Time:** about 40 minutes · **You need:** [Files and folders](01-files-and-folders.md) · **You will be able to:** open a terminal, see where you are, list what is in a folder, move between folders and create new ones

## Why it matters

Programmers run their code from the terminal, install tools from the terminal, and use Git from the terminal. You don't need to become an expert, but you do need to feel at home with a handful of commands. Ten commands cover almost everything in this course.

## Analogy

Think of your folders as rooms in a building. Each folder is a room, and rooms can have doors to other rooms inside them.

When you use File Explorer or Finder, you walk around the building by clicking. In the terminal, you are standing in **one room at a time**, and you move by saying where you want to go: "go into the kitchen", "go back to the hallway", "what is in this room?". The terminal always knows which room you are standing in.

## The idea, step by step

### Opening the terminal

- **Windows:** press the Windows key, type `PowerShell`, press Enter. A window with a dark (often blue or black) background opens.
- **macOS:** press Cmd + Space, type `Terminal`, press Enter.
- **Linux:** usually Ctrl + Alt + T.

Your code editor also has a terminal built in (you will install the editor in the next lesson). It works exactly the same way.

### The prompt

When the terminal opens, you see a line like this:

```powershell
PS C:\Users\ana>
```

On macOS or Linux it looks more like this:

```bash
ana@laptop:~$
```

This is the **prompt**. It means "I am ready, type a command". It also tells you where you are:

- `PS` means you are in **PowerShell**.
- `C:\Users\ana` is the **folder you are in right now**: your home folder.
- On macOS and Linux, `~` is a short name for your **home folder** (like `/Users/ana` or `/home/ana`).

You type a command after the prompt and press **Enter** to run it. Nothing happens until you press Enter.

### `pwd`: where am I?

`pwd` stands for **print working directory**. "Directory" is another word for folder, and the **working directory** is the folder you are standing in.

```powershell
PS C:\Users\ana> pwd

Path
----
C:\Users\ana
```

On macOS and Linux:

```bash
$ pwd
/Users/ana
```

### `ls`: what is in here?

`ls` stands for **list**. It shows the files and folders in the current folder.

```powershell
PS C:\Users\ana> ls

    Directory: C:\Users\ana

Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
d----          08/11/2026    10:12                Desktop
d----          08/11/2026    10:12                Documents
d----          08/11/2026    10:15                Projects
```

A `d` in the `Mode` column means it is a **directory** (a folder). On macOS and Linux the output is shorter, and folders often appear in a different color:

```bash
$ ls
Desktop    Documents    Projects
```

### `cd`: go somewhere

`cd` stands for **change directory**. You write `cd` followed by the name of the folder you want to enter.

```powershell
PS C:\Users\ana> cd Projects
PS C:\Users\ana\Projects>
```

Look at the prompt: it changed. You are now inside `Projects`. The name after `cd` is a **relative path**: it starts from where you are (you saw this in the previous lesson).

A good habit: **run `ls` before `cd`**, so you see the exact names of the folders you can enter.

### `cd ..` and `cd .`: up one level, and "right here"

Two special names exist in every folder:

- `..` (two dots) means **the folder above this one**, the "parent" folder.
- `.` (one dot) means **this folder, right here**.

```powershell
PS C:\Users\ana\Projects> cd ..
PS C:\Users\ana>
```

`cd .` means "go to the folder I am already in", so nothing changes. It looks useless now, but `.` shows up a lot later, for example in `code .` ("open the editor here").

You can also go through several folders at once:

```powershell
PS C:\Users\ana> cd Projects\python-course
PS C:\Users\ana\Projects\python-course> cd ..\..
PS C:\Users\ana>
```

And `cd ~` takes you straight to your home folder from anywhere, in PowerShell, macOS and Linux.

### `mkdir`: make a folder

`mkdir` stands for **make directory**. It creates a new folder inside the one you are in.

```powershell
PS C:\Users\ana\Projects> mkdir studio-notes
PS C:\Users\ana\Projects> cd studio-notes
PS C:\Users\ana\Projects\studio-notes>
```

PowerShell also prints a small table describing the new folder. On macOS and Linux, `mkdir` prints nothing when it works. In both cases, no message means no problem.

### Tab: let the terminal type for you

Type the first letters of a folder name and press **Tab**. The terminal completes the name for you.

```powershell
PS C:\Users\ana> cd Pr       ← press Tab here
PS C:\Users\ana> cd .\Projects\
```

This saves time and, more importantly, avoids typos. If nothing happens, there is no match, or there are several (for example `Pictures` and `Projects` both start with `P`). Type one more letter and press Tab again.

### Clearing the screen and seeing past commands

- **Ctrl + L** or the command `clear` cleans the screen. Nothing is deleted, the old text is just moved out of sight.
- `history` lists the commands you typed before.
- The **up arrow** brings back the previous command, so you don't need to type it again.

### `echo` and `cat`: show text

`echo` prints text in the terminal:

```powershell
PS C:\Users\ana> echo "Hello"
Hello
```

`cat` shows the content of a text file. In PowerShell, `cat` works too (its official name is `Get-Content`):

```powershell
PS C:\Users\ana\Projects> cat glazes.txt
celadon green
cobalt blue
honey amber
```

### A preview: running programs

Soon you will run Python programs from the terminal, by typing `python` followed by a file name. For that, the terminal has to find the Python program, and you have to be in the folder where your file is. You will install Python in the next lesson and run your first program in lesson 4.

## Common mistakes

### Looking for a file in the wrong folder

```powershell
PS C:\Users\ana> cat glazes.txt
Get-Content : Cannot find path 'C:\Users\ana\glazes.txt' because it does not exist.
```

**Why:** you are in `C:\Users\ana`, but the file is in `C:\Users\ana\Projects`. The terminal looks for the file in the folder you are standing in.

**Fix:** go to the right folder first.

```powershell
PS C:\Users\ana> cd Projects
PS C:\Users\ana\Projects> cat glazes.txt
celadon green
cobalt blue
honey amber
```

### Typing the folder name wrong

```powershell
PS C:\Users\ana> cd projetcs
cd : Cannot find path 'C:\Users\ana\projetcs' because it does not exist.
```

**Why:** a typo. The terminal doesn't guess what you meant.

**Fix:** run `ls` to see the exact name, and use **Tab** to complete it.

### Folder names with spaces

```powershell
PS C:\Users\ana> cd My Projects
Set-Location : A positional parameter cannot be found that accepts argument 'Projects'.
```

**Why:** the terminal uses spaces to separate the parts of a command. It thinks `My` is the folder and `Projects` is something extra.

**Fix:** put the name in quotes, `cd "My Projects"`. Better yet, never use spaces in folder names (see [Files and folders](01-files-and-folders.md)).

### Forgetting to press Enter, or typing in the wrong window

You type a command and nothing happens.

**Why:** the command runs only after Enter. Or the terminal window wasn't selected, so your typing went to another window.

**Fix:** click inside the terminal window, then type and press Enter.

## Exercises

### Predict the output

#### Exercise 1: Where am I?

You open the terminal and see `PS C:\Users\ana>`. Then you run:

```powershell
cd Projects
cd python-course
cd ..
pwd
```

What does `pwd` show?

<details>
<summary>Show answer</summary>

```text
C:\Users\ana\Projects
```

You went into `Projects`, then into `python-course`, then `cd ..` took you back up one level, to `Projects`.

</details>

#### Exercise 2: Up, up, up

You are in `C:\Users\ana\Projects\python-course\week1`. You run `cd ..\..`. Where are you now?

<details>
<summary>Show answer</summary>

```text
C:\Users\ana\Projects
```

Each `..` goes up one level: from `week1` to `python-course`, then from `python-course` to `Projects`.

</details>

#### Exercise 3: The dot

You are in `C:\Users\ana\Projects`. You run `cd .` and then `pwd`. What does it show?

<details>
<summary>Show answer</summary>

```text
C:\Users\ana\Projects
```

`.` means "this folder". Going to the folder you are already in changes nothing.

</details>

### Fix the bug

#### Exercise 4: The file that "does not exist"

The file `notes.txt` is in `C:\Users\ana\Projects`. You type this and get an error:

```powershell
PS C:\Users\ana> cat notes.txt
Get-Content : Cannot find path 'C:\Users\ana\notes.txt' because it does not exist.
```

Which commands fix it?

<details>
<summary>Show answer</summary>

```powershell
cd Projects
cat notes.txt
```

The terminal looks for the file in the current folder. First go to the folder where the file is.

</details>

#### Exercise 5: Two words

You created a folder called `python course` and this fails:

```powershell
cd python course
```

Give two ways to fix it.

<details>
<summary>Show answer</summary>

1. Use quotes: `cd "python course"`
2. Better: rename the folder to `python-course` (no spaces) and run `cd python-course`.

The second option avoids the problem forever.

</details>

### Write it

#### Exercise 6: Build a small tree

Starting in your home folder, using only the terminal:

1. Go into `Projects`.
2. Create a folder `practice` and go into it.
3. Create two folders inside it: `clay` and `glaze`.
4. List what is inside `practice`.
5. Go back to your home folder.

<details>
<summary>Show answer</summary>

```powershell
cd Projects
mkdir practice
cd practice
mkdir clay
mkdir glaze
ls
cd ~
```

`ls` should show the two folders, `clay` and `glaze`. Instead of `cd ~`, `cd ..\..` also works here (`cd ../..` on macOS and Linux).

</details>

#### Exercise 7: Practice on your own computer

Open a terminal and, without looking at this page:

1. Find out which folder you are in.
2. Go into your `Documents` folder using Tab to complete the name.
3. Come back out.
4. Clear the screen.
5. Show the commands you just typed.

<details>
<summary>Show answer</summary>

```powershell
pwd
cd Doc        # press Tab, it becomes cd .\Documents\
cd ..
clear         # or Ctrl + L
history
```

If any step didn't work, read the error message: it usually says exactly what is wrong (a typo, a folder that doesn't exist).

</details>

## Review

#### Review 1: Absolute or relative?

In `cd Projects\python-course`, is `Projects\python-course` an absolute or a relative path?

<details>
<summary>Show answer</summary>

Relative. It doesn't start from the top (`C:\` or `/`), it starts from the folder you are in. See [Files and folders](01-files-and-folders.md).

</details>

#### Review 2: Hidden extension

In File Explorer you see a file called `notes`. In the terminal, `ls` shows `notes.txt`. Why the difference?

<details>
<summary>Show answer</summary>

File Explorer is hiding extensions. The terminal always shows the full name. Turn on **File name extensions** so both show the same thing.

</details>

## Recap

- The terminal runs **text commands**. The prompt shows **which folder you are in**.
- `pwd` shows where you are, `ls` shows what is here, `cd folder` goes into a folder, `cd ..` goes up one level, `cd ~` goes home.
- `mkdir name` creates a folder. `cat file` shows a text file.
- **Tab** completes names. **Up arrow** repeats commands. **Ctrl + L** clears the screen.
- Files and folders are looked up **from the folder you are in**.

## If you get stuck

- **"Cannot find path ... because it does not exist":** a typo, or you are in a different folder than you think. Run `pwd`, then `ls`, and use Tab.
- **"A positional parameter cannot be found":** there is a space in a name. Use quotes, or rename without spaces.
- **On macOS, `ls` shows nothing:** the folder is empty. That's not an error.
- For a general method, see [When you get stuck](06-when-you-get-stuck.md).

## Checkpoint

You are ready for the next lesson if you can:

- [ ] Open a terminal and say which folder you are in.
- [ ] Go from your home folder into `Projects` and back, using Tab.
- [ ] Create a new folder from the terminal and see it with `ls`.

<!-- nav:start -->

---

[← Previous: Files and folders](01-files-and-folders.md) · [Index](../README.md) · [Next: Installing Python and an editor →](03-installing-python-and-an-editor.md)

<!-- nav:end -->
