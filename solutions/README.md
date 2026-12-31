# Practice solutions

These are one possible answer for each lesson. Try the exercise first, then compare your approach.

## 01 Getting started

```python
for name in ("Ada", "Grace"):
    print(f"Hello, {name}!")
```

## 02 Types

```python
width, height = 4, 6
print(width * height)
```

## 03 Control flow

```python
for number in range(1, 10, 2):
    print(number)
```

## 04 Collections

```python
def word_counts(words):
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts
```

## 05 Functions

```python
def larger(a, b):
    return a if a >= b else b
```

## 06 Files

```python
from pathlib import Path

def line_count(path: Path) -> int:
    with path.open(encoding="utf-8") as stream:
        return sum(1 for _ in stream)
```

## 07 Modules

Save this as `greeting.py`.

```python
def greet(name):
    return f"Hello, {name}!"
```

In a second file in the same directory, write

```python
from greeting import greet

print(greet("Ada"))
```

## 08 Classes

```python
from dataclasses import dataclass

@dataclass
class Book:
    title: str
    pages: int

    def reading_hours(self) -> float:
        return self.pages / 30
```

## 09 Testing

```python
import unittest
from examples.basics import average

class AverageTests(unittest.TestCase):
    def test_empty(self):
        with self.assertRaises(ValueError):
            average([])
```

## 10 Iteration

```python
def evens(limit):
    yield from range(0, limit, 2)
```

## 11 Typing

```python
def count_strings(values: list[str]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for value in values:
        counts[value] = counts.get(value, 0) + 1
    return counts
```

## 12 Concurrency

```python
import asyncio

async def job(name: str) -> str:
    await asyncio.sleep(0.01)
    return name

async def main() -> None:
    print(await asyncio.gather(job("A"), job("B"), job("C")))

asyncio.run(main())
```

The result is `['A', 'B', 'C']` because gather returns results in input order.
