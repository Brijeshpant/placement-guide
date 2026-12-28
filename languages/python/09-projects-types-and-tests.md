# 9. Real projects: environments, types and tests

[Previous](08-concurrency.md) | [All Python pages](README.md)

**In short:** a professional project can be set up by a stranger, checked by tools, and tested with one command.

## Set up a project

```bash
python3 -m venv .venv              # a private set of libraries for this project
source .venv/bin/activate          # on Windows: .venv\Scripts\activate
python -m pip install fastapi pytest
python -m pip freeze > requirements.txt
```

```text
my-app/
  pyproject.toml        name, version, tool settings
  src/my_app/           your code
  tests/                your tests
  README.md
  .gitignore            includes .venv and .env
```

**Why an environment?** Two projects may need different versions of the same library. Many teams now use `uv` or Poetry, which also lock exact versions.

## Modules and imports

- A **module** is a `.py` file. A **package** is a folder of modules.
- Python runs a module's code **once**, on the first import, then reuses it.
- Order your imports: standard library, installed libraries, your own.
- Avoid `from x import *`. Nobody can tell where a name came from.
- **Circular imports** (A imports B, B imports A) mean that shared code belongs in a third module.

## Type hints

Python ignores hints while running. Tools such as **mypy** or **Pyright** use them to find mistakes before you run anything.

```python
from collections.abc import Callable, Iterable
from typing import Protocol

class Sender(Protocol):                       # anything with this method fits
    def send(self, text: str) -> bool: ...

def notify(sender: Sender, names: Iterable[str]) -> int:
    return sum(sender.send(f"Hi {n}") for n in names)

def find(names: list[str], test: Callable[[str], bool]) -> str | None:
    return next((n for n in names if test(n)), None)

class Fake:
    def send(self, text: str) -> bool:
        return True

print(notify(Fake(), ["Asha", "Dev"]))
print(find(["Asha", "Dev"], lambda n: n.startswith("D")))
print(find([], str.isupper))
```

Output:

```text
2
Dev
None
```

Add hints to function headers first. `str | None` warns every caller that there may be no answer. To check data **while running**, such as an API request, use Pydantic.

## Tests with pytest

```python
import pytest

def allowed(cgpa, backlogs, cutoff=7.0):
    if not 0 <= cgpa <= 10:
        raise ValueError("CGPA must be from 0 to 10")
    return cgpa >= cutoff and backlogs == 0

@pytest.mark.parametrize("cgpa, backlogs, expected", [
    (7.0, 0, True),          # exactly at the limit
    (6.99, 0, False),
    (9.0, 1, False),
])
def test_allowed(cgpa, backlogs, expected):
    assert allowed(cgpa, backlogs) is expected

def test_rejects_bad_cgpa():
    with pytest.raises(ValueError):
        allowed(11, 0)
```

Save it as `tests/test_rules.py` and run `python -m pytest`.

- A **fixture** prepares something tests need, such as a temporary database.
- Replace slow or outside parts with a simple fake, passed in as an argument.
- Write a failing test **before** fixing a bug.

## Tools

| Tool | Job |
| --- | --- |
| `ruff` | Finds common mistakes and formats code |
| `mypy` or `pyright` | Checks types |
| `pytest --cov` | Shows lines no test reached (needs pytest-cov) |
| `breakpoint()` | Pauses the program so you can look around |
| `cProfile` | Shows where time goes. Measure before you speed anything up |
| `timeit` | Compares two small pieces of code |

## Writing code that looks like Python

| Instead of | Write |
| --- | --- |
| `for i in range(len(names)):` | `for name in names:` or `enumerate` |
| `if len(items) == 0:` | `if not items:` |
| `if x == True:` | `if x:` |
| Many `+` for text | f-strings or `join` |
| `f = open(...)` then `f.close()` | `with open(...) as f:` |

Names: `snake_case` for functions and variables, `PascalCase` for classes, `UPPER_CASE` for constants.

## Common mistakes

- Installing libraries without an environment.
- Committing `.env`, `.venv` or data files.
- Believing hints are enforced while running.
- Tests that depend on the order in which they run, or on the internet.

## Interview questions

**What is a virtual environment?**  
A separate folder of installed libraries for one project, so versions do not clash.

**Do type hints make Python faster?**  
No. CPython ignores them while running. They help people and tools.

**How do you test code that calls an API?**  
Put the call behind a small class or function, pass a fake in tests, and keep one or two real integration tests.

**How would you speed up slow Python?**  
Measure first. Then use a better algorithm, the right collection, a cache, NumPy for number work, and processes last.

## Exercises

1. Turn one of your scripts into a project with this layout.
2. Write 5 tests for a function you wrote last month. Did you find a bug?
3. Add type hints to it, run mypy or Pyright, and fix what it finds.

---

[Previous](08-concurrency.md) | [All Python pages](README.md)
