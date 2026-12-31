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
