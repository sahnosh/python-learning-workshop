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
