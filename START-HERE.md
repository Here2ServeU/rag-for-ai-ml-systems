# Start here

You do this once. It costs nothing. Setup time is not part of the lesson time.

## 1. Watch one video

It shows how to install Git, Python and VS Code. Pause when you need to, and type along.

| Your computer | Video |
|---|---|
| **Mac** | [Install Git, Python and VS Code on a Mac](https://www.youtube.com/watch?v=8ZIiXg4XOY0) |
| **Windows** | [Install Git, Python and VS Code on Windows](https://www.youtube.com/watch?v=f091sbQSv7I) |

## 2. Check it

Open a **new** terminal. On Windows, use PowerShell.

| Mac · Linux | Windows |
|---|---|
| `git version` | `git version` |
| `python3 -V` | `python -V` |

**You should see:** a version number from each one. Python should be **3.11, 3.12 or 3.13**.

## 3. Get the course

```bash
git clone https://github.com/Here2ServeU/rag-for-ai-ml-systems
cd rag-for-ai-ml-systems
```

Then check your computer:

| Mac · Linux | Windows |
|---|---|
| `python3 setup/doctor.py` | `python setup/doctor.py` |

**You should see:** `[OK]` on every line. A `[FIX]` line tells you what to do.

## 4. Build your box

A box (`.venv`) keeps this course's tools away from your other projects.

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `python3 -m venv .venv` | `python -m venv .venv` |
| `source .venv/bin/activate` | `.venv\Scripts\Activate.ps1` |
| `python -m pip install -r requirements.txt` | `python -m pip install -r requirements.txt` |

**You should see:** `(.venv)` at the start of your prompt. Turn it on again each time you open a new terminal.

Windows says "running scripts is disabled"? Run `Set-ExecutionPolicy -Scope Process Bypass`, then try again. It only
changes that one window.

## 5. Start

Open **[Lesson 1.1: Closed Book, Open Book](stage-1/lesson-1-1/README.md)**.

## Good to know

- **Run every command from the course folder**, `rag-for-ai-ml-systems`.
- **`make` is a shortcut.** Windows doesn't have it, so every lesson also shows the `python` command.
- **Stuck for 15 minutes?** Read the last line of the error, then the "Stuck?" table in your lesson.
- **Joining late?** `python course.py catch-up 2.1` copies the finished work from the lessons before 2.1.
  It goes in a new folder, so yours stays the same.
