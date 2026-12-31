# Types and operators

## Learn

Integers and floats represent numbers. Strings are immutable sequences of Unicode characters. Use int() to convert a valid integer string, and handle ValueError for invalid input. Division with / returns a float, while // performs floor division. Comparisons produce booleans.

## Try it

Save the following as a Python file and run it.

```python
quantity = int("3")
price = 2.5
print(quantity * price)
print(7 // 2, 7 % 2)
```

Expected output or result: 7.5 then 3 1.

## Practice

Calculate the area of a rectangle using width and height.

See the [solutions](../solutions/README.md) after trying it yourself.

## Strings and conversion

```python
word = "Python"
print(word[0])       # P
print(word[1:4])     # yth
print(f"Length: {len(word)}")
print(int("42") + 1)
```

Indexes start at zero. A slice excludes its stop position. Negative indexes count from the end. Strings cannot be changed in place. Methods such as `lower()` return a new string.

## Numeric details

Floating-point values can have small representation errors. Use `math.isclose` for approximate comparisons. For exact decimal arithmetic, consider `decimal.Decimal` constructed from strings.

```python
from math import isclose
print(isclose(0.1 + 0.2, 0.3))
```

Use `and`, `or` and `not` to combine conditions. Boolean operators short-circuit when the result is already determined.
