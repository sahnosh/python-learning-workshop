# Getting started

## Learn

Python executes statements in order. Save code in a .py file and run it from a terminal. Use the interactive prompt for quick experiments. Indentation defines blocks, so use four spaces consistently.

## Try it

Save the following as a Python file and run it.

```python
name = "Ada"
print(f"Hello, {name}!")
```

Expected output or result: Hello, Ada!.

## Practice

Change the name and print a second greeting.

See the [solutions](../solutions/README.md) after trying it yourself.

## Setting up

Check your installation with `python --version`. Create a file named `hello.py` in a folder you can find again. Open a terminal in that folder and run `python hello.py`. On Windows, `py hello.py` is another option. A terminal command and Python source belong in different places.

## Input and output

```python
name = input("What is your name? ")
print("Welcome,", name.strip())
```

`input` returns a string even when the user types digits. `strip` removes whitespace at both ends. Comments begin with `#` and continue to the end of the line. Use descriptive names such as `total_price` for variables.

## Reading errors

A traceback shows the call sequence and ends with the exception type and message. Start at the last line, then find the relevant line in your own file. Check spelling and indentation first.
