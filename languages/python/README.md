# Python in depth

Nine pages, from first program to a tested project. The samples use Python 3.11 or newer, and their outputs were checked on Python 3.13.

| Page | The main idea |
| --- | --- |
| [1. First steps in Python](01-first-steps.md) | Python runs your file line by line, and a variable is a name attached to a value. |
| [2. Names, objects and mutability](02-names-and-mutability.md) | Assignment never copies. It puts another name on the same object. |
| [3. Functions](03-functions.md) | A function is a value like any other. You can store it, pass it to another function, and return it. |
| [4. Collections](04-collections.md) | A list keeps order, a dictionary finds by key, a set answers "is it there?", and a tuple is a fixed record. |
| [5. Object-oriented Python](05-object-oriented-python.md) | A class groups data with the functions that work on it. Python relies on agreement more than on strict rules. |
| [6. Errors, files and context managers](06-errors-and-files.md) | Catch only the errors you can deal with, and use `with` so that things are always closed. |
| [7. Iterators, generators and decorators](07-iterators-generators-decorators.md) | A generator makes values one at a time, when asked. A decorator wraps a function to add something around it. |
| [8. Concurrency](08-concurrency.md) | Use threads or `asyncio` when your program mostly **waits**, and processes when it mostly **calculates**. |
| [9. Real projects: environments, types and tests](09-projects-types-and-tests.md) | A professional project can be set up by a stranger, checked by tools, and tested with one command. |

## Setting up

1. Install Python from [python.org](https://www.python.org/downloads/).
2. Check it with `python3 --version`.
3. Save a sample as `try.py` and run `python3 try.py`.

## How long it takes

| You are | Plan |
| --- | --- |
| New to programming | 5-6 weeks, two pages a week, with exercises |
| Coming from Java | 2 weeks. Slow down on pages 2, 3 and 7 |
| Preparing for AI roles | All nine, then [AI in depth](../../ai/README.md) |

## Know these cold for interviews

Mutability, the default value trap, `is` or `==`, how a dictionary works, closures, generators, decorators, and what the GIL does and does not do.
