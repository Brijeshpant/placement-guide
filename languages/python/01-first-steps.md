# 1. First steps in Python

[All Python pages](README.md) | [Next](02-names-and-mutability.md)

**In short:** Python runs your file line by line, and a variable is a name attached to a value.

**Think of it like this.** Most languages use boxes that hold values. Python uses sticky labels that you put on values.

## Running code

- Type `python3` for an interactive prompt, or run a file with `python3 hello.py`.
- Python first turns your code into bytecode, then a virtual machine runs it. The usual version is called **CPython**.
- Spaces matter. The indented lines after a `:` belong together. Use 4 spaces.

## Types you use every day

```python
count = 3                    # int: no size limit
price = 99.5                 # float: approximate
name = "Asha"                # str: cannot change
ready = True                 # bool
nothing = None               # "no value"

print(type(count).__name__, type(price).__name__, type(nothing).__name__)
print(2 ** 100)
print(7 / 2, 7 // 2, 7 % 2)
print(-7 // 2)               # rounds DOWN, not towards zero
print(0.1 + 0.2 == 0.3)
```

Output:

```text
int float NoneType
1267650600228229401496703205376
3.5 3 1
-4
False
```

For money, use whole paise or `decimal.Decimal("0.10")`. To compare floats, use `math.isclose`.

Python is **dynamically typed**: a name can move to a value of another type. It is also **strongly typed**: `"3" + 4` is an error, not a guess.

## True and false values

These count as false: `False`, `None`, `0`, `""`, `[]`, `{}`, `set()`. Everything else is true.

```python
def label(marks):
    if marks is None:              # ask about None with "is"
        return "not taken"
    if not marks:                  # true for 0 as well!
        return "zero"
    return "scored"

print(label(None), label(0), label(55))
print("" or "default")             # "or" gives the first true value
print(1 < 5 < 10)                  # comparisons can be chained
```

Output:

```text
not taken zero scored
default
True
```

`if not marks` alone would treat 0 and "not taken" as the same. That is a very common bug.

## Strings

```python
text = "  Placement Guide  "
clean = text.strip()
print(clean.lower(), len(clean))
print(clean[0], clean[-1], clean[0:5], clean[::-1])
print("a,b,c".split(","), "-".join(["x", "y"]))

score, total = 45, 60
print(f"{score}/{total} = {score / total:.1%}")
print(f"{score=} {1234567:,}")
```

Output:

```text
placement guide 15
P e Place ediuG tnemecalP
['a', 'b', 'c'] x-y
45/60 = 75.0%
score=45 1,234,567
```

**Slices** are `[start:stop:step]`, and `stop` is not included. A slice never gives an index error.

## Decisions and loops

```python
for i, name in enumerate(["Asha", "Dev"], start=1):
    print(i, name)

for name, mark in zip(["Asha", "Dev"], [91, 78]):
    print(name, mark)

n = 17
for d in range(2, int(n ** 0.5) + 1):
    if n % d == 0:
        print("not prime")
        break
else:                              # runs only if the loop was not broken
    print("prime")

match ("move", 3):                 # Python 3.10 and later
    case ("move", steps) if steps > 0:
        print("forward", steps)
    case _:
        print("unknown")
```

Output:

```text
1 Asha
2 Dev
Asha 91
Dev 78
prime
forward 3
```

## Common mistakes

- `is` for comparing numbers or text. Use `==`, and keep `is` for `None`.
- Forgetting that `input()` always gives text. Use `int(input())`.
- `range(5)` stops at 4.
- Naming a file `random.py` or `json.py`. It hides the real module.

## Interview questions

**Is Python compiled or interpreted?**  
CPython compiles to bytecode, then interprets it.

**`==` or `is`?**  
`==` compares values. `is` asks whether both names refer to the same object.

**Why is Python slower than Java or C++?**  
Types are checked while running, and values are full objects. Heavy work is usually passed to libraries written in C, such as NumPy.

**What is `__name__ == "__main__"` for?**  
It is true only when the file is run directly, so code under it does not run on import.

## Exercises

1. Say whether a sentence is a palindrome, ignoring spaces and capitals.
2. Print FizzBuzz from 1 to 20.
3. Convert `"3h 25m"` to minutes.
4. Print a triangle of stars with 5 rows.

<details>
<summary>Answer to 3</summary>

```python
hours, minutes = "3h 25m".split()
print(int(hours[:-1]) * 60 + int(minutes[:-1]))
```

Output:

```text
205
```

</details>

---

[All Python pages](README.md) | [Next](02-names-and-mutability.md)
