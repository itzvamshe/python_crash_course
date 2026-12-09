# Chapter 5: if Statements

## Overview
This chapter explains how to make programs decide what to do by testing conditions. It introduces conditional tests, different forms of `if` statements, and patterns for combining conditionals with lists to handle real-world logic cleanly.

## Key Concepts
- **Conditional tests**: An `if` statement depends on an expression that evaluates to `True` or `False`. If the test is `True`, the indented block runs; if `False`, Python skips it.
- **Equality and inequality**: Use `==` to check equality and `!=` to check inequality. A single `=` assigns a value, while `==` compares values.
- **Case sensitivity in comparisons**: String comparisons are case sensitive. Converting with `lower()` allows case-insensitive checks without changing the original value.
- **Numerical comparisons**: Python supports `==`, `!=`, `<`, `<=`, `>`, and `>=` for numbers, useful for thresholds like age or scores.
- **Combining conditions**: `and` requires both tests to be true; `or` requires at least one. Parentheses can improve readability.
- **Membership tests**: Use `in` to check whether a value is in a list, and `not in` to check absence. These are handy for validation (like usernames or banned users).
- **Boolean values**: Booleans (`True`, `False`) can represent program state, such as whether a game is active.
- **Simple `if` statements**: Run one block when a condition is true.
- **`if-else` statements**: Choose between two actions—one when the test passes, another when it fails.
- **`if-elif-else` chains**: Test multiple possible conditions in order. Python runs only the first matching block. An `else` is optional; sometimes a final `elif` is clearer or safer.
- **Multiple independent `if` tests**: Use separate `if` statements when more than one condition can be true and each should be handled.
- **`if` statements with lists**: You can check for special items, skip unavailable items, verify a list is not empty before looping, and compare against another list (e.g., requested vs. available toppings).
- **Styling conditionals**: PEP 8 recommends spaces around comparison operators (e.g., `if age < 4:`) for readability.

## Code Patterns
Basic conditional test and case-insensitive comparison:
```python
car = 'Audi'
print(car == 'audi')          # False (case sensitive)
print(car.lower() == 'audi')  # True

age = 19
print(age >= 18 and age < 65) # True
```

`if-elif-else` chain for selecting one outcome:
```python
age = 12

if age < 4:
    price = 0
elif age < 18:
    price = 25
elif age < 65:
    price = 40
else:
    price = 20

print(f"Your admission cost is ${price}.")
```

Independent tests when multiple conditions may apply:
```python
requested_toppings = ['mushrooms', 'extra cheese']

if 'mushrooms' in requested_toppings:
    print("Adding mushrooms.")
if 'pepperoni' in requested_toppings:
    print("Adding pepperoni.")
if 'extra cheese' in requested_toppings:
    print("Adding extra cheese.")
```

Using `if` with lists (special items, empty list, availability check):
```python
available_toppings = ['mushrooms', 'olives', 'green peppers', 'pepperoni']
requested_toppings = []  # could come from user input

if requested_toppings:
    for topping in requested_toppings:
        if topping in available_toppings:
            print(f"Adding {topping}.")
        else:
            print(f"Sorry, we don't have {topping}.")
else:
    print("Are you sure you want a plain pizza?")
```

## Important Details / Gotchas
- **`=` vs. `==` confusion**: Assignment and equality testing look similar but do different jobs. Use `==` in conditions.
- **Case matters**: `'Audi' == 'audi'` is false. Normalize with `lower()` when case should not matter (e.g., usernames).
- **`if-elif-else` runs only one branch**: Once a condition passes, the rest are skipped. This is efficient but wrong for cases where multiple actions are needed.
- **Use multiple `if`s for multiple true conditions**: For example, a pizza can include several toppings; an `if-elif` chain would stop after the first match.
- **Empty list is `False` in a conditional**: `if requested_toppings:` is a clean way to check whether a list has items before looping.
- **Membership checks are readable and powerful**: `in` and `not in` express intent clearly and avoid manual loops for simple presence tests.
- **Choose a final `elif` over a broad `else` when appropriate**: This can prevent catching invalid or unexpected data.
- **Style aids clarity**: Spacing around operators doesn’t change behavior but makes conditions easier to scan.

## Key Takeaways
- Write conditional tests to control program flow based on current state.
- Use `==`, `!=`, numeric comparisons, `and`, `or`, `in`, and `not in` to express precise logic.
- Pick the right structure: simple `if`, `if-else`, `if-elif-else`, or independent `if` statements.
- Combine loops and conditionals to handle special cases, missing items, and empty lists safely.
- Keep conditions readable with good formatting and thoughtful structure.
- Model real-world rules (like pricing, permissions, or orders) by translating them into clear conditional logic.