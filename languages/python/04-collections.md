# 4. Collections

[Previous](03-functions.md) | [All Python pages](README.md) | [Next](05-object-oriented-python.md)

**In short:** a list keeps order, a dictionary finds by key, a set answers "is it there?", and a tuple is a fixed record.

## Which one do I need?

| You need | Use | Main costs |
| --- | --- | --- |
| Items in order | `list` | index O(1), append O(1) on average, insert or remove at front O(n) |
| Find by key | `dict` | O(1) on average, keeps the order added |
| Fast membership, no repeats | `set` | O(1) on average, no order |
| A fixed record, or a key | `tuple` | index O(1) |
| Both ends | `collections.deque` | O(1) at both ends |
| Smallest item next | `heapq` on a list | push and pop O(log n) |
| Counting | `collections.Counter` | O(n) to build |

`x in my_list` is O(n). `x in my_set` is O(1). Changing one to the other often turns a slow solution into a fast one.

## Lists

```python
nums = [5, 2, 9]
nums.append(1)
nums.insert(0, 7)
last = nums.pop()
print(nums, last)
print(sorted(nums), nums)          # sorted gives a new list
print(nums.sort(), nums)           # sort changes the list and returns None

first, *middle, end = [1, 2, 3, 4]
print(first, middle, end)
```

Output:

```text
[7, 5, 2, 9] 1
[2, 5, 7, 9] [7, 5, 2, 9]
None [2, 5, 7, 9]
1 [2, 3] 4
```

## Dictionaries

```python
marks = {"Asha": 91, "Dev": 78}
marks["Bala"] = 85
print(marks.get("Zoya"), marks.get("Zoya", 0))
for name, mark in marks.items():
    print(name, mark, end="; ")
print()
print(max(marks, key=marks.get))
print({**marks, "Dev": 80} == marks | {"Dev": 80})     # merge, the right side wins
```

Output:

```text
None 0
Asha 91; Dev 78; Bala 85; 
Asha
True
```

**How it works inside.** Python hashes the key, uses the hash to choose a slot, and compares keys if the slot is taken. It then tries other slots until it finds a match or a gap. The table grows as it fills.

## Sets

```python
have = {"python", "sql", "git"}
need = {"python", "sql", "docker"}
print(sorted(have & need), sorted(need - have), len(have | need))

items = [3, 1, 3, 2, 1]
print(list(dict.fromkeys(items)))   # remove repeats, keep order
```

Output:

```text
['python', 'sql'] ['docker'] 4
[3, 1, 2]
```

`{}` is an empty **dictionary**. Write `set()` for an empty set.

## Comprehensions

```python
print([n * n for n in range(6) if n % 2])
print({w: len(w) for w in ["ai", "java"]})
print([x for row in [[1, 2], [3]] for x in row])   # read the loops left to right
print(sum(n * n for n in range(1000)))             # no list is built
```

Output:

```text
[1, 9, 25]
{'ai': 2, 'java': 4}
[1, 2, 3]
332833500
```

If it needs more than two parts, write a normal loop.

## The `collections` module

```python
from collections import Counter, defaultdict, deque, namedtuple

print(Counter("banana").most_common(2))

groups = defaultdict(list)
for word in ["ant", "bee", "ape"]:
    groups[word[0]].append(word)
print(dict(groups))

recent = deque(maxlen=3)
for n in range(6):
    recent.append(n)
print(recent)

Point = namedtuple("Point", "x y")
p = Point(2, 5)
print(p.y, p)
```

Output:

```text
[('a', 3), ('n', 2)]
{'a': ['ant', 'ape'], 'b': ['bee']}
deque([3, 4, 5], maxlen=3)
5 Point(x=2, y=5)
```

## Heaps

```python
import heapq

tasks = [(3, "email"), (1, "fix bug"), (2, "review")]
heapq.heapify(tasks)
print(heapq.heappop(tasks))
print(heapq.nlargest(2, [5, 1, 8, 3]))
```

Output:

```text
(1, 'fix bug')
[8, 5]
```

## Common mistakes

- `list.pop(0)` in a loop, which is O(n^2). Use a `deque`.
- `new = old.sort()`. This sets `new` to `None`.
- Removing from a list while looping over it, which skips items.
- Using `d[key]` when the key may be missing.
- Relying on the order of a set.

## Interview questions

**List or tuple?**  
A list is for items that may change. A tuple is a fixed record, and can be a key if everything inside can be hashed.

**Do dictionaries keep order?**  
Yes, the order in which keys were added. The language promises this from Python 3.7.

**What can be a dictionary key?**  
Anything hashable: its hash never changes, and equal keys have equal hashes.

**How does Python sort?**  
With a stable O(n log n) method that is fast on data that is already partly in order.

## Exercises

1. Find the first character that does not repeat.
2. Group anagrams.
3. Merge two dictionaries by adding values for shared keys.
4. Turn a grid's rows into columns in one line.

<details>
<summary>Answers to 1 and 4</summary>

```python
from collections import Counter

word = "swiss"
counts = Counter(word)
print(next((c for c in word if counts[c] == 1), None))
print([list(col) for col in zip(*[[1, 2, 3], [4, 5, 6]])])
```

Output:

```text
w
[[1, 4], [2, 5], [3, 6]]
```

</details>

---

[Previous](03-functions.md) | [All Python pages](README.md) | [Next](05-object-oriented-python.md)
