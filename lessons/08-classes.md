# Classes

## Learn

Classes combine state and behavior. __init__ initializes a new instance. Instance methods receive self as their first argument. A dataclass can generate common methods for data-focused classes. Prefer composition when one object simply uses another.

## Try it

Save the following as a Python file and run it.

```python
from dataclasses import dataclass

@dataclass
class Book:
    title: str
    pages: int

print(Book("Notes", 120).title)
```

Expected output or result: Notes.

## Practice

Add a method that estimates reading time at 30 pages per hour.

See the [solutions](../solutions/README.md) after trying it yourself.

## Instance state and methods

```python
class Counter:
    def __init__(self):
        self.value = 0

    def increment(self):
        self.value += 1
        return self.value

counter = Counter()
print(counter.increment())
```

Each instance has its own `value`. A class attribute is shared through the class unless shadowed on an instance. Use properties when attribute access needs a small amount of computation or validation.

## Composition

A `Library` can contain a list of `Book` objects. This keeps ownership of the collection separate from book behavior. Inheritance is useful when a subclass genuinely supports the interface of its parent.
