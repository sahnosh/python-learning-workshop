# 15 — Everyday standard library tools

The standard library includes tools for dates, statistics and text processing. Browse the [library index](https://docs.python.org/3/library/) when looking for a built-in solution.

## Dates and statistics

```python
from datetime import date, timedelta
from statistics import mean, median

start = date(2025, 1, 1)
print(start + timedelta(days=7))
print(mean([2, 4, 9]), median([2, 4, 9]))
```

Dates represent calendar days. For timestamps spanning time zones, use aware datetime objects and the `zoneinfo` module. Statistics functions may raise an exception on empty data.

## Text processing

```python
from collections import Counter

words = "red blue red".split()
print(Counter(words).most_common(1))
```

Use `Counter` for frequency counts and `defaultdict` when missing keys should get a default value. Use `re` for patterns that need more than simple string operations.

## Practice and answer

Calculate the date 30 days after a given date.

```python
from datetime import date, timedelta

def after_thirty_days(day: date) -> date:
    return day + timedelta(days=30)

assert after_thirty_days(date(2025, 1, 1)) == date(2025, 1, 31)
```
