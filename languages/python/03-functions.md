# 3. Functions

[Previous](02-names-and-mutability.md) | [All Python pages](README.md) | [Next](04-collections.md)

**In short:** a function is a value like any other. You can store it, pass it to another function, and return it.

**Think of it like this.** A recipe card. You can follow it, hand it to someone else, or keep it in a drawer for later.

## Ways to receive arguments

```python
def book(name, seats=1, *extras, paid=False, **details):
    print(name, seats, extras, paid, details)

book("Asha")
book("Dev", 2, "lunch", "bus", paid=True, city="Pune")

def area(width, /, *, height):     # before / : by position only. after * : by name only
    return width * height

print(area(3, height=4))

nums, opts = [1, 5], {"end": "!\n"}
print(*nums, **opts)               # * and ** also unpack
```

Output:

```text
Asha 1 () False {}
Dev 2 ('lunch', 'bus') True {'city': 'Pune'}
12
1 5!
```

| Form | Collects |
| --- | --- |
| `*args` | Extra positional arguments, as a tuple |
| `**kwargs` | Extra named arguments, as a dictionary |

## Where names are looked up: LEGB

Python searches **L**ocal, then **E**nclosing functions, then **G**lobal, then **B**uilt-in.

```python
total = 0

def outer():
    count = 0
    def inner():
        nonlocal count           # change the enclosing one, not a new local
        count += 1
        return count
    inner()
    return inner()

print(outer(), total)

def broken():
    try:
        print(total)             # local, because it is assigned below
        total = 5
    except UnboundLocalError:
        print("total is local in this whole function")

broken()
```

Output:

```text
2 0
total is local in this whole function
```

Avoid `global`. Pass values in and return results instead.

## Closures

An inner function remembers the variables around it, even after the outer one has finished.

```python
def multiplier(factor):
    def multiply(n):
        return n * factor
    return multiply

double, triple = multiplier(2), multiplier(3)
print(double(10), triple(10))

late = [lambda: i for i in range(3)]        # all look up the same i, later
fixed = [lambda i=i: i for i in range(3)]   # each keeps its own i
print([f() for f in late], [f() for f in fixed])
```

Output:

```text
20 30
[2, 2, 2] [0, 1, 2]
```

## Functions as arguments

```python
students = [("Dev", 8.0), ("Asha", 9.1), ("Bala", 8.0)]
print(sorted(students, key=lambda s: (-s[1], s[0])))
print(max(students, key=lambda s: s[1])[0])
print([s[0] for s in students if s[1] > 8])
```

Output:

```text
[('Asha', 9.1), ('Bala', 8.0), ('Dev', 8.0)]
Asha
['Asha']
```

`key=lambda s: (-s[1], s[0])` means highest score first, then by name. It is worth learning by heart. A comprehension is usually clearer than `map` and `filter`.

## Remembering results

```python
from functools import lru_cache

@lru_cache(maxsize=None)
def ways(n):                       # climbing stairs
    return 1 if n <= 1 else ways(n - 1) + ways(n - 2)

print(ways(80))
print(ways.cache_info().misses)
```

Output:

```text
37889062373143906
81
```

Without the cache, `ways(80)` would take longer than a lifetime. This is dynamic programming in one line. See [the DP topic](../../dsa/15-dynamic-programming.md).

Python has no special handling for deep recursion, and stops at about 1,000 calls by default. Use a loop for very deep problems.

## Common mistakes

- A changeable default value. See [page 2](02-names-and-mutability.md).
- Forgetting `return`. The function then gives `None`.
- Writing `sort_key()` where `sort_key` is needed. The brackets call it at once.
- Returning different types in different cases.

## Interview questions

**What are `*args` and `**kwargs`?**  
Extra positional arguments as a tuple, and extra named ones as a dictionary. They let a wrapper accept anything.

**What is a closure?**  
A function together with the outside variables it uses.

**Lambda or def?**  
A lambda is one expression with no name. Use it for short keys, and `def` for everything else.

**What is a pure function?**  
One whose result depends only on its inputs and which changes nothing outside. It is easy to test and safe to cache.

## Exercises

1. Write `average(*numbers)` that handles no numbers.
2. Write `counter()` that returns a function giving 1, 2, 3 on each call.
3. Sort words by length, then alphabetically.
4. Write `compose(f, g)` so that `compose(f, g)(x)` is `f(g(x))`.

<details>
<summary>Answers to 2 and 4</summary>

```python
def counter():
    n = 0
    def step():
        nonlocal n
        n += 1
        return n
    return step

def compose(f, g):
    return lambda x: f(g(x))

c = counter()
print(c(), c(), c())
print(compose(str, abs)(-5) + "!")
```

Output:

```text
1 2 3
5!
```

</details>

---

[Previous](02-names-and-mutability.md) | [All Python pages](README.md) | [Next](04-collections.md)
