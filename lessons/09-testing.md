# Testing

## Learn

A unit test checks a small behavior. The unittest module discovers test files named test_*.py. Use assertEqual for equality and assertRaises for expected exceptions. Test normal inputs, boundary cases and failures. Run python -m unittest discover -s tests -v from the repository root.

## Try it

Save the following as a Python file and run it.

```python
import unittest

class AdditionTest(unittest.TestCase):
    def test_sum(self):
        self.assertEqual(2 + 3, 5)

if __name__ == "__main__":
    unittest.main()
```

Expected output or result: One passing test.

## Practice

Add a test for an empty list average using examples/basics.py.

See the [solutions](../solutions/README.md) after trying it yourself.

## Arrange, act, assert

```python
import unittest

def double(value):
    return value * 2

class DoubleTests(unittest.TestCase):
    def test_negative(self):
        result = double(-3)
        self.assertEqual(result, -6)

if __name__ == "__main__":
    unittest.main()
```

Name tests after the behavior they verify. Use temporary directories for file tests so they do not change real user data. Test edge cases such as empty input, zero and invalid values. A failing test should make the expected behavior clear.
