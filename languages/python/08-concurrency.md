# 8. Concurrency

[Previous](07-iterators-generators-decorators.md) | [All Python pages](README.md) | [Next](09-projects-types-and-tests.md)

**In short:** use threads or `asyncio` when your program mostly **waits**, and processes when it mostly **calculates**.

**Think of it like this.** Threads are one cook with several pots: while one boils, the cook stirs another. Processes are several cooks in separate kitchens.

![Threads share waiting time, processes share calculation](../images/python-gil.svg)

## The GIL

In standard CPython, the **global interpreter lock** lets only one thread run Python code at a time. A thread gives up the lock while it waits for the network, a disk or a timer.

| Work | Threads | asyncio | Processes |
| --- | --- | --- | --- |
| 100 web requests | Good | Good, and scales further | Wasteful |
| Resizing images in pure Python | No gain | No gain | Good |
| NumPy on large arrays | Often fine, as it can release the GIL | No | Often not needed |

**What is changing:** Python 3.13 added a separate "free-threaded" build without the GIL, and 3.14 made it officially supported. The normal build still has the GIL, so the table above still applies to most jobs.

## Threads for waiting

```python
import time
from concurrent.futures import ThreadPoolExecutor

def fetch(n):
    time.sleep(0.2)                # stands in for a web request
    return n * 10

start = time.perf_counter()
with ThreadPoolExecutor(max_workers=5) as pool:
    results = list(pool.map(fetch, range(5)))     # results keep their order
took = time.perf_counter() - start
print(results, "faster than one by one:", took < 0.9)
```

Output:

```text
[0, 10, 20, 30, 40] faster than one by one: True
```

## The GIL does not make your code safe

`count += 1` is several steps, and a thread can be paused between them. Protect shared data with a lock.

```python
import threading

count = 0
lock = threading.Lock()

def work():
    global count
    for _ in range(20_000):
        with lock:                 # one thread at a time
            count += 1

threads = [threading.Thread(target=work) for _ in range(4)]
for t in threads: t.start()
for t in threads: t.join()
print(count)
```

Output:

```text
80000
```

Better still, share nothing: let each thread return its own result, or pass work through a `queue.Queue`.

## Processes for calculation

```python
from concurrent.futures import ProcessPoolExecutor

def count_primes(limit):
    return sum(all(n % d for d in range(2, int(n ** 0.5) + 1)) for n in range(2, limit))

if __name__ == "__main__":         # required: each process may import this file again
    with ProcessPoolExecutor(max_workers=2) as pool:
        print(list(pool.map(count_primes, [100, 1000])))
```

Output:

```text
[25, 168]
```

Each process has its own memory, so arguments and results are copied between them. Small tasks can end up slower.

## asyncio: many waits in one thread

```python
import asyncio

async def fetch(name, delay):
    await asyncio.sleep(delay)     # lets other tasks run while waiting
    return name

async def main():
    results = await asyncio.gather(fetch("a", 0.2), fetch("b", 0.1))
    print(results)

    limit = asyncio.Semaphore(2)   # at most 2 at once
    async def polite(n):
        async with limit:
            return await fetch(n, 0.01)
    print(await asyncio.gather(*(polite(n) for n in range(4))))

    try:
        async with asyncio.timeout(0.05):          # Python 3.11+
            await fetch("slow", 1)
    except TimeoutError:
        print("gave up")

asyncio.run(main())
```

Output:

```text
['a', 'b']
[0, 1, 2, 3]
gave up
```

- `async def` creates a coroutine. Calling it does nothing until you `await` it or make it a task.
- **One slow normal call blocks everything.** Use async libraries, or `await asyncio.to_thread(slow_function)`.

## Common mistakes

- Using threads to speed up calculation.
- Calling `time.sleep` or `requests.get` inside `async` code.
- Forgetting `await`. You get a coroutine object and a warning.
- Starting thousands of requests with no limit. Be polite to the server.

## Interview questions

**What is the GIL, and why does it exist?**  
A lock that lets one thread run Python code at a time. It keeps reference counting simple and safe.

**Then why use threads at all?**  
Most web programs spend their time waiting, and waiting threads release the lock.

**Threads or asyncio?**  
Threads work with ordinary libraries. asyncio handles far more connections at once, but needs async libraries all the way through.

**Concurrency or parallelism?**  
Concurrency is dealing with many tasks in overlapping time. Parallelism is running them at the same instant.

## Exercises

1. Download 20 pages one by one, then with threads. Record both times.
2. Remove the lock from the counter and raise the loop count. Explain what you see, even if it looks correct.
3. Write a producer and consumer with `asyncio.Queue`.

---

[Previous](07-iterators-generators-decorators.md) | [All Python pages](README.md) | [Next](09-projects-types-and-tests.md)
