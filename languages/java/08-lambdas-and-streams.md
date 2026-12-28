# 8. Lambdas and streams

[Previous](07-exceptions-and-files.md) | [All Java pages](README.md) | [Next](09-concurrency.md)

**In short:** a lambda is a small function you can pass around. A stream is a pipeline that describes **what** you want done to the data.

**Think of it like this.** A factory belt. Items arrive, some are removed, some are changed, and the end of the belt packs them.

![Items are filtered, changed, then collected](../images/java-stream.svg)

## Lambdas

A lambda can be used wherever Java expects an interface with **one abstract method**.

| Interface | Takes and gives | Example |
| --- | --- | --- |
| `Predicate<T>` | T, gives true or false | `s -> s.isEmpty()` |
| `Function<T, R>` | T, gives R | `s -> s.length()` |
| `Consumer<T>` | T, gives nothing | `s -> IO.println(s)` |
| `Supplier<T>` | Nothing, gives T | `() -> new ArrayList<>()` |
| `BinaryOperator<T>` | Two T, gives T | `(a, b) -> a + b` |

`String::length` is a **method reference**: a shorter way to write `s -> s.length()`.

```java
void main() {
    Function<Integer, Integer> addTwo = n -> n + 2;
    Function<Integer, Integer> triple = n -> n * 3;
    IO.println(addTwo.andThen(triple).apply(1));     // (1 + 2) * 3
    IO.println(addTwo.compose(triple).apply(1));     // (1 * 3) + 2
}
```

Output:

```text
9
5
```

A lambda can use a local variable only if it is never reassigned ("effectively final").

## A stream has three parts

1. **Source:** a list, a map's entries, a file.
2. **Middle steps**, which are lazy: `filter`, `map`, `sorted`, `distinct`, `limit`.
3. **One final step**, which starts the work: `toList`, `collect`, `count`, `reduce`, `forEach`.

```java
record Student(String name, String branch, double cgpa) {}

void main() {
    var students = List.of(new Student("Asha", "AI", 9.1), new Student("Bala", "CS", 7.2),
            new Student("Chitra", "AI", 8.4), new Student("Dev", "CS", 8.8));

    IO.println(students.stream().filter(s -> s.cgpa() >= 8)
            .sorted(Comparator.comparingDouble(Student::cgpa).reversed())
            .map(Student::name).toList());

    IO.println(students.stream().collect(Collectors.groupingBy(Student::branch, TreeMap::new,
            Collectors.mapping(Student::name, Collectors.joining(", ")))));

    IO.println(students.stream().mapToDouble(Student::cgpa).max().orElse(0));
}
```

Output:

```text
[Asha, Dev, Chitra]
{AI=Asha, Chitra, CS=Bala, Dev}
9.1
```

## Lazy means "only as much as needed"

```java
void main() {
    int first = Stream.of(1, 2, 3, 4, 5, 6)
            .peek(n -> IO.print("see" + n + " "))
            .filter(n -> n % 2 == 0)
            .map(n -> n * 10)
            .findFirst().orElseThrow();
    IO.println("-> " + first);
}
```

Output:

```text
see1 see2 -> 20
```

Items 3 to 6 are never looked at. Each item travels the whole belt before the next one starts.

## `map` or `flatMap`

```java
void main() {
    var teams = List.of(List.of("Asha", "Dev"), List.of("Bala"));
    IO.println(teams.stream().map(List::size).toList());         // one in, one out
    IO.println(teams.stream().flatMap(List::stream).toList());   // one in, many out, flattened
}
```

Output:

```text
[2, 1]
[Asha, Dev, Bala]
```

## Gatherers: custom middle steps (final in Java 24)

`gather` adds steps that streams never had, such as windows. Compare this with the [sliding window](../../dsa/05-sliding-window.md) topic.

```java
void main() {
    var prices = List.of(10, 20, 60, 30);
    IO.println(prices.stream().gather(Gatherers.windowSliding(2)).toList());
    IO.println(prices.stream().gather(Gatherers.windowFixed(2)).toList());
    IO.println(prices.stream().gather(Gatherers.scan(() -> 0, Integer::sum)).toList());
}
```

Output:

```text
[[10, 20], [20, 60], [60, 30]]
[[10, 20], [60, 30]]
[10, 30, 90, 120]
```

## Optional: a value that may be missing

```java
Optional<String> findEmail(String name) {
    return name.equals("Asha") ? Optional.of("asha@example.com") : Optional.empty();
}

void main() {
    IO.println(findEmail("Asha").map(String::toUpperCase).orElse("none"));
    IO.println(findEmail("Dev").map(String::toUpperCase).orElse("none"));
}
```

Output:

```text
ASHA@EXAMPLE.COM
none
```

Use it for **return values**. Avoid it for fields and parameters. Calling `get()` without checking is no better than a null.

## Common mistakes

- Using a stream twice. It throws `IllegalStateException`. Make a new one.
- Changing an outside list from inside `forEach`. Use `toList` or `collect`.
- Reaching for `parallelStream`. It helps only with a lot of heavy, independent work, and can be slower.
- `Collectors.toMap` with repeated keys. It throws unless you give a rule for merging.
- Long chains nobody can read. A simple loop is fine.

## Interview questions

**Collection or stream?**  
A collection stores data. A stream moves through it once.

**`findFirst` or `findAny`?**  
They usually match in a normal stream. In a parallel one, `findAny` may return any item, and is faster.

**`reduce` or `collect`?**  
`reduce` combines values into a new one each time. `collect` builds up a container such as a list.

**`orElse` or `orElseGet`?**  
`orElse` always works out its value. `orElseGet` does so only if needed.

## Exercises

1. Find the second highest number in a list with repeats.
2. Count how often each character appears in a word.
3. Turn a list of orders into total spending per customer.
4. Rewrite one of your loops as a stream, then decide honestly which is clearer.

<details>
<summary>Answers to 1 and 2</summary>

```java
void main() {
    IO.println(Stream.of(5, 9, 9, 7).distinct().sorted(Comparator.reverseOrder())
            .skip(1).findFirst().orElseThrow());

    IO.println("banana".chars().mapToObj(c -> (char) c)
            .collect(Collectors.groupingBy(c -> c, TreeMap::new, Collectors.counting())));
}
```

Output:

```text
7
{a=3, b=1, n=2}
```

</details>

---

[Previous](07-exceptions-and-files.md) | [All Java pages](README.md) | [Next](09-concurrency.md)
