# 14 — Processing tabular data

The `csv` module reads and writes comma-separated records. Use `newline=""` when opening CSV files and specify an encoding. Values are strings unless you convert them.

## Try it

```python
import csv
from io import StringIO

source = StringIO("name,score\nAda,90\nLin,85\n")
rows = csv.DictReader(source)
scores = [int(row["score"]) for row in rows]
print(sum(scores) / len(scores))
```

The output is `87.5`. Real files can have missing fields or invalid numbers. Decide whether to reject those records or report them for correction. Check for an empty dataset before dividing.

## Practice

Write a function that returns the names of students scoring at least 90. Test it with an empty input and a boundary score of 90.

## One answer

```python
import csv
from io import StringIO

def high_scorers(text: str) -> list[str]:
    return [row["name"] for row in csv.DictReader(StringIO(text))
            if int(row["score"]) >= 90]

assert high_scorers("name,score\nAda,90\nLin,85\n") == ["Ada"]
assert high_scorers("name,score\n") == []
```
