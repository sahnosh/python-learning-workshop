# 16 — Debugging and maintainable code

When a program behaves unexpectedly, create the smallest input that reproduces the issue. Compare the actual result with the expected result. Add a test before fixing the behavior.

## Inspect a value

```python
def average(values: list[float]) -> float:
    if not values:
        raise ValueError("Expected at least one value")
    return sum(values) / len(values)

assert average([2, 4]) == 3
```

Use a debugger with `python -m pdb your_file.py`. Enter `n` to move to the next line, `p expression` to inspect a value and `q` to quit. Set breakpoints in your editor when available.

## Style

Use meaningful names, four-space indentation and small functions. Follow [PEP 8](https://peps.python.org/pep-0008/) for conventions. Keep comments focused on reasons and assumptions. Prefer explicit behavior for invalid input. Use logging for operational events in applications that need configurable output.

## Practice

A function returns the first item of a list without checking whether it is empty. Define the desired empty-list behavior, add a test and implement it. One approach is shown below.

```python
def first_or_none(values):
    return values[0] if values else None

assert first_or_none([]) is None
assert first_or_none([0]) == 0
```
