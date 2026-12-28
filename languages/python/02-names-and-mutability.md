# 2. Names, objects and mutability

[Previous](01-first-steps.md) | [All Python pages](README.md) | [Next](03-functions.md)

**In short:** assignment never copies. It puts another name on the same object.

**Think of it like this.** Two people can have different nicknames for the same friend. If the friend gets a haircut, both see it.

![Two names can refer to one list](../images/python-names.svg)

This is the most important page in the Python section. Most puzzling Python bugs start here.

## What can change and what cannot

| Can change (mutable) | Cannot change (immutable) |
| --- | --- |
| `list`, `dict`, `set`, most of your own objects | `int`, `float`, `str`, `bool`, `tuple`, `frozenset` |

```python
a = [1, 2]
b = a                 # same list, two names
b.append(3)
print(a, a is b)

x = 5
y = x
y += 1                # makes a new number and moves the name y
print(x, y)
```

Output:

```text
[1, 2, 3] True
5 6
```

## Copying

```python
import copy

grid = [[0, 0], [0, 0]]
shallow = grid.copy()             # new outer list, same inner lists
deep = copy.deepcopy(grid)
grid[0][0] = 9
print(shallow, deep)

wrong = [[0] * 2] * 2             # the same row, twice
wrong[0][0] = 7
right = [[0] * 2 for _ in range(2)]
right[0][0] = 7
print(wrong, right)
```

Output:

```text
[[9, 0], [0, 0]] [[0, 0], [0, 0]]
[[7, 0], [7, 0]] [[7, 0], [0, 0]]
```

The `wrong` version breaks many grid problems in coding tests.

## How arguments are passed

Python passes the **object itself**. This is called pass by object reference, or pass by assignment.

```python
def add_item(items):
    items.append("new")          # changes the caller's list

def replace(items):
    items = ["other"]            # moves only the local name

data = ["old"]
add_item(data)
replace(data)
print(data)
```

Output:

```text
['old', 'new']
```

Java behaves in the same way for objects. See [Java, page 2](../java/02-memory-and-references.md).

## The default value trap

```python
def add(item, items=[]):         # the list is created ONCE, when def runs
    items.append(item)
    return items

print(add(1), add(2))

def add_fixed(item, items=None):
    items = [] if items is None else items
    items.append(item)
    return items

print(add_fixed(1), add_fixed(2))
```

Output:

```text
[1, 2] [1, 2]
[1] [2]
```

Both calls to `add` return the **same** list, which is why the first result also shows `[1, 2]`.

## `+=` behaves in two ways

```python
a = [1]
b = a
a += [2]                         # changes the list in place
print(b)

a = [1]
b = a
a = a + [2]                      # builds a new list
print(b)
```

Output:

```text
[1, 2]
[1]
```

## How memory is freed

CPython counts how many references each object has, and frees it when the count reaches zero. A second collector finds groups of objects that refer only to each other.

```python
import sys

a = []
b = a
print(sys.getrefcount(a) >= 2)
print(sys.intern("hello world") is sys.intern("hello world"))
```

Output:

```text
True
True
```

CPython also shares small whole numbers and some strings. Never rely on this. It is why `is` sometimes seems to work for numbers and then fails.

## Common mistakes

- Expecting `b = a` to copy a list.
- Changing a list while looping over it. Loop over a copy, or build a new list.
- Thinking a tuple is always safe. `([], 1)` holds a list that can still change.

## Interview questions

**Is Python pass by value or by reference?**  
Neither exactly. The function gets a new name for the same object. Changing the object is visible outside. Reassigning the name is not.

**Why can a list not be a dictionary key?**  
Its contents can change, so its hash would change and the entry would be lost.

**What does `del x` do?**  
It removes the name. The object goes only when nothing else refers to it.

**Shallow or deep copy?**  
Shallow copies the outer container. Deep copies everything inside too, which is slower.

## Exercises

1. Predict the output of every sample above before reading it.
2. Write `rotate(grid)` once so that it changes the grid, and once so that it returns a new one.
3. Explain why `t = ([1], 2); t[0].append(3)` works but `t[0] = []` does not.

---

[Previous](01-first-steps.md) | [All Python pages](README.md) | [Next](03-functions.md)
