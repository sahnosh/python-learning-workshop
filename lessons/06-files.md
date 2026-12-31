# Files and exceptions

## Learn

Use pathlib.Path for paths and with to close files reliably. Specify UTF-8 for text files. Catch specific exceptions when you can recover. A finally block runs after try whether or not an exception occurs. JSON is useful for simple structured data.

## Try it

Save the following as a Python file and run it.

```python
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "note.txt"
    path.write_text("Hello", encoding="utf-8")
    print(path.read_text(encoding="utf-8"))
```

Expected output or result: Hello.

## Practice

Write a function that reads a text file and returns its line count.

See the [solutions](../solutions/README.md) after trying it yourself.
