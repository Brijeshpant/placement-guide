# 7. Iterators, generators and decorators

[Previous](06-errors-and-files.md) | [All Python pages](README.md) | [Next](08-concurrency.md)

**In short:** a generator makes values one at a time, when asked. A decorator wraps a function to add something around it.

## What a `for` loop really does

```python
nums = iter([10, 20])        # ask the list for an iterator
print(next(nums), next(nums))
try:
    next(nums)
except StopIteration:
    print("finished")        # this is how the loop knows when to stop
```

Output:

```text
10 20
finished
```

- An **iterable** can give you an iterator: lists, strings, files, dictionaries.
- An **iterator** remembers its place and gives the next value. It can be used only once.

## Generators

**Think of it like this.** A list is a printed book. A generator is a storyteller who gives the next line only when you ask, and remembers where they stopped.

![A generator pauses at each yield](../images/python-generator.svg)

```python
def countdown(n):
    print("starting")
    while n > 0:
        yield n                  # hand over a value, and pause here
        n -= 1
    print("ending")

c = countdown(2)                 # nothing runs yet
print("created")
print(next(c))
print(list(c))                   # continues from where it paused
print(list(c))                   # used up
```

Output:

```text
created
starting
2
ending
[1]
[]
```

**Why use one?** Memory. Here is a pipeline that never holds all the data:

```python
import sys

def read(lines):
    for line in lines:
        yield line.strip()

def errors(lines):
    return (line for line in lines if line.startswith("ERROR"))

log = ["INFO ok", "ERROR disk", "ERROR net"]
print(list(errors(read(log))))
print(sys.getsizeof([0] * 100_000) > 100 * sys.getsizeof(n for n in range(100_000)))
```

Output:

```text
['ERROR disk', 'ERROR net']
True
```

`yield from other` passes along every value from another generator.

## Useful tools in `itertools`

```python
from itertools import accumulate, chain, combinations, groupby, islice, pairwise

print(list(accumulate([3, 4, -1, 2])))              # running totals
print(list(combinations("ABC", 2)))
print(list(pairwise([1, 4, 9])))                     # Python 3.10+
print(list(chain([1], [2, 3])), list(islice(range(100), 3)))
for key, group in groupby(sorted(["ant", "bee", "ape"]), key=lambda w: w[0]):
    print(key, list(group))                          # sort first!
```

Output:

```text
[3, 7, 6, 8]
[('A', 'B'), ('A', 'C'), ('B', 'C')]
[(1, 4), (4, 9)]
[1, 2, 3] [0, 1, 2]
a ['ant', 'ape']
b ['bee']
```

## Decorators

`@timed` above a function means `function = timed(function)`.

```python
import functools

def logged(fn):
    @functools.wraps(fn)                 # keeps the original name and help text
    def wrapper(*args, **kwargs):
        print("calling", fn.__name__, args)
        result = fn(*args, **kwargs)
        print("got", result)
        return result
    return wrapper

@logged
def add(a, b):
    return a + b

add(2, 3)
print(add.__name__)
```

Output:

```text
calling add (2, 3)
got 5
add
```

**With settings**, you need one more level:

```python
import functools

def retry(times):
    def decorate(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return fn(*args, **kwargs)
                except ConnectionError:
                    if attempt == times:
                        raise
                    print("retrying after attempt", attempt)
        return wrapper
    return decorate

calls = []

@retry(times=3)
def fetch():
    calls.append(1)
    if len(calls) < 3:
        raise ConnectionError
    return "data"

print(fetch())
```

Output:

```text
retrying after attempt 1
retrying after attempt 2
data
```

You have already used decorators: `@property`, `@lru_cache`, `@dataclass`, and FastAPI's `@app.get`.

## Common mistakes

- Using a generator twice. The second time it is empty.
- Forgetting `return wrapper`, or forgetting to return the function's result.
- Using `groupby` without sorting first.
- Building a full list just to add it up. `sum(x for x in ...)` needs no list.

## Interview questions

**`yield` or `return`?**  
`return` ends the function. `yield` pauses it and keeps its variables.

**Iterable or iterator?**  
An iterable can be looped over many times. An iterator is one pass through it.

**Why use `functools.wraps`?**  
Without it, the function's name and help text become those of the wrapper, which confuses debugging and tools.

**In what order do stacked decorators apply?**  
From the bottom up when defined, and from the top down when called.

## Exercises

1. Write a generator for Fibonacci numbers, and take the first 10.
2. Write `chunks(items, size)`.
3. Write `@timed` that prints how long a function took.
4. Write a decorator that refuses negative arguments.

<details>
<summary>Answers to 1 and 2</summary>

```python
from itertools import islice

def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

def chunks(items, size):
    for i in range(0, len(items), size):
        yield items[i:i + size]

print(list(islice(fibonacci(), 10)))
print(list(chunks([1, 2, 3, 4, 5], 2)))
```

Output:

```text
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
[[1, 2], [3, 4], [5]]
```

</details>

---

[Previous](06-errors-and-files.md) | [All Python pages](README.md) | [Next](08-concurrency.md)
