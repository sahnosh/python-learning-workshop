# Collections

## Learn

Lists are ordered and mutable. Tuples are ordered and immutable, though their elements may be mutable. Dictionaries map hashable keys to values. Sets store unique hashable elements and support membership tests. Use dict.get when a key may be absent.

## Try it

Save the following as a Python file and run it.

```python
scores = {"Ada": 90, "Lin": 85}
scores["Sam"] = 92
print(scores.get("Ada"))
print(len(set([1, 1, 2])))
```

Expected output or result: 90 then 2.

## Practice

Count how often each word appears in a list.

See the [solutions](../solutions/README.md) after trying it yourself.

## Comprehensions and copying

```python
numbers = [1, 2, 3, 4]
squares = [n * n for n in numbers if n % 2 == 0]
copy = numbers.copy()
copy.append(5)
print(squares, numbers)
```

Assignment binds another name to the same object. A shallow copy creates a new outer container but shares nested objects. Use `zip` to pair corresponding items, and remember it stops at the shortest input by default.

## Choosing a container

Use a list for a changing sequence, a tuple for a fixed record, a dictionary for key-based lookup, and a set for distinct values. Dictionary keys must be hashable. Use `sorted(items)` to make a new sorted list and `items.sort()` to sort a list in place.
