# 7. Exceptions and files

[Previous](06-generics.md) | [All Java pages](README.md) | [Next](08-lambdas-and-streams.md)

**In short:** an exception stops the normal path and looks for code that knows how to deal with the problem.

**Think of it like this.** A shop assistant who cannot solve your problem calls the supervisor, who calls the manager. If nobody can help, the shop closes.

## The family tree

| Type | Examples | Must you handle it? | Usual meaning |
| --- | --- | --- | --- |
| `Error` | `OutOfMemoryError` | No, and usually do not try | The JVM is in trouble |
| Checked exception | `IOException` | Yes: catch it or declare `throws` | Something outside can fail |
| Unchecked (`RuntimeException`) | `NullPointerException`, `IllegalArgumentException` | No | Usually a bug, or bad input |

## Which blocks run, and in what order

```java
int read(String text) {
    try {
        return Integer.parseInt(text);
    } catch (NumberFormatException e) {
        IO.println("Not a number: " + text);
        return -1;
    } finally {
        IO.println("finally runs either way");
    }
}

void main() {
    IO.println(read("42"));
    IO.println(read("forty"));
}
```

Output:

```text
finally runs either way
42
Not a number: forty
finally runs either way
-1
```

Never `return` from `finally`. It silently throws away the exception.

## Closing things safely

`try`-with-resources closes files and connections for you, in reverse order, even after an error.

```java
class Resource implements AutoCloseable {
    final String name;
    Resource(String name) { this.name = name; IO.println("open " + name); }
    public void close() { IO.println("close " + name); }
}

void main() {
    try (var db = new Resource("database"); var file = new Resource("file")) {
        IO.println("working");
        throw new IllegalStateException("disk full");
    } catch (IllegalStateException e) {
        IO.println("caught: " + e.getMessage());
    }
}
```

Output:

```text
open database
open file
working
close file
close database
caught: disk full
```

Note that both are closed **before** the `catch` block runs.

## Your own exceptions

Create one when the caller can do something different because of it. Keep the original cause.

```java
class ProfileException extends RuntimeException {
    ProfileException(String message, Throwable cause) { super(message, cause); }
}

int cutoff(String raw) {
    try {
        return Integer.parseInt(raw);
    } catch (NumberFormatException e) {
        throw new ProfileException("Cutoff is not a number: " + raw, e);   // keeps the cause
    }
}

void main() {
    try {
        cutoff("seven");
    } catch (ProfileException e) {
        IO.println(e.getMessage());
        IO.println(e.getCause().getClass().getSimpleName());
    }
}
```

Output:

```text
Cutoff is not a number: seven
NumberFormatException
```

## Reading and writing files

```java
void main() throws IOException {
    Path file = Files.createTempFile("marks", ".csv");
    Files.writeString(file, "name,marks\nAsha,91\nDev,78\n");

    try (Stream<String> lines = Files.lines(file)) {     // one line at a time
        double average = lines.skip(1)
                .mapToInt(line -> Integer.parseInt(line.split(",")[1]))
                .average().orElse(0);
        IO.println(average);
    }
    Files.delete(file);
}
```

Output:

```text
84.5
```

- `Files.readString` and `Files.readAllLines` are fine for small files.
- For large files use `Files.lines` or a `BufferedReader`, and close it.
- Real CSV files have quoted commas. Use a library for those.

## Common mistakes

- An empty `catch` block. The problem disappears from view and comes back later, somewhere else.
- `catch (Exception e)` everywhere. Catch what you can handle.
- Logging an exception **and** throwing it again. You get the same error twice in the logs.
- Using exceptions for normal decisions. They are slow and hard to read.

## Interview questions

**Checked or unchecked for your own exception?**  
Checked if the caller can reasonably recover. Unchecked for bugs and bad input. Many modern teams use mostly unchecked.

**`throw` or `throws`?**  
`throw` raises an exception now. `throws` in a method header warns that it may happen.

**Does `finally` always run?**  
Nearly always. Not if the JVM stops, for example with `System.exit`.

**`final`, `finally` or `finalize`?**  
A keyword for "cannot change", a cleanup block, and an outdated method you should not use.

## Exercises

1. Read a file and print the 5 longest lines.
2. Write a `retry` method that tries an action up to 3 times.
3. Copy a file, skipping blank lines, without loading it all into memory.

<details>
<summary>Answer to 2</summary>

```java
<T> T retry(int times, Callable<T> action) throws Exception {
    for (int attempt = 1; ; attempt++) {
        try {
            return action.call();
        } catch (Exception e) {
            if (attempt == times) throw e;
            IO.println("attempt " + attempt + " failed");
        }
    }
}

void main() throws Exception {
    var calls = new AtomicInteger();
    IO.println(retry(3, () -> {
        if (calls.incrementAndGet() < 3) throw new IOException("busy");
        return "done";
    }));
}
```

Output:

```text
attempt 1 failed
attempt 2 failed
done
```

In real code, wait a little longer after each failure.

</details>

---

[Previous](06-generics.md) | [All Java pages](README.md) | [Next](08-lambdas-and-streams.md)
