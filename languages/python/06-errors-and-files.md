# 6. Errors, files and context managers

[Previous](05-object-oriented-python.md) | [All Python pages](README.md) | [Next](07-iterators-generators-decorators.md)

**In short:** catch only the errors you can deal with, and use `with` so that things are always closed.

## Handling errors

```python
def to_int(text):
    try:
        value = int(text)
    except ValueError as e:
        print("problem:", e)
        return None
    else:                         # only if nothing went wrong
        print("converted")
        return value
    finally:                      # always
        print("done")

print(to_int("42"))
print(to_int("4x"))
```

Output:

```text
converted
done
42
problem: invalid literal for int() with base 10: '4x'
done
None
```

Python code often **tries first** and handles the failure ("easier to ask forgiveness than permission"). It avoids gaps between checking and doing.

| Error | Usual cause |
| --- | --- |
| `KeyError` | Missing dictionary key |
| `IndexError` | Past the end of a list |
| `TypeError` | Wrong type, or wrong number of arguments |
| `ValueError` | Right type, bad value |
| `AttributeError` | Often a `None` you did not expect |

**Read a traceback from the bottom up.** The last line says what went wrong. The lines above say where.

## Your own errors

```python
class ProfileError(Exception):
    """The student's profile cannot be used."""

def cutoff(raw):
    try:
        return float(raw)
    except ValueError as e:
        raise ProfileError(f"Cutoff is not a number: {raw}") from e   # keeps the cause

try:
    cutoff("seven")
except ProfileError as e:
    print(e, "|", type(e.__cause__).__name__)
```

Output:

```text
Cutoff is not a number: seven | ValueError
```

## Files

```python
import csv, json, tempfile
from pathlib import Path

folder = Path(tempfile.mkdtemp())
file = folder / "marks.csv"
file.write_text("name,marks\nAsha,91\nDev,78\n", encoding="utf-8")

with file.open(newline="", encoding="utf-8") as f:      # closed even after an error
    rows = list(csv.DictReader(f))
print(rows[0])
print(sum(int(r["marks"]) for r in rows) / len(rows))

text = json.dumps({"name": "Asha", "skills": ["sql"]})
print(json.loads(text)["skills"], file.suffix, file.exists())
```

Output:

```text
{'name': 'Asha', 'marks': '91'}
84.5
['sql'] .csv True
```

- Always give `encoding="utf-8"`. The default can depend on the computer.
- Loop over the file (`for line in f`) for large files. It reads one line at a time.
- CSV values are always text. Convert them yourself.
- Never `pickle.load` a file from someone you do not trust. It can run code.

## Write your own `with`

```python
from contextlib import contextmanager

@contextmanager
def step(name):
    print("start", name)
    try:
        yield name.upper()
    finally:
        print("end", name)

try:
    with step("load") as label:
        print("working on", label)
        raise RuntimeError("disk full")
except RuntimeError as e:
    print("caught:", e)
```

Output:

```text
start load
working on LOAD
end load
caught: disk full
```

As a class, the same thing needs `__enter__` and `__exit__`.

## Logging instead of print

```python
import logging, sys

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s", stream=sys.stdout)
log = logging.getLogger("jobs")
log.debug("hidden at this level")
log.info("sent %d applications", 10)
try:
    1 / 0
except ZeroDivisionError:
    log.error("could not work out the average")
```

Output:

```text
INFO sent 10 applications
ERROR could not work out the average
```

Use `log.exception(...)` inside `except` to include the traceback. Never log passwords or tokens.

## Common mistakes

- `except:` or `except Exception: pass`. Real bugs vanish, and a bare `except:` even blocks Ctrl+C.
- Putting 30 lines inside one `try`. Keep it to the line that can fail.
- `raise e` inside `except`. Plain `raise` is simpler.
- Using `assert` to check user input. Asserts can be switched off with `python -O`.

## Interview questions

**When does `else` run in a `try`?**  
Only when no error happened. It keeps the `try` part small.

**What does `with` do?**  
It calls `__enter__` at the start, and `__exit__` at the end, even after an error.

**How do you process a 10 GB file?**  
Line by line, or in chunks, keeping only running results in memory.

## Exercises

1. Count errors per hour in a log file.
2. Write a `timer()` context manager.
3. Read a CSV and skip bad rows, printing the row number and the reason.

---

[Previous](05-object-oriented-python.md) | [All Python pages](README.md) | [Next](07-iterators-generators-decorators.md)
