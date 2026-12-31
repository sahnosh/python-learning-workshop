# Functions

## Learn

Define a function with def and return a value explicitly. Parameters receive arguments when called. Default arguments are evaluated once at definition time, so use None when a fresh mutable value is needed. Keep functions focused on one job.

## Try it

Save the following as a Python file and run it.

```python
def greet(name: str, prefix: str = "Hello") -> str:
    return f"{prefix}, {name}!"

print(greet("Ada"))
```

Expected output or result: Hello, Ada!.

## Practice

Write a function that returns the larger of two numbers.

See the [solutions](../solutions/README.md) after trying it yourself.

## Arguments and scope

```python
def total(prices, *, discount=0.0):
    return sum(prices) * (1 - discount)

print(total([10, 20], discount=0.1))
```

The asterisk makes `discount` keyword-only. Local variables normally exist within the function call. A function without an explicit return returns `None`. Use `*args` for extra positional arguments and `**kwargs` for extra keyword arguments when an interface needs them.

## Mutable defaults

```python
def collect(value, items=None):
    if items is None:
        items = []
    items.append(value)
    return items
```

This creates a fresh list for each call that omits `items`. Add a docstring explaining behavior when the function is not self-explanatory.
