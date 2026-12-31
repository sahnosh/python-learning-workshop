"""Run with python -m projects.task_tracker."""
import argparse
from pathlib import Path

from .core import add_task, complete_task, load_tasks, save_tasks


def main() -> None:
    parser = argparse.ArgumentParser(description="Manage a local task list")
    parser.add_argument("--file", type=Path, default=Path("tasks.json"))
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list")
    add = commands.add_parser("add")
    add.add_argument("title")
    done = commands.add_parser("done")
    done.add_argument("number", type=int)
    args = parser.parse_args()
    try:
        tasks = load_tasks(args.file)
        if args.command == "add":
            add_task(tasks, args.title)
            save_tasks(args.file, tasks)
        elif args.command == "done":
            complete_task(tasks, args.number)
            save_tasks(args.file, tasks)
        else:
            for number, task in enumerate(tasks, 1):
                mark = "x" if task.done else " "
                print(f"{number}. [{mark}] {task.title}")
    except (OSError, ValueError, TypeError) as exc:
        parser.exit(1, f"Error: {exc}\n")


if __name__ == "__main__":
    main()
