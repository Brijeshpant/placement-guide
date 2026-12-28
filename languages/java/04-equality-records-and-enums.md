# 4. Equality, records and enums

[Previous](03-object-oriented-java.md) | [All Java pages](README.md) | [Next](05-collections.md)

**In short:** `==` asks "is it the same object?" and `equals()` asks "does it mean the same thing?"

**Think of it like this.** Two copies of the same book are equal, but they are not the same book.

## Why a hash map needs both methods

A `HashMap` first uses `hashCode()` to choose a bucket, then `equals()` to find the key inside it.

![hashCode chooses the bucket, equals finds the key](../images/java-hashmap.svg)

**The contract:** if `a.equals(b)`, then `a.hashCode() == b.hashCode()`. The opposite need not be true.

```java
class Point {                                    // broken: no hashCode
    final int x, y;
    Point(int x, int y) { this.x = x; this.y = y; }
    @Override public boolean equals(Object o) {
        return o instanceof Point p && x == p.x && y == p.y;
    }
}

class GoodPoint {
    final int x, y;
    GoodPoint(int x, int y) { this.x = x; this.y = y; }
    @Override public boolean equals(Object o) {
        return o instanceof GoodPoint p && x == p.x && y == p.y;
    }
    @Override public int hashCode() { return Objects.hash(x, y); }
}

void main() {
    var good = new HashSet<>(List.of(new GoodPoint(1, 2)));
    IO.println(good.contains(new GoodPoint(1, 2)));
    IO.println(new Point(1, 2).equals(new Point(1, 2)));  // equal, yet a HashSet would
                                                          // almost always fail to find it
}
```

Output:

```text
true
true
```

## Records: small data classes done for you

A record writes the constructor, accessors, `equals`, `hashCode` and `toString`.

```java
record Student(String name, double cgpa) {
    Student {                                        // checks run before fields are set
        if (cgpa < 0 || cgpa > 10) throw new IllegalArgumentException("Bad CGPA: " + cgpa);
        name = name.strip();
    }
    boolean eligible(double cutoff) { return cgpa >= cutoff; }
}

void main() {
    var a = new Student(" Asha ", 8.1);
    IO.println(a);
    IO.println(a.equals(new Student("Asha", 8.1)));
    IO.println(a.eligible(7.5));
}
```

Output:

```text
Student[name=Asha, cgpa=8.1]
true
true
```

**Limits:** fields cannot be reassigned, and a record cannot extend a class. If a field is a list, the list itself can still change, so copy it with `List.copyOf` in the constructor.

**Use a record** for data that travels: API responses, map keys, results with two values. **Use a class** when an object has changing state.

## Making a class that cannot change

1. Make the class `final`.
2. Make every field `private final`.
3. Give no setters.
4. Copy lists and other changeable objects on the way in, and never hand out the original.

Such objects are safe to share between threads and safe as map keys.

## Enums: a fixed set of choices

```java
enum Status {
    APPLIED(false), INTERVIEW(false), OFFER(true), REJECTED(true);

    private final boolean finished;
    Status(boolean finished) { this.finished = finished; }
    boolean finished() { return finished; }
}

String next(Status s) {
    return switch (s) {                    // no default needed: every case is covered
        case APPLIED -> "Prepare for the test";
        case INTERVIEW -> "Do a mock interview";
        case OFFER, REJECTED -> "Write down what you learned";
    };
}

void main() {
    for (Status s : Status.values())
        if (!s.finished()) IO.println(s + ": " + next(s));
    IO.println(Status.valueOf("OFFER").ordinal());
}
```

Output:

```text
APPLIED: Prepare for the test
INTERVIEW: Do a mock interview
2
```

If someone adds a new status, the `switch` stops compiling until it is handled. That is a benefit. Use `EnumMap` for a fast map with enum keys, and never save `ordinal()` to a database, because reordering breaks it.

## Common mistakes

- Comparing `Integer` objects with `==`. It works for small numbers, which are cached, and then fails:

```java
void main() {
    Integer a = 127, b = 127, c = 1000, d = 1000;
    IO.println(a == b);
    IO.println(c == d);            // different objects in a default JVM
    IO.println(c.equals(d));
}
```

Output:

```text
true
false
true
```

- Changing an object after using it as a map key. The map then looks in the wrong bucket.
- Overriding `equals(Point p)` instead of `equals(Object o)`. That is overloading, and collections ignore it.

## Interview questions

**What if two different keys have the same hash code?**  
They share a bucket, and `equals()` tells them apart. It is slower, but correct.

**What if hashCode always returns 1?**  
Everything still works, but every key lands in one bucket and lookups slow down.

**Record or Lombok?**  
Records are built in and cannot change. Lombok also helps with changeable classes, but adds a tool to the build.

**Why use an enum for a singleton?**  
The JVM creates each value once, even with many threads.

## Exercises

1. Write a `Money` record with amount in paise and currency. Refuse to add different currencies.
2. Write an enum `Operation` where each value calculates its own result.
3. Explain what goes wrong if `hashCode` uses a field that changes.

<details>
<summary>Answer to 2</summary>

```java
enum Operation {
    ADD((a, b) -> a + b), TIMES((a, b) -> a * b);
    private final IntBinaryOperator rule;
    Operation(IntBinaryOperator rule) { this.rule = rule; }
    int apply(int a, int b) { return rule.applyAsInt(a, b); }
}

void main() {
    for (var op : Operation.values()) IO.println(op + " " + op.apply(3, 4));
}
```

Output:

```text
ADD 7
TIMES 12
```

</details>

---

[Previous](03-object-oriented-java.md) | [All Java pages](README.md) | [Next](05-collections.md)
