# Type hints

## Learn

Type hints document expected values and support static analysis. Python generally does not enforce annotations at runtime. Use list[str] for a list of strings and str | None for an optional string. Validate external input separately.

## Try it

Save the following as a Python file and run it.

```python
def first(names: list[str]) -> str | None:
    return names[0] if names else None

print(first(["Ada", "Lin"]))
```

Expected output or result: Ada.

## Practice

Annotate a function that counts strings in a list.

See the [solutions](../solutions/README.md) after trying it yourself.
