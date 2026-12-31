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
