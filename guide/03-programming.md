# 3. Programming fundamentals

**Choose one main language and go deep.** The concepts, samples and interview questions are in [`languages/`](../languages/README.md). This page helps you choose, practise and test yourself.

## Which language first?

| Your goal | Start with |
| --- | --- |
| AI, data or automation | [Python](../languages/python/README.md) |
| Enterprise backend | [Java 25](../languages/java/README.md) |
| Not sure, or new to programming | Python. It has the least to learn before you can build something |
| Your college teaches Java and you know the basics | Java. Do not restart in another language |
| Web, games or competitive programming | [Moving to another language](../languages/other-languages.md) |

Interviewers accept any common language for DSA. They notice depth, not the choice.

## Four-week plan for your main language

| Week | Python pages | Java pages |
| --- | --- | --- |
| 1 | 1-3 | 1-3 |
| 2 | 4-5 | 4-6 |
| 3 | 6-7 | 7-9 |
| 4 | 8-9, then the self-test below | 10-11, then the self-test below |

New to programming? Take twice as long, and do every exercise.

**Aiming for product companies or enterprise Java roles?** Add Java pages 12 to 15 in weeks 5 and 6: classes in depth, design patterns, the threading model and the JVM.

## Clean code and engineering habits

- Give a function one job and a name that says what it does.
- Return early instead of nesting deeply.
- Write a test for each bug before fixing it.
- Keep secrets in environment variables, never in Git.
- **SOLID, in plain words:** one reason to change; extend without editing; subclasses keep the parent's promises; small interfaces; depend on abstractions.

## Exercises

1. Count word frequency in a text file and print the top 10.
2. Merge two dictionaries, adding values for shared keys.
3. Write an LRU cache with O(1) get and put.
4. Write a `retry` decorator that waits longer after each failure.
5. Read a 1 GB log file and count errors per hour without loading it all.
6. Download 20 URLs one by one, then with threads. Compare the times.
7. Model a parking lot with classes. Explain each choice.
8. Take an old college program. Rename, split and test it.

## Mini assignments

| Assignment | Shows | Done when |
| --- | --- | --- |
| Expense splitter on the command line | OOP, files, tests | 10 passing tests, handles bad input |
| Log analyser | Generators, dictionaries, dates | Handles a file larger than memory |
| URL shortener API | HTTP, database, validation | Runs with one command from the README |

## Python interview questions with short answers

1. **List or tuple?** A tuple cannot change, so it can be a dictionary key if its contents are hashable.
2. **How does a dictionary work?** It hashes the key to find a slot, and probes for another slot on a collision.
3. **What is the GIL?** A lock in standard CPython that lets one thread run Python code at a time. Newer versions also offer a build without it.
4. **Shallow or deep copy?** Shallow copies the outer object only. Deep copies everything inside too.
5. **What is a generator?** A function that yields values one at a time, saving memory.
6. **`@staticmethod` or `@classmethod`?** A class method receives the class, and is often used as an alternative constructor.
7. **Overloading or overriding?** Overloading means the same name with different parameters. Overriding means a subclass replaces a parent's method.
8. **Why does `finally` exist?** It runs whether or not an error happens, so it is used for cleanup.
9. **What makes code testable?** Small functions whose dependencies are passed in.
10. **How do you find a memory leak?** Watch memory over time, then compare snapshots with `tracemalloc`.

## Python self-test (45 minutes, pass mark 7 of 10)

Write answers without running code, then check.

1. What does `print([1, 2, 3][-1:])` show?
2. What does `add(1); print(add(2))` show, using the buggy `add` from [Python, page 2](../languages/python/02-names-and-mutability.md)?
3. What is the cost of `x in my_list`?
4. Can a list be a dictionary key? Why?
5. What does `bool([])` return?
6. Reverse a string in one line.
7. Write a list comprehension for the squares of even numbers from 0 to 9.
8. Why is `"".join(parts)` better than `+=` in a loop?
9. Threads or processes for resizing 1,000 images? Why?
10. Write a class `Stack` with push, pop and peek that handles the empty case.

**Answers:** 1. `[3]`. 2. `[1, 2]`. 3. O(n). 4. No, it can change, so it is not hashable. 5. `False`. 6. `s[::-1]`. 7. `[n * n for n in range(10) if n % 2 == 0]`. 8. Repeated `+=` can copy the string each time. 9. Processes as the general answer, because it is heavy calculation. 10. Check that it raises a clear error when empty.

## Java self-test (45 minutes, pass mark 7 of 10)

1. What does `7 / 2` give?
2. What does `Integer.MAX_VALUE + 1` give?
3. `String a = "x", b = new String("x");` What are `a == b` and `a.equals(b)`?
4. Can a method change which object the caller's variable points to?
5. You override `equals` but not `hashCode`. What breaks?
6. `ArrayList` or `ArrayDeque` for a queue? Why?
7. What happens if you call `add` on `List.of(1, 2)`?
8. When does `try`-with-resources close a file: before or after `catch` runs?
9. Is `count++` safe on a shared `volatile int`?
10. Why does a `switch` over a sealed type need no `default`?

**Answers:** 1. 3. 2. -2147483648, with no error. 3. `false`, then `true`. 4. No. Java passes a copy of the reference. 5. Hash maps and sets may fail to find equal objects. 6. `ArrayDeque`, because removing from the front of an `ArrayList` is O(n). 7. It throws `UnsupportedOperationException`. 8. Before. 9. No. It is three steps, so use `AtomicInteger`. 10. The compiler knows every allowed type.
