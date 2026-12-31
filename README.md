# Python Tutorial

A practical, English-language Python course for beginners and returning developers. Learn by reading short lessons, running examples, and building a small command-line project.

## Start here

Install Python 3.11 or newer from [python.org](https://www.python.org/downloads/). On Windows, use `py` if `python` is unavailable. On macOS or Linux, you may need `python3`.

```sh
python --version
python examples/basics.py
python -m unittest discover -s tests -v
```

No third-party packages are required. Run commands from the repository root.

## Learning path

| Stage | Lessons |
| --- | --- |
| Foundations | [01 Getting started](lessons/01-getting-started.md) · [02 Types and operators](lessons/02-types.md) · [03 Control flow](lessons/03-control-flow.md) |
| Core Python | [04 Collections](lessons/04-collections.md) · [05 Functions](lessons/05-functions.md) · [06 Files and exceptions](lessons/06-files.md) |
| Design | [07 Modules and environments](lessons/07-modules.md) · [08 Classes](lessons/08-classes.md) · [09 Testing](lessons/09-testing.md) |
| Beyond basics | [10 Iteration](lessons/10-iteration.md) · [11 Type hints](lessons/11-typing.md) · [12 Concurrency](lessons/12-concurrency.md) |
| Applied Python | [13 Databases](lessons/13-databases.md) · [14 Tabular data](lessons/14-data-processing.md) · [15 Standard library](lessons/15-standard-library.md) · [16 Debugging and style](lessons/16-debugging-style.md) |
| Practice | [Capstone](projects/task_tracker/README.md) · [Solutions](solutions/README.md) |

For each lesson, predict the output before running the example. Complete the exercise without looking at the solution, then write a test for your result.

## Project layout

- `lessons/` contains explanations and exercises.
- `examples/` contains runnable demonstrations.
- `projects/task_tracker/` contains the capstone application.
- `tests/` contains standard-library unit tests.
- `solutions/` contains exercise answers.

## Further reading

The [official Python tutorial](https://docs.python.org/3/tutorial/) and [language reference](https://docs.python.org/3/reference/) provide deeper coverage. Use the documentation matching your installed Python version.

## Contributing

Improve an explanation or add a test in a branch. Run the test suite before opening a pull request. Keep examples portable and avoid adding dependencies without a clear need.

## License

Code and prose are distributed under the MIT License. See [LICENSE](LICENSE).
