# 5. Object-oriented Python

[Previous](04-collections.md) | [All Python pages](README.md) | [Next](06-errors-and-files.md)

**In short:** a class groups data with the functions that work on it. Python relies on agreement more than on strict rules.

**Think of it like this.** A class is a form. Each filled-in form is an object.

## A class, step by step

```python
class Account:
    bank = "Campus Bank"                 # shared by every account

    def __init__(self, owner, paise=0):  # sets up a new object
        self.owner = owner
        self._paise = paise              # the _ means "please do not touch"

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self._paise += amount

    @property
    def balance(self):                   # read like a field, no brackets
        return self._paise / 100

    @classmethod
    def from_text(cls, text):            # another way to create one
        owner, paise = text.split(",")
        return cls(owner, int(paise))

    @staticmethod
    def is_valid_name(name):             # needs neither object nor class
        return bool(name.strip())

a = Account.from_text("Asha,5000")
a.deposit(250)
print(a.balance, a.bank, Account.is_valid_name(" "))
```

Output:

```text
52.5 Campus Bank False
```

- `self` is the object. `a.deposit(250)` means `Account.deposit(a, 250)`.
- There is no real `private`. One underscore is a request. Two underscores change the name to avoid clashes in subclasses, not to add security.

**Shared data trap:** a list written directly in the class body is shared by every object. Create it in `__init__`.

## Special methods

They let your objects work with normal Python syntax.

```python
class Money:
    def __init__(self, paise):
        self.paise = paise
    def __repr__(self):                  # for developers
        return f"Money({self.paise})"
    def __str__(self):                   # for users
        return f"Rs {self.paise / 100:.2f}"
    def __eq__(self, other):
        return isinstance(other, Money) and self.paise == other.paise
    def __hash__(self):                  # equal objects need equal hashes
        return hash(self.paise)
    def __add__(self, other):
        return Money(self.paise + other.paise)
    def __lt__(self, other):             # makes sorting work
        return self.paise < other.paise

a, b = Money(500), Money(250)
print(a + b, [a, b], sorted([a, b]), len({a, Money(500)}))
```

Output:

```text
Rs 7.50 [Money(500), Money(250)] [Money(250), Money(500)] 1
```

If you write `__eq__` without `__hash__`, the object can no longer go in a set.

## Dataclasses do most of this for you

```python
from dataclasses import dataclass, field, replace

@dataclass(frozen=True, order=True)
class Student:
    cgpa: float
    name: str
    skills: tuple[str, ...] = ()

    def __post_init__(self):
        if not 0 <= self.cgpa <= 10:
            raise ValueError(f"Bad CGPA: {self.cgpa}")

@dataclass
class Team:
    members: list[str] = field(default_factory=list)   # a new list each time

s = Student(8.1, "Asha")
print(s, s == Student(8.1, "Asha"))
print(max(s, Student(9.0, "Dev")).name, replace(s, cgpa=8.5).cgpa)
print(Team().members is Team().members)
```

Output:

```text
Student(cgpa=8.1, name='Asha', skills=()) True
Dev 8.5
False
```

`frozen=True` stops changes and makes it usable as a key. It is close to a Java `record`.

## Inheritance and duck typing

```python
from abc import ABC, abstractmethod

class Notifier(ABC):
    @abstractmethod
    def send(self, text): ...

class Email(Notifier):
    def send(self, text):
        return "email: " + text

class Printer:                            # not a Notifier at all
    def send(self, text):
        return "paper: " + text

for n in (Email(), Printer()):            # both work, because both can send
    print(n.send("hi"))

try:
    Notifier()
except TypeError:
    print("An abstract class cannot be created")
```

Output:

```text
email: hi
paper: hi
An abstract class cannot be created
```

**Duck typing:** if it has a `send` method, it can be used as a sender. `typing.Protocol` lets a type checker confirm this without inheritance.

## Several parents and `super()`

```python
class Base:
    def setup(self): return ["Base"]
class Logging(Base):
    def setup(self): return ["Logging"] + super().setup()
class Caching(Base):
    def setup(self): return ["Caching"] + super().setup()
class Service(Logging, Caching):
    pass

print(Service().setup())
print([c.__name__ for c in Service.__mro__])
```

Output:

```text
['Logging', 'Caching', 'Base']
['Service', 'Logging', 'Caching', 'Base', 'object']
```

`super()` means "next in the method resolution order", not "my parent". So `Base` runs once, although two classes inherit from it.

## Common mistakes

- Forgetting `self`.
- Inheriting where a simple function or a contained object would do.
- Writing Java-style getters and setters. Start with a plain field, and add `@property` later if a rule is needed.
- Too many classes. If it has only `__init__` and one method, it may be a function.

## Interview questions

**`__str__` or `__repr__`?**  
`__str__` is for people. `__repr__` is for developers and debugging. If only one exists, write `__repr__`.

**`@classmethod` or `@staticmethod`?**  
A class method receives the class and is used for other ways to create objects. A static method is a plain function kept in the class.

**`__new__` or `__init__`?**  
`__new__` creates the object. `__init__` fills it in. You rarely need `__new__`.

**Does Python support overloading?**  
Not as Java does. A second `def` with the same name replaces the first. Use default values instead.

**What does `__slots__` do?**  
It fixes the allowed fields and saves memory when there are very many objects.

## Exercises

1. Write a `Stack` that supports `len(s)`, `x in s` and `for x in s`.
2. Write a `Temperature` class with a `fahrenheit` property that can be read and set.
3. Model a library with books and members. Decide where the borrowing rule belongs.

<details>
<summary>Answer to 1</summary>

```python
class Stack:
    def __init__(self, items=()): self._items = list(items)
    def push(self, item): self._items.append(item)
    def pop(self):
        if not self._items:
            raise IndexError("The stack is empty")
        return self._items.pop()
    def __len__(self): return len(self._items)
    def __iter__(self): return reversed(self._items)

s = Stack([1, 2, 3])
print(len(s), 2 in s, list(s), s.pop())
```

Output:

```text
3 True [3, 2, 1] 3
```

</details>

---

[Previous](04-collections.md) | [All Python pages](README.md) | [Next](06-errors-and-files.md)
