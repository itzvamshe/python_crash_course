# Chapter 6: Dictionaries

## Overview
Dictionaries store related pieces of information as key-value pairs, letting you model real-world objects and look up data by name rather than by position. This chapter teaches how to create, read, update, and delete entries; how to loop through a dictionary's pairs, keys, and values; and how to nest dictionaries inside lists and other dictionaries.

## Key Concepts

- **Dictionary** — a collection of key-value pairs wrapped in braces `{}`. Each key connects to its value with a colon, and pairs are separated by commas. A dictionary can hold as many pairs as you need.
- **Key-value pair** — a key plus the value it maps to. Keys are usually strings or numbers; a value can be any Python object: a number, string, list, or even another dictionary.
- **Accessing values** — write the dictionary name followed by the key in square brackets, e.g. `alien_0['color']`. This returns the value tied to that key.
- **Adding new pairs** — assign to a brand-new key with `dict[key] = value`. Dictionaries are dynamic, so pairs can be added at any time.
- **Empty dictionary** — start with `{}` and add pairs one at a time. This pattern is common when gathering user input or generating many pairs automatically.
- **Modifying values** — reassign an existing key with `dict[key] = new_value`. Changing a single value (such as an alien's `speed`) can change the object's overall behavior.
- **Removing pairs** — `del dict[key]` permanently deletes the key and its associated value; the rest of the dictionary is untouched.
- **get()** — retrieves a value safely. Pass the key and an optional default; if the key is missing you get the default instead of an error.
- **items()** — returns every key-value pair, used as `for key, value in d.items()`. Pick descriptive variable names to make the loop readable.
- **keys()** — returns just the keys. Looping over a dictionary directly does the same thing by default, so `keys()` is optional but can improve clarity.
- **sorted()** — wrap the keys to loop through them in sorted order (e.g. `sorted(d.keys())`) without changing the dictionary itself.
- **values()** — returns the values without their keys. Wrap it in `set()` to drop duplicates.
- **Set** — a collection of unique items written with braces but no key-value pairs. Sets do not retain any particular order.
- **Nesting** — combining structures: a list of dictionaries, a list stored as a dictionary value, or a dictionary stored inside another dictionary. Each lets you model more complex data.

## Code Patterns

Building and extending a dictionary:

```python
alien_0 = {'color': 'green', 'points': 5}
alien_0['x_position'] = 0
alien_0['y_position'] = 25
print(alien_0['color'])
```

Changing a value and deleting a pair:

```python
alien_0['color'] = 'yellow'   # modify existing value
del alien_0['points']         # remove key-value pair permanently
```

Safe lookup with a default:

```python
point_value = alien_0.get('points', 'No point value assigned.')
print(point_value)
```

Looping over pairs, and over keys in sorted order:

```python
for name, language in favorite_languages.items():
    print(f"{name.title()}: {language.title()}")

for name in sorted(favorite_languages.keys()):
    print(name.title())
```

Unique values with a set:

```python
for language in set(favorite_languages.values()):
    print(language.title())
```

A list of dictionaries built in a loop:

```python
aliens = []
for number in range(30):
    aliens.append({'color': 'green', 'points': 5, 'speed': 'slow'})
```

A dictionary holding a list, and a dictionary holding dictionaries:

```python
pizza = {'crust': 'thick', 'toppings': ['mushrooms', 'extra cheese']}
users = {'aeinstein': {'first': 'albert', 'last': 'einstein'}}
```

## Important Details / Gotchas

- Asking for a missing key with square brackets raises a `KeyError`. Use `get()` whenever a key might not exist.
- If you call `get()` without a second argument and the key is missing, Python returns `None` — the special value meaning "no value," not an error.
- Dictionaries keep the order in which pairs were inserted, so printing or looping shows them in that same order.
- When a dictionary spans multiple lines, put the opening brace on its own line, indent each pair one level, add a comma after the last pair, and align the closing brace with the keys.
- Looping over `d.keys()` and looping over `d` directly produce the same result; use `keys()` only when it reads more clearly.
- `sorted()` produces an ordered copy for the loop; it does not reorder the original dictionary.
- Sets are easy to confuse with dictionaries because both use braces. Braces with no colons mean a set, and sets have no guaranteed order.
- When building a list of dictionaries, each loop iteration must create a *new* dictionary, so each entry can be modified independently.
- Dictionaries in a list should share an identical structure; that consistency makes the loop body simple.
- Avoid nesting lists and dictionaries too deeply — heavy nesting usually signals a simpler solution exists.

## Key Takeaways

- Create dictionaries with `{}` syntax and access, add, modify, and delete entries by key.
- Use `get()` to look up values safely and avoid `KeyError` crashes.
- Loop through key-value pairs, keys, and values with `items()`, `keys()`, and `values()`, and use `sorted()` or `set()` to control order and duplicates.
- Nest dictionaries in lists, lists in dictionaries, and dictionaries in dictionaries to model richer data.
- Choose descriptive variable names in loops so the code explains itself.
