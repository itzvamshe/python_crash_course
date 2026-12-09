# Chapter 1: Getting Started

## Overview
This chapter walks a beginner through preparing a computer to run Python and executing a first program. It explains how to confirm or install a recent Python version, choose a code editor, and resolve common setup problems so you can confidently write and run code.

## Key Concepts
- **Python versions and compatibility**: Python evolves over time; the book targets modern Python 3 (3.9 or later). Checking the installed version ensures examples run as expected.
- **The Python interpreter and terminal session**: You can run Python interactively in a terminal. The `>>>` prompt marks where you type expressions or statements and see immediate results, which is useful for experimenting with small snippets.
- **Text editor vs. terminal**: Small experiments fit well in the interactive interpreter, but real programs are written and saved in a text editor, then run as files.
- **VS Code as a beginner-friendly editor**: Visual Studio Code is free, cross-platform, and supports Python through extensions. It provides syntax highlighting and tools that make reading and running code easier.
- **Syntax highlighting**: Editors color different parts of code (like function names and strings) to reveal structure and help catch mistakes.
- **Cross-platform setup**: Python runs on Windows, macOS, and Linux, but installation steps and the command used to launch Python (`python` or `python3`) can differ by system.
- **Running a Python file**: Saving code with a `.py` extension marks it as a Python program. The editor or terminal passes the file to the interpreter, which executes it line by line.
- **Tracebacks and troubleshooting**: When Python encounters an error, it prints a traceback to show where it got stuck. Common fixes include checking typos, syntax, and setup details.
- **Running programs from a terminal**: Beyond the editor, you can navigate to a project folder with `cd` and run a file directly, which becomes handy for existing scripts and more complex workflows.

## Code Patterns
Running a snippet in an interactive interpreter session:
```python
>>> print("Hello Python interpreter!")
Hello Python interpreter!
```

The classic first program saved as `hello_world.py`:
```python
print("Hello Python world!")
```

Running a saved program from a terminal (commands vary by OS):
```bash
# Windows
cd Desktop\python_work
python hello_world.py

# macOS/Linux
cd Desktop/python_work/
python3 hello_world.py
```

## Important Details / Gotchas
- **Use a recent Python 3**: If your system reports an older version (or Python 2 on older macOS), install a current Python 3 release. The book’s examples assume Python 3.9+.
- **Windows PATH option**: When installing on Windows, selecting “Add Python to PATH” makes it much easier to run Python from the command prompt.
- **macOS command name**: On macOS, use `python3` instead of `python`, because `python` may point to an outdated system version or nothing at all.
- **Linux preinstalled Python**: Many Linux distributions already include Python, but you should still verify the version with `python3`.
- **VS Code Python extension**: Installing the Microsoft Python extension enables better editing, running, and debugging support. If VS Code prompts to install Python but you already have it, you can ignore that prompt.
- **File naming and organization**: Create a dedicated project folder (such as `python_work`) and use lowercase names with underscores. The `.py` suffix is important.
- **Syntax sensitivity**: Python is strict about syntax. Missing quotes/parentheses, misspelled function names, or wrong capitalization (like `Print` instead of `print`) can prevent a program from running.
- **Troubleshooting mindset**: Read tracebacks carefully, recheck the code, retry after a short break, and don’t hesitate to compare steps with a reference or ask for help. Setup issues are common and solvable.
- **Terminal navigation basics**: Knowing `cd`, `dir` (Windows), and `ls` (macOS/Linux) helps you run files from the right directory.

## Key Takeaways
- Verify your Python installation and install a modern Python 3 version if needed.
- Use the interactive `>>>` prompt to try small pieces of code quickly.
- Write and save programs in a text editor like VS Code with the `.py` extension.
- Run your first script and confirm the environment works end to end.
- Understand that tracebacks are helpful clues, not just error noise.
- Be comfortable running Python files both from an editor and from a terminal.