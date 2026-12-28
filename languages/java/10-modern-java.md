# 10. Modern Java: from 8 to 25

[Previous](09-concurrency.md) | [All Java pages](README.md) | [Next](11-tests-and-tools.md)

**In short:** many companies still run Java 8, 11 or 17, while Java 25 is the latest long-term support release (September 2025). Know the old style, and prefer the new one where you can.

## What arrived when

| Version | Features you should know |
| --- | --- |
| **8** | Lambdas, streams, `Optional`, default methods, `java.time` |
| 9-10 | `List.of`, modules, `var` |
| **11** | New HTTP client, `isBlank`, `strip`, run a file with `java Main.java` |
| 14-16 | Switch expressions, text blocks, records, `instanceof` patterns, `Stream.toList` |
| **17** | Sealed classes |
| **21** | Virtual threads, switch patterns, record patterns, `getFirst` and `reversed` |
| 22-24 | Unnamed variables `_`, Markdown in Javadoc, stream gatherers, no pinning in `synchronized` |
| **25** | Compact programs, module imports, checks before `super`, scoped values |

**Bold** versions have long-term support.

## Sealed types with switch patterns

A sealed type lists every allowed kind. The compiler then checks that you handled all of them.

```java
sealed interface Payment permits Upi, Card, Cash {}
record Upi(String id, int amount) implements Payment {}
record Card(String last4, int amount) implements Payment {}
record Cash(int amount) implements Payment {}

String describe(Payment p) {
    return switch (p) {
        case Upi(var id, var amount) when amount > 50_000 -> "Check large UPI from " + id;
        case Upi(var id, _) -> "UPI from " + id;          // _ means "I do not need this"
        case Card(var last4, var amount) -> "Card " + last4 + " for " + amount;
        case Cash _ -> "Cash";
    };                                                    // no default needed
}

void main() {
    IO.println(describe(new Upi("asha@bank", 60_000)));
    IO.println(describe(new Upi("dev@bank", 500)));
    IO.println(describe(new Card("4417", 900)));
    IO.println(describe(new Cash(50)));
}
```

Output:

```text
Check large UPI from asha@bank
UPI from dev@bank
Card 4417 for 900
Cash
```

**What this replaces:** a chain of `if (p instanceof Upi) { Upi u = (Upi) p; ... }`. If someone adds a `Wallet` type, this code stops compiling until it is handled.

- `case Upi(var id, var amount)` takes the record apart. This is a **record pattern**.
- `when` adds a condition. Put the more specific case first.

## `instanceof` with a name

```java
void main() {
    Object value = "placement";
    if (value instanceof String s && s.length() > 5) IO.println(s.toUpperCase());
}
```

Output:

```text
PLACEMENT
```

## New in Java 25

**1. Compact programs.** No class, and no `static`. Used throughout these pages.

**2. Module imports.** One line brings in a whole module:

```java
import module java.base;

public class Main {
    static void main() {
        IO.println(Stream.of(3, 1, 2).sorted().collect(Collectors.toList()));
        IO.println(Path.of("notes.txt").getFileName());
    }
}
```

Output:

```text
[1, 2, 3]
notes.txt
```

**3. Code before `super(...)`.** See [page 3](03-object-oriented-java.md).

**4. Scoped values.** See [page 9](09-concurrency.md).

**5. Compact object headers.** An option, `-XX:+UseCompactObjectHeaders`, that makes each object smaller. It is off by default in 25.

### Still in preview in 25

Preview features need `--enable-preview` and may change, so do not build on them yet: **structured concurrency**, primitive types in patterns, and stable values.

## Dates and times

```java
import java.time.*;
import java.time.temporal.ChronoUnit;

void main() {
    var start = LocalDate.of(2027, 1, 4);
    var end = start.plusWeeks(30);
    IO.println(end + " " + end.getDayOfWeek());
    IO.println(ChronoUnit.DAYS.between(start, end));

    var call = ZonedDateTime.of(2027, 1, 4, 18, 0, 0, 0, ZoneId.of("Asia/Kolkata"));
    IO.println(call.withZoneSameInstant(ZoneId.of("Europe/London")).toLocalTime());
}
```

Output:

```text
2027-08-02 MONDAY
210
12:30
```

Avoid the old `Date` and `Calendar`. Store moments as `Instant` in UTC, and convert to local time only for display.

## Old style and new style

| Older code | Now |
| --- | --- |
| Class with fields, getters, `equals`, `hashCode` | `record` |
| `if/else` with casts | `switch` with patterns |
| `"line1\n" + "line2\n"` | Text block `"""` |
| `list.get(list.size() - 1)` | `list.getLast()` |
| `collect(Collectors.toList())` | `toList()` (the result cannot change) |
| Large thread pools for web calls | Virtual threads |
| `ThreadLocal` for request data | Often `ScopedValue` |

## Common mistakes

- Saying "I know Java 25" without knowing what your target company runs. Ask.
- Using new syntax on a coding site that runs an older version. Check the language list first.
- Turning everything into a record. An object with changing state is still a class.

## Interview questions

**What does a sealed type give you?**  
A closed list of kinds. Every `switch` is checked, and nobody outside can add a surprise.

**Why was `var` added? Is it dynamic?**  
To cut repetition. The type is still fixed by the compiler.

**How would you move a service from Java 8 to 25?**  
Update the build tool and libraries first, move in steps (11, 17, 21, 25), run tests at each one, and watch for removed features and illegal access to JVM internals.

**Which feature would you bring to an older team first?**  
A good answer names a real benefit, such as records to remove repeated code. Then it names a cost.

## Exercises

1. Model `Shape` as a sealed type with three records, and write `area`.
2. Take an old class with getters and turn it into a record. What did you lose?
3. Find how many days are left until your next exam.

<details>
<summary>Answer to 1</summary>

```java
sealed interface Shape {}
record Circle(double r) implements Shape {}
record Rect(double w, double h) implements Shape {}
record Square(double side) implements Shape {}

double area(Shape s) {
    return switch (s) {
        case Circle(var r) -> Math.PI * r * r;
        case Rect(var w, var h) -> w * h;
        case Square(var side) -> side * side;
    };
}

void main() {
    for (var s : List.of(new Circle(1), new Rect(2, 3), new Square(4)))
        IO.println("%.2f".formatted(area(s)));
}
```

Output:

```text
3.14
6.00
16.00
```

When all the types are in one file, `permits` can be left out.

</details>

---

[Previous](09-concurrency.md) | [All Java pages](README.md) | [Next](11-tests-and-tools.md)
