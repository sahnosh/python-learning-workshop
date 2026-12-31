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

## JSON and error handling

```python
import json
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "settings.json"
    path.write_text(json.dumps({"theme": "light"}), encoding="utf-8")
    try:
        settings = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Could not read settings: {exc}")
    else:
        print(settings["theme"])
```

The `else` block runs when the try block succeeds. JSON represents objects, arrays, strings, numbers, booleans and null. A decoded object may still have unexpected fields or types, so check data before relying on its shape.
