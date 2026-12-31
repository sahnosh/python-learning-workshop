# Control flow

## Learn

Use if, elif and else to choose a branch. A for loop visits items in an iterable. A while loop repeats while its condition is true. break exits the nearest loop and continue skips to its next iteration. range excludes its stop value.

## Try it

Save the following as a Python file and run it.

```python
for number in range(1, 6):
    if number % 2 == 0:
        print(number)
```

Expected output or result: 2 then 4.

## Practice

Print the odd numbers from 1 through 9.

See the [solutions](../solutions/README.md) after trying it yourself.

## Branches and repetition

```python
temperature = 18
if temperature < 10:
    print("Cold")
elif temperature < 25:
    print("Mild")
else:
    print("Warm")

remaining = 3
while remaining > 0:
    print(remaining)
    remaining -= 1
```

A condition can use comparisons such as `0 <= score <= 100`. Update a while-loop condition so the loop can terminate. Use `enumerate(items, start=1)` when both a position and an item are needed.

## Practice further

Write a loop that sums the multiples of three below 100. Check the result against `sum(range(0, 100, 3))`.
