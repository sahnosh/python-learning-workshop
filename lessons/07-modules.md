# Modules and environments

## Learn

A module is a Python file that can be imported. Packages organize modules in directories. The __name__ guard runs code only when the file is executed directly. Create an isolated environment with python -m venv .venv. Activate it with .venv\\Scripts\\Activate.ps1 on Windows PowerShell or source .venv/bin/activate on macOS and Linux. Install project dependencies through python -m pip.

## Try it

Save the following as a Python file and run it.

```python
import math

if __name__ == "__main__":
    print(math.sqrt(81))
```

Expected output or result: 9.0.

## Practice

Create a module containing a function and import it from a second file.

See the [solutions](../solutions/README.md) after trying it yourself.

## Organizing a package

A directory with an `__init__.py` file can be a regular package. For a package named `school`, a file `school/grades.py` can be imported with `from school.grades import average`. Run a package entry point with `python -m school` when it contains `__main__.py`.

## Dependencies

For a project with external dependencies, record them in project metadata or a requirements file. Create a virtual environment per project. After activation, `python -m pip --version` shows which interpreter owns pip. This course uses only the standard library.
