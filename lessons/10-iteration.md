# Iteration and generators

## Learn

An iterable can produce an iterator. An iterator yields items one at a time and raises StopIteration when exhausted. A generator function uses yield to create an iterator lazily. Generator expressions can reduce memory use when processing streams.

## Try it

Save the following as a Python file and run it.

```python
def squares(limit):
    for n in range(limit):
        yield n * n

print(list(squares(4)))
```

Expected output or result: [0, 1, 4, 9].

## Practice

Write a generator that yields even numbers below a limit.

See the [solutions](../solutions/README.md) after trying it yourself.

## Lazy processing

```python
from itertools import islice

def count_up():
    n = 0
    while True:
        yield n
        n += 1

print(list(islice(count_up(), 5)))
```

The generator retains its position between yields. An exhausted generator cannot be restarted; call the function again to create a new one. Use `next(iterator, default)` when an iterator may be empty. Avoid converting an unbounded iterator to a list.
