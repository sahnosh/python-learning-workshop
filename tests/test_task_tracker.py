import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from projects.task_tracker.core import add_task, complete_task, load_tasks, save_tasks


class TaskTrackerTests(unittest.TestCase):
    def test_add_and_complete(self):
        tasks = []
        add_task(tasks, "  Read  ")
        self.assertEqual(tasks[0].title, "Read")
        self.assertFalse(tasks[0].done)
        complete_task(tasks, 1)
        self.assertTrue(tasks[0].done)

    def test_invalid_title(self):
        with self.assertRaises(ValueError):
            add_task([], "   ")

    def test_invalid_number(self):
        for number in (0, 1, -1):
            with self.subTest(number=number), self.assertRaises(ValueError):
                complete_task([], number)

    def test_round_trip(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "tasks.json"
            self.assertEqual(load_tasks(path), [])
            tasks = []
            add_task(tasks, "Study")
            save_tasks(path, tasks)
            self.assertEqual(load_tasks(path), tasks)

    def test_invalid_json(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "tasks.json"
            path.write_text("{", encoding="utf-8")
            with self.assertRaises(json.JSONDecodeError):
                load_tasks(path)


if __name__ == "__main__":
    unittest.main()
