# 1. First steps in Java

[All Java pages](README.md) | [Next](02-memory-and-references.md)

**In short:** Java code is compiled to bytecode, and the Java Virtual Machine (JVM) runs that bytecode on any computer.

**Think of it like this.** You write a recipe once, translate it into a common kitchen language, and every kitchen has a cook who can follow it.

![Your code is compiled once and runs on any JVM](../images/java-run.svg)

## JDK, JRE and JVM

| Name | What it is |
| --- | --- |
| JVM | Runs bytecode, manages memory, and compiles busy code to fast machine code (JIT) |
| JRE | The JVM plus the standard library: enough to run programs |
| JDK | The JRE plus tools such as `javac`: what you install to write programs |

## Your first program

In Java 25, a small program needs no class and no `static`:

```java
void main() {
    IO.println("Hello, Java 25");
}
```

Output:

```text
Hello, Java 25
```

Save it as `Hello.java` and run `java Hello.java`.

**The classic form** is still used in most companies and on coding sites, so know it too:

```java
public class Main {
    public static void main(String[] args) {
        System.out.println("Hello, classic Java");
    }
}
```

Output:

```text
Hello, classic Java
```

- `public`: the JVM can call it from outside.
- `static`: it belongs to the class, so no object is needed first.
- `void`: it returns nothing.
- `String[] args`: words typed after the program name.

> The short form became standard in **Java 25**. In these pages, samples use it to keep the focus on the idea. Common classes such as `List` and `Map` are imported for you in this form. In a normal class, you add `import java.util.*;`.

## Types

Java has **eight primitive types**, which hold a value directly. Everything else is a **reference type**, which points to an object.

| Type | Holds | Range or note |
| --- | --- | --- |
| `int` | Whole number | About -2.1 to 2.1 billion |
| `long` | Large whole number | Write `5L` |
| `double` | Decimal number | Approximate |
| `boolean` | `true` or `false` | |
| `char` | One UTF-16 unit | Single quotes: `'a'` |
| `byte`, `short`, `float` | Small or less precise | Rare in everyday code |

```java
void main() {
    int big = Integer.MAX_VALUE;
    IO.println(big + 1);                 // wraps round silently
    IO.println(7 / 2);                   // whole-number division
    IO.println(7 / 2.0);
    IO.println(0.1 + 0.2);               // decimals are approximate
    IO.println((int) 3.99);              // a cast cuts, it does not round
    IO.println(new BigDecimal("0.10").add(new BigDecimal("0.20")));

    var names = List.of("Asha", "Dev");  // var: the compiler works out the type
    IO.println(names.getFirst());
}
```

Output:

```text
-2147483648
3
3.5
0.30000000000000004
3
0.30
Asha
```

**What to notice**

- `int` overflow gives no error. Use `long`, or `Math.addExact`, which throws.
- Never use `double` for money. Use `BigDecimal`, or whole paise in a `long`.
- `var` is not dynamic typing. The type is fixed when the code is compiled.

## Strings

A `String` can never change. Every "change" makes a new one.

```java
void main() {
    String a = "java";
    a.toUpperCase();                     // the result is thrown away
    IO.println(a);

    var parts = new StringBuilder();
    for (int i = 1; i <= 5; i++) parts.append(i).append(' ');
    IO.println(parts.toString().strip());

    String card = """
            Name: %s
            Score: %d""".formatted("Meera", 91);
    IO.println(card);
}
```

Output:

```text
java
1 2 3 4 5
Name: Meera
Score: 91
```

Joining strings with `+` inside a loop copies the text each time, which is O(n^2). `StringBuilder` is O(n).

## Making decisions and looping

```java
String grade(int score) {
    return switch (score / 10) {         // a switch that returns a value
        case 10, 9 -> "A";
        case 8 -> "B";
        default -> score >= 60 ? "C" : "Retake";
    };
}

void main() {
    for (int s : new int[]{95, 82, 61, 40}) IO.print(grade(s) + " ");
    IO.println();

    int n = 3;
    while (n > 0) IO.print(n-- + " ");   // n-- gives the value, then lowers it
    IO.println("go");
}
```

Output:

```text
A B C Retake 
3 2 1 go
```

With the arrow form there is no fall-through, so no `break` is needed.

## Common mistakes

- Comparing strings with `==`. Use `equals()`. See [page 4](04-equality-records-and-enums.md).
- Writing `=` where you mean `==`.
- Expecting `7 / 2` to be 3.5.
- Going one past the end of an array. The last index is `length - 1`.

## Interview questions

**Is Java compiled or interpreted?**  
Both. `javac` compiles to bytecode. The JVM starts by interpreting it, then compiles the busiest parts to machine code.

**Is Java fully object-oriented?**  
No, because primitives are not objects.

**What is autoboxing?**  
Java converting between `int` and `Integer` for you. It is handy, but slow in a tight loop, and unboxing `null` throws an exception.

**Why can a String not change?**  
It makes strings safe to share between threads, safe as map keys, and lets Java reuse equal literals.

## Exercises

1. Print the multiplication table of 7.
2. Say whether a word is a palindrome, without `reverse()`.
3. Count the vowels in a sentence.
4. Convert seconds to hours, minutes and seconds.

<details>
<summary>Answer to 4</summary>

```java
void main() {
    int total = 7384;
    IO.println("%d h %d m %d s".formatted(total / 3600, total % 3600 / 60, total % 60));
}
```

Output:

```text
2 h 3 m 4 s
```

</details>

---

[All Java pages](README.md) | [Next](02-memory-and-references.md)
