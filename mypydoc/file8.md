# Chapter 8: Functions

## Overview
Functions are named blocks of code that each perform one specific job, letting you avoid repeating work and making programs easier to read, test, and fix. This chapter covers defining and calling functions, passing arguments in several ways, returning values, working with lists, and storing functions in separate module files.

## Key Concepts

- **def** — the keyword that starts a function definition, followed by the function name, parentheses, and a colon. Indented lines below form the function body.
- **Docstring** — a comment in triple quotes right after the definition that describes what the function does. Python uses it to generate documentation.
- **Function call** — writing the function's name with parentheses to run its code. Calling a function is how you reuse it.
- **Parameter vs. argument** — a parameter is the variable named in the definition; an argument is the actual value passed in the call. The argument is assigned to the parameter.
- **Positional arguments** — matched to parameters by order. Mixing up the order produces unexpected results.
- **Keyword arguments** — name-value pairs like `animal_type='hamster'` that explicitly match each value to a parameter, so order no longer matters.
- **Default values** — a parameter can define a fallback used when no argument is supplied. Parameters with defaults must come after those without.
- **Return values** — a `return` statement sends a value back to the calling line, where it can be stored in a variable. Functions can return any type, including lists and dictionaries.
- **Optional arguments** — give a parameter a default such as an empty string or `None` and test it inside the function.
- **None** — a placeholder meaning "no value." It evaluates to `False` in a conditional test, making it useful for optional parameters.
- **Passing a list** — the function gets direct access to the list and can modify it permanently, adding, removing, or moving items.
- **Arbitrary positional arguments** — `*toppings` collects any number of arguments into a tuple. It must be the last parameter.
- **Arbitrary keyword arguments** — `**user_info` collects any number of name-value pairs into a dictionary.
- **Module** — a `.py` file containing functions that another program can import.
- **Import styles** — `import module`, `from module import function`, aliases with `as`, and the discouraged `from module import *`.

## Code Patterns

Defining and calling a function:

```python
def greet_user(username):
    """Display a simple greeting."""
    print(f"Hello, {username.title()}!")

greet_user('jesse')
```

Positional, keyword, and default arguments:

```python
def describe_pet(pet_name, animal_type='dog'):
    print(f"\nI have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")

describe_pet('willie')
describe_pet(pet_name='harry', animal_type='hamster')
```

Returning a value and an optional argument:

```python
def get_formatted_name(first_name, last_name, middle_name=''):
    if middle_name:
        full_name = f"{first_name} {middle_name} {last_name}"
    else:
        full_name = f"{first_name} {last_name}"
    return full_name.title()
```

Returning a dictionary with an optional `None` parameter:

```python
def build_person(first_name, last_name, age=None):
    person = {'first': first_name, 'last': last_name}
    if age:
        person['age'] = age
    return person
```

Modifying a list, and preserving it with a copy:

```python
def print_models(unprinted_designs, completed_models):
    while unprinted_designs:
        completed_models.append(unprinted_designs.pop())

print_models(unprinted_designs[:], completed_models)  # pass a copy
```

Accepting arbitrary arguments:

```python
def make_pizza(size, *toppings):
    for topping in toppings:
        print(f"- {topping}")

def build_profile(first, last, **user_info):
    user_info['first_name'] = first
    user_info['last_name'] = last
    return user_info
```

Importing functions from a module:

```python
import pizza
pizza.make_pizza(16, 'pepperoni')

from pizza import make_pizza as mp
from pizza import *
```

## Important Details / Gotchas

- Parentheses are required even when a function takes no information, both in the definition and the call.
- The order of positional arguments matters. Wrong order gives odd but valid output, like a "harry" named "Hamster."
- Keyword arguments must use the exact parameter names from the definition.
- Any parameter with a default value must be listed after all parameters without defaults, or positional matching breaks.
- Calling a function with too few or too many arguments raises a `TypeError` naming the missing arguments — descriptive names make these errors easier to read.
- A function that returns a value needs a variable to receive it; without `return`, a function returns `None`.
- When a list is passed to a function, changes inside the function persist. Pass a copy with `[:]` only when you deliberately want the original preserved.
- Making a copy costs time and memory, so pass the original list unless you have a reason not to.
- `*args` collects positional arguments into a tuple; `**kwargs` collects keyword arguments into a dictionary. The arbitrary-argument parameter goes last.
- `from module import *` can silently overwrite same-named functions, so import specific functions or the whole module instead.
- Style: lowercase names with underscores, two blank lines between functions, imports at the top, no spaces around `=` in defaults.

## Key Takeaways

- Define functions with `def`, document them with docstrings, and call them to reuse code.
- Pass information using positional arguments, keyword arguments, default values, or a mix of all three.
- Return values with `return` so functions can process data instead of only printing it.
- Accept any number of arguments with `*args` and `**kwargs` when the count isn't known in advance.
- Pass lists to functions knowing changes persist, and pass copies when the original must stay intact.
- Store functions in modules and import them cleanly to keep program files short and organized.
