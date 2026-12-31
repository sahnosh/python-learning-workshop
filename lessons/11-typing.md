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

## More useful annotations

```python
from collections.abc import Iterable

def total(values: Iterable[float]) -> float:
    return sum(values, 0.0)
```

Accept an iterable when the function only needs to loop over its argument. Use `dict[str, int]` for a mapping with string keys and integer values. Annotate return types and optional values where they clarify the interface. A type checker can flag mismatches before execution.
