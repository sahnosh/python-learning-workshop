# Capstone — Task tracker

Build a command-line application that adds, lists and completes tasks. Data is saved as JSON in the current directory.

From the repository root run

```sh
python -m projects.task_tracker add "Read chapter 1"
python -m projects.task_tracker list
python -m projects.task_tracker done 1
python -m projects.task_tracker list
```

Use `--file PATH` before the command to choose a different storage file. Task numbers start at 1 and correspond to the current list order.

## Explore

1. Read `core.py` for the data model and operations.
2. Read `__main__.py` for argument parsing and error reporting.
3. Run the tests with `python -m unittest discover -s tests -v`.

## Extend it

Add a command that filters completed tasks. Write tests for an empty list and a list containing both states. Consider how stable identifiers would change the interface if tasks could be deleted.

This teaching example assumes one process writes the file at a time. Malformed JSON is reported as an error. Concurrent writes and recovery from interrupted writes are outside its scope.
