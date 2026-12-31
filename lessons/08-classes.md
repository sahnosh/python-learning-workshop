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
