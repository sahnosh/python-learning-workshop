"""Run with python examples/basics.py."""
def average(values: list[float]) -> float:
    """Return the arithmetic mean of a nonempty list."""
    if not values:
        raise ValueError("values must not be empty")
    return sum(values) / len(values)


if __name__ == "__main__":
    scores = [80.0, 90.0, 100.0]
    print(f"Average: {average(scores):.1f}")
