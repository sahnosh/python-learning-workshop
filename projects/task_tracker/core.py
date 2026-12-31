"""Task storage and operations."""
from dataclasses import asdict, dataclass
import json
from pathlib import Path


@dataclass
class Task:
    title: str
    done: bool = False


def add_task(tasks: list[Task], title: str) -> None:
    title = title.strip()
    if not title:
        raise ValueError("Task title must not be empty")
    tasks.append(Task(title))


def complete_task(tasks: list[Task], number: int) -> None:
    if not 1 <= number <= len(tasks):
        raise ValueError("Task number is out of range")
    tasks[number - 1].done = True


def load_tasks(path: Path) -> list[Task]:
    if not path.exists():
        return []
    data = json.loads(path.read_text(encoding="utf-8"))
    return [Task(**item) for item in data]


def save_tasks(path: Path, tasks: list[Task]) -> None:
    path.write_text(json.dumps([asdict(task) for task in tasks], indent=2) + "\n",
                    encoding="utf-8")
