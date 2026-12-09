# Chapter 9: Classes

## Overview
Object-oriented programming lets you write classes that model real-world things, then create objects (instances) from those classes. This chapter covers defining classes with attributes and methods, modifying instance data, building child classes through inheritance, using composition, storing classes in modules, and using the standard library.

## Key Concepts

- **Class** — a blueprint describing the general behavior of a category of objects. Class names are capitalized (CamelCase).
- **Instance** — an individual object created from a class. Making one is called instantiation, and the process runs `__init__()` automatically.
- **Method** — a function defined inside a class. It always takes `self` as its first parameter.
- **__init__()** — a special method (two underscores on each side) that runs when an instance is created. It sets up the instance's initial attributes.
- **self** — a reference to the instance itself, passed automatically. It gives each instance access to the class's attributes and methods and must come first in every method definition.
- **Attribute** — a variable attached to an instance via `self`, accessible through dot notation, e.g. `my_dog.name`.
- **Dot notation** — used to read attributes (`my_dog.age`) and call methods (`my_dog.sit()`).
- **Default attribute values** — attributes like `odometer_reading = 0` can be set in `__init__()` without being passed in as parameters.
- **Modifying attributes** — three ways: directly through the instance, through an update method, or by incrementing through a method.
- **Inheritance** — a child class takes on the attributes and methods of a parent class. The parent goes in parentheses: `class ElectricCar(Car):`.
- **super()** — calls a method from the parent class, most often `super().__init__(...)` to initialize inherited attributes.
- **Overriding** — defining a method in the child with the same name as a parent method replaces the parent's version.
- **Composition** — using an instance of one class as an attribute of another (e.g. a `Battery` instance inside `ElectricCar`), keeping classes focused.
- **Modules** — classes can live in `.py` files and be imported, just like functions.
- **Standard library** — modules bundled with Python, such as `random` with `randint()` and `choice()`.

## Code Patterns

A basic class with `__init__()` and methods:

```python
class Dog:
    """A simple attempt to model a dog."""

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def sit(self):
        print(f"{self.name} is now sitting.")
```

Creating instances and using dot notation:

```python
my_dog = Dog('Willie', 6)
print(f"My dog's name is {my_dog.name}.")
my_dog.sit()
```

Default attribute plus update and increment methods:

```python
class Car:
    def __init__(self, make, model, year):
        self.make, self.model, self.year = make, model, year
        self.odometer_reading = 0

    def update_odometer(self, mileage):
        if mileage >= self.odometer_reading:
            self.odometer_reading = mileage
        else:
            print("You can't roll back an odometer!")

    def increment_odometer(self, miles):
        self.odometer_reading += miles
```

Inheritance with `super()` and an added attribute:

```python
class ElectricCar(Car):
    def __init__(self, make, model, year):
        super().__init__(make, model, year)
        self.battery_size = 40

    def describe_battery(self):
        print(f"This car has a {self.battery_size}-kWh battery.")
```

Composition — a class instance as an attribute:

```python
class ElectricCar(Car):
    def __init__(self, make, model, year):
        super().__init__(make, model, year)
        self.battery = Battery()

my_leaf.battery.describe_battery()
```

Importing classes and using the standard library:

```python
from car import Car, ElectricCar
import car as c

from random import randint, choice
print(randint(1, 6))
```

## Important Details / Gotchas

- The parent class must appear in the file before the child class, or the child definition fails.
- `__init__` needs two underscores on each side. With only one on each side the method won't run automatically, causing hard-to-find errors.
- `self` must be the first parameter of every method and is never passed explicitly when you call the method.
- Changing an attribute directly (`my_car.odometer_reading = 23`) works, but anyone with access to the program can bypass method-based checks; methods give you control, not security.
- A child's `__init__()` must call `super().__init__(...)` if it needs the parent's attributes.
- Attributes specific to a child belong in the child class; anything shared by all cars belongs in the parent.
- When a class grows large, split related behavior into a separate class and use composition rather than piling on attributes.
- Importing with `from module import *` is discouraged because it hides which classes are used and can create name conflicts.
- If a class in one module depends on a class in another, import the required class into that module or you'll get an error.
- Style: CamelCase class names, lowercase module and instance names, a docstring after every class definition, and two blank lines between classes.
- Modeling real objects involves judgment calls (is range a property of the battery or the car?); there's often no single correct answer.

## Key Takeaways

- Define classes with `__init__()` to set attributes and methods to give instances behavior.
- Create instances and use dot notation to read attributes and call methods.
- Modify attribute values directly or through update and increment methods that can enforce rules.
- Use inheritance and `super()` to build specialized classes, and override methods that don't apply to the child.
- Use composition to keep classes small and focused by making one class an attribute of another.
- Store classes in modules, import only what you need, and use standard-library modules like `random`.
