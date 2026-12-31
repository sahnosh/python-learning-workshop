# 13 — SQLite databases

SQLite stores a relational database in a local file. Python includes the `sqlite3` module. A table has named columns and rows. A primary key identifies a row.

## Try it

```python
import sqlite3
from contextlib import closing

with closing(sqlite3.connect(":memory:")) as connection:
    connection.execute("CREATE TABLE books (id INTEGER PRIMARY KEY, title TEXT NOT NULL)")
    with connection:
        connection.execute("INSERT INTO books (title) VALUES (?)", ("Python Notes",))
    rows = connection.execute("SELECT id, title FROM books ORDER BY id").fetchall()
    print(rows)
```

The result is `[(1, 'Python Notes')]`. The question mark is a parameter placeholder. Pass values separately from the SQL statement. The connection context commits a successful transaction and rolls back on an exception. It does not close the connection, so this example uses `closing`.

## Practice

Add a second book and query only titles whose id is greater than 1. Use a parameter for the id threshold.

## One answer

```python
import sqlite3
from contextlib import closing

with closing(sqlite3.connect(":memory:")) as db:
    db.execute("CREATE TABLE books (id INTEGER PRIMARY KEY, title TEXT)")
    with db:
        db.executemany("INSERT INTO books (title) VALUES (?)",
                       [("First",), ("Second",)])
    print(db.execute("SELECT title FROM books WHERE id > ?", (1,)).fetchall())
```
