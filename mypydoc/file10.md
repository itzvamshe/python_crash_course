# Chapter 10: Files and Exceptions

## Overview
This chapter shows how to read from and write to text files so programs can analyze large amounts of data and preserve results. It also introduces exceptions and `try-except` blocks so programs keep running gracefully when files are missing or input is bad, and it covers the `json` module for saving user data between runs.

## Key Concepts

- **pathlib / Path** — importing `Path` from `pathlib` creates an object pointing at a file or folder. It works consistently across operating systems.
- **read_text()** — reads a file's entire contents and returns them as one string.
- **rstrip()** — strips trailing whitespace (including the final newline `read_text()` leaves behind) so output matches the file.
- **Method chaining** — calling a method on the result of another, like `path.read_text().rstrip()`.
- **Relative path** — a location relative to the directory of the running program, e.g. `Path('text_files/filename.txt')`.
- **Absolute path** — a full path starting at the system root, usable from anywhere.
- **splitlines()** — turns a file's contents into a list of lines so you can loop over them one at a time.
- **lstrip()** — removes leading whitespace, useful when joining lines of digits.
- **write_text()** — writes a string to a file. It creates the file if needed, closes it properly, and *erases existing contents*.
- **Exceptions** — special objects Python creates when an error occurs. Unhandled exceptions stop the program and show a traceback.
- **try-except block** — runs risky code in `try`; if the named exception is raised, the `except` block runs instead of crashing.
- **else block** — code that should run only when the `try` block succeeds.
- **pass** — a statement that does nothing, used to make an `except` block fail silently.
- **FileNotFoundError** — raised when a file can't be found; a common exception to catch.
- **json module** — converts Python data structures to JSON strings and back, using `json.dumps()` and `json.loads()`.
- **Refactoring** — reorganizing working code into small, single-purpose functions to make it cleaner and easier to maintain.

## Code Patterns

Reading a file, whole and line by line:

```python
from pathlib import Path

path = Path('pi_digits.txt')
contents = path.read_text().rstrip()
print(contents)

for line in contents.splitlines():
    print(line)
```

Writing one line and multiple lines:

```python
from pathlib import Path

path = Path('programming.txt')
path.write_text("I love programming.")

contents = "I love programming.\n"
contents += "I love creating new games.\n"
path.write_text(contents)
```

Handling division by zero with `try`, `except`, and `else`:

```python
try:
    answer = int(first_number) / int(second_number)
except ZeroDivisionError:
    print("You can't divide by 0!")
else:
    print(answer)
```

Catching a missing file, with an optional silent failure:

```python
try:
    contents = path.read_text(encoding='utf-8')
except FileNotFoundError:
    print(f"Sorry, the file {path} does not exist.")
else:
    words = contents.split()
    print(f"The file has about {len(words)} words.")
```

```python
except FileNotFoundError:
    pass   # fail silently
```

Saving and loading data with JSON:

```python
import json

numbers = [2, 3, 5, 7, 11, 13]
Path('numbers.json').write_text(json.dumps(numbers))

contents = Path('numbers.json').read_text()
numbers = json.loads(contents)
```

Checking whether a file exists before loading it:

```python
path = Path('username.json')
if path.exists():
    username = json.loads(path.read_text())
else:
    username = input("What is your name? ")
    path.write_text(json.dumps(username))
```

## Important Details / Gotchas

- `read_text()` returns a string with a trailing newline, which prints as an extra blank line. Use `rstrip()` to remove it.
- A simple filename is looked up only in the directory of the running program. Use a relative or absolute path for files elsewhere.
- Use forward slashes in paths even on Windows; `pathlib` converts them to the correct form automatically.
- Everything read from a text file is a string. Convert with `int()` or `float()` before doing math.
- `write_text()` overwrites the entire file — it does not append. Check `path.exists()` when you need to preserve data.
- Python can only write strings to text files; convert numbers with `str()` first.
- Only put code that might raise an exception inside `try`. Code that depends on success goes in `else`.
- To read a traceback, start at the *end* to find the exception type, then look near the top for the file and line that failed.
- Catching `FileNotFoundError` lets a program continue analyzing the files it can find instead of stopping at the first missing one.
- `pass` fails silently and also acts as a placeholder marking where you chose to do nothing.
- `json.dumps()` converts data to a JSON string; `json.loads()` converts a JSON string back to a Python object.
- It's conventional to give JSON files the `.json` extension.
- Refactor long functions so each one has a single clear job; return `None` when a lookup fails so the caller can test the result.

## Key Takeaways

- Read files with `Path(...).read_text()` and process them as a whole string or line by line with `splitlines()`.
- Write files with `write_text()`, remembering it overwrites existing contents.
- Wrap risky operations in `try-except` (with optional `else`) to show friendly messages instead of tracebacks.
- Use `except FileNotFoundError: pass` to skip missing files gracefully and keep processing others.
- Save and reload data structures between runs with `json.dumps()` and `json.loads()`.
- Refactor code into small, single-purpose functions once it works.
