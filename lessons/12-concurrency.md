# Concurrency

## Learn

Threads can help with blocking I/O. asyncio coordinates cooperative tasks using await; blocking calls stall the event loop. Processes can help with CPU-bound Python work. Choose based on workload and measure before optimizing. The example uses a timer to simulate waiting.

## Try it

Save the following as a Python file and run it.

```python
import asyncio

async def job(name):
    await asyncio.sleep(0.01)
    return name

async def main():
    print(await asyncio.gather(job("A"), job("B")))

asyncio.run(main())
```

Expected output or result: ['A', 'B'].

## Practice

Add a third job and predict the result order.

See the [solutions](../solutions/README.md) after trying it yourself.

## Choosing a model

Sequential code is often simplest. For many independent blocking I/O operations, `concurrent.futures.ThreadPoolExecutor` provides a convenient thread pool. For CPU-heavy work, a process pool may be useful. Process workers require importable functions and an entry-point guard on platforms that start new interpreters.

```python
from concurrent.futures import ThreadPoolExecutor

def square(n):
    return n * n

with ThreadPoolExecutor(max_workers=2) as pool:
    print(list(pool.map(square, [1, 2, 3])))
```

This example demonstrates the interface. Small arithmetic tasks usually run faster sequentially because scheduling has overhead. Shared mutable state needs careful coordination.
