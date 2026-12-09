# Chapter 7: User Input and while Loops

## Overview
This chapter shows how to make programs interactive by collecting input from the user with `input()` and by keeping programs running with `while` loops. It covers converting text input into numbers, controlling loop duration with flags, `break`, and `continue`, and using loops to process lists and dictionaries of user data.

## Key Concepts

- **input()** — pauses the program, shows a prompt, and waits for the user to type something and press ENTER. The entered text is returned as a string and can be stored in a variable.
- **Clear prompts** — every prompt should tell the user exactly what to enter. End prompts with a space after the colon so the response does not run into the prompt text.
- **Multiline prompts** — build a longer prompt in a variable using `+=` to append lines, then pass that variable to `input()`.
- **int() conversion** — `input()` always returns a string, even when the user types digits. Wrap it with `int()` before doing math or comparisons, or you get a `TypeError`.
- **Modulo operator (%)** — divides one number by another and returns the remainder. A remainder of 0 means the first number is divisible by the second, which makes `%` handy for even/odd tests and multiples.
- **while loop** — repeats a block as long as its condition stays true, in contrast to a `for` loop that runs once per item in a collection.
- **Loop variable initialization** — give the tested variable a starting value (often an empty string) before the loop so the first condition check can run.
- **Flag** — a boolean variable (commonly named `active`) that signals whether the whole program should keep running. The `while` statement checks only the flag; other tests inside the loop can set it to `False`.
- **break** — exits the loop immediately, skipping any remaining code, regardless of the loop condition. Often used with `while True`.
- **continue** — skips the rest of the current iteration and returns to the top of the loop, useful for filtering out unwanted values.
- **Infinite loops** — a loop with no way to become false runs forever. Every `while` loop needs a path to stop.

## Code Patterns

Reading and echoing input:

```python
message = input("Tell me something, and I will repeat it back to you: ")
print(message)
```

Converting input to a number:

```python
height = input("How tall are you, in inches? ")
height = int(height)
if height >= 48:
    print("You're tall enough to ride!")
```

A basic counting loop:

```python
current_number = 1
while current_number <= 5:
    print(current_number)
    current_number += 1
```

Quitting with a flag:

```python
active = True
while active:
    message = input(prompt)
    if message == 'quit':
        active = False
    else:
        print(message)
```

Exiting with `break`, and skipping with `continue`:

```python
while True:
    city = input(prompt)
    if city == 'quit':
        break
    print(f"I'd love to go to {city.title()}!")
```

```python
while current_number < 10:
    current_number += 1
    if current_number % 2 == 0:
        continue
    print(current_number)   # prints only odd numbers
```

Moving items between lists and filling a dictionary:

```python
while unconfirmed_users:
    current_user = unconfirmed_users.pop()
    confirmed_users.append(current_user)

while polling_active:
    name = input("What is your name? ")
    responses[name] = input("Which mountain would you like to climb? ")
    if input("Another? (yes/no) ") == 'no':
        polling_active = False
```

## Important Details / Gotchas

- `input()` returns text; comparing that text to a number raises `TypeError: '>=' not supported between instances of 'str' and 'int'`. Convert first.
- The modulo operator only gives the remainder, not how many times a number fits into another. `6 % 3` is `0`.
- If you test a variable in the `while` line before assigning it, Python errors out. Initialize it first — an empty string works when the quit value is text.
- When using a quit value with the simple `while message != 'quit'` pattern, the word `quit` gets printed unless you add an `if` test before printing.
- `while True` only ends if it reaches a `break`; without one it runs forever.
- Omitting the increment line (like `x += 1`) is a classic cause of an infinite loop. Test every loop with the value that should end it.
- To stop a runaway loop, press CTRL-C or close the terminal. In editors with an embedded terminal, click the output area first.
- Don't modify a list inside a `for` loop; Python loses track of the items. Use a `while` loop when you need to remove or move items as you go.
- `remove()` deletes only the first matching value. To delete every occurrence, loop with `while value in list`.
- `pop()` removes from the end of a list, so items are processed in reverse order.

## Key Takeaways

- Collect text input with `input()` and convert numeric input with `int()` (or `float()`) before using it in calculations.
- Use `while` loops to keep programs running until a condition changes, and initialize loop variables before the loop.
- Control loops with a condition, an `active` flag, `break`, or `continue`, choosing whichever keeps the logic clearest.
- Guard against infinite loops by ensuring the condition can become false or a `break` can be reached.
- Use `while` loops to move items between lists, remove all copies of a value, and gather repeated input into a dictionary.
