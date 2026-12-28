# Java in depth

Fifteen pages, from first program to the JVM. Pages 1 to 11 are the core. Pages 12 to 15 go deeper, for product-company and enterprise interviews. **Every sample with an output was run on Java 25**, the long-term support release from September 2025.

| Page | The main idea |
| --- | --- |
| [1. First steps in Java](01-first-steps.md) | Java code is compiled to bytecode, and the Java Virtual Machine (JVM) runs that bytecode on any computer. |
| [2. Memory and references](02-memory-and-references.md) | Variables live on the stack, objects live on the heap, and an object variable holds only the address of its object. |
| [3. Object-oriented Java](03-object-oriented-java.md) | A class describes data and the actions allowed on it. An object is one real example of that class. |
| [4. Equality, records and enums](04-equality-records-and-enums.md) | `==` asks "is it the same object?" and `equals()` asks "does it mean the same thing?" |
| [5. Collections](05-collections.md) | Choose a collection by asking what you do most: get by position, look up by key, check membership, or take the next item. |
| [6. Generics](06-generics.md) | Generics let one class work with many types, while the compiler still catches mistakes. |
| [7. Exceptions and files](07-exceptions-and-files.md) | An exception stops the normal path and looks for code that knows how to deal with the problem. |
| [8. Lambdas and streams](08-lambdas-and-streams.md) | A lambda is a small function you can pass around. A stream is a pipeline that describes **what** you want done to the data. |
| [9. Concurrency](09-concurrency.md) | Threads let a program do several things at once. The hard part is sharing data safely. |
| [10. Modern Java: from 8 to 25](10-modern-java.md) | Many companies still run Java 8, 11 or 17, while Java 25 is the latest long-term support release (September 2025). Know the old style, and prefer the new one where you can. |
| [11. Tests, builds and tools](11-tests-and-tools.md) | A working program is not finished until someone else can build it with one command and trust its tests. |
| [12. Classes in depth](12-classes-in-depth.md) | The order Java builds objects, which method runs, and nested classes |
| [13. Object-oriented design and patterns](13-design-and-patterns.md) | SOLID with reasons, seven common patterns, and a worked design |
| [14. The threading model](14-threading-model.md) | Thread states, visibility, happens-before, locks and pools |
| [15. Inside the JVM](15-inside-the-jvm.md) | Class loading, memory, garbage collection, the JIT and reflection |

## Setting up

1. Install a **JDK 25**, for example [Eclipse Temurin](https://adoptium.net/).
2. Check it with `java -version`.
3. Save a sample as `Main.java` and run `java Main.java`.

**Using an older version?** Samples that start with `void main()` need Java 25. To run one on Java 17 or 21, put the code inside `public class Main { ... }`, use `public static void main(String[] args)`, make helper methods `static`, replace `IO.println` with `System.out.println`, and add `import java.util.*;`. Features newer than Java 17 are listed on [page 10](10-modern-java.md).

## How long it takes

| You are | Plan |
| --- | --- |
| New to programming | 6-8 weeks for pages 1 to 11, two a week, with exercises. Leave 12 to 15 for later |
| Coming from Python | 3-4 weeks. Slow down on pages 2, 4, 5 and 9 |
| Coming from Java 8 | One week for pages 8, 9 and 10, then one for 12 to 15 |

## Know these cold for interviews

Pass by value, `equals` and `hashCode`, how `HashMap` works, interface or abstract class, checked or unchecked exceptions, streams, race conditions, what `volatile` does and does not do, and one honest opinion about a modern feature.
