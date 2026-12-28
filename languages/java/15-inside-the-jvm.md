# 15. Inside the JVM

[Previous](14-threading-model.md) | [All Java pages](README.md)

**In short:** the JVM loads classes when they are needed, manages memory for you, and compiles the busiest code to machine code while the program runs.

**Think of it like this.** A restaurant kitchen. Ingredients are fetched when first needed, dirty plates are cleared away, and popular dishes get prepared in advance.

![Class loader, memory areas and execution engine](../images/java-jvm.svg)

## Memory areas

| Area | Holds | Shared? | When it runs out |
| --- | --- | --- | --- |
| Heap | Objects and arrays | Yes | `OutOfMemoryError: Java heap space` |
| Stack | One frame for each method call | One per platform thread | `StackOverflowError` |
| Metaspace | Class details | Yes | `OutOfMemoryError: Metaspace` |
| Code cache | Compiled machine code | Yes | Compiling may stop, and the program slows |
| Direct memory | Buffers outside the heap | Yes | `OutOfMemoryError`, often in network code |

So a process can use more memory than `-Xmx`, which limits only the **heap**. This surprises people who run Java in containers.

## Loading a class

1. **Load:** find the bytecode.
2. **Link:** check that it is safe, and prepare static fields with default values.
3. **Initialise:** run static assignments and blocks, once, on first real use.

```java
class Heavy {
    static final int LIMIT = 10;                 // a constant, copied into the caller
    static int counter = 1;
    static { IO.println("Heavy is initialised"); }
}

void main() {
    IO.println(Heavy.LIMIT);                     // does not initialise the class
    IO.println(Heavy.counter);                   // does
}
```

Output:

```text
10
Heavy is initialised
1
```

**Class loaders ask their parent first:**

```java
void main() {
    IO.println(String.class.getClassLoader());               // null means bootstrap
    IO.println(ClassLoader.getPlatformClassLoader().getName());
    IO.println(ClassLoader.getSystemClassLoader().getName());
}
```

Output:

```text
null
platform
app
```

This stops anyone from replacing `java.lang.String` with their own version.

| Error | Usual meaning |
| --- | --- |
| `ClassNotFoundException` | Code asked for a class by name, and it is not there |
| `NoClassDefFoundError` | It existed when compiling, but is missing now, or its static block failed |
| `NoSuchMethodError` | Two versions of a library are mixed |

## Garbage collection

**The idea:** start from the **roots** (local variables, static fields, running threads) and follow every reference. Whatever cannot be reached is garbage. Objects that refer only to each other are therefore collected too.

**Generations:** new objects go to the **young** area, which is cleaned often and quickly. Objects that survive move to the **old** area.

| Collector | Good for | Choose with |
| --- | --- | --- |
| G1 | A balance. The usual default on servers | `-XX:+UseG1GC` |
| Parallel | Most work done, where pauses do not matter | `-XX:+UseParallelGC` |
| ZGC | Very short pauses, large heaps | `-XX:+UseZGC` |
| Serial | Small programs and small containers | `-XX:+UseSerialGC` |

**Reference strength:** strong references keep an object. **Soft** ones are cleared when memory is short. **Weak** ones do not keep it at all, as in `WeakHashMap`.

**When memory keeps rising:**

1. Turn on `-Xlog:gc` and see whether use after each full collection rises.
2. Take a heap dump, or start with `-XX:+HeapDumpOnOutOfMemoryError`.
3. Open it in Eclipse Memory Analyzer and find what holds the most.
4. Look for growing static maps, caches with no limit, and listeners never removed.

## The JIT compiler

- Code starts in the **interpreter**. Methods that run often are compiled, first quickly and then with stronger optimisation.
- **Inlining** copies a small method into its caller. It is the most useful optimisation, so short methods are not slow.
- **Escape analysis** can avoid creating an object that never leaves a method.
- If an assumption turns out wrong, the JVM **deoptimises** and goes back.

So Java programs need time to **warm up**, and a simple timing loop misleads. Use JMH.

**Faster start:** a class data archive, the ahead-of-time cache that arrived in Java 24, or a GraalVM native image, which gives up some flexibility.

## Annotations and reflection

This is how Spring, JUnit and JSON libraries work. An annotation is a label. Reflection reads it while the program runs.

```java
@Retention(RetentionPolicy.RUNTIME)            // keep the label while running
@Target(ElementType.FIELD)
@interface Range { int min(); int max(); }

class Form {
    @Range(min = 0, max = 10) int cgpa;
    @Range(min = 0, max = 100) int marks;
    Form(int cgpa, int marks) { this.cgpa = cgpa; this.marks = marks; }
}

List<String> problems(Object form) throws IllegalAccessException {
    var found = new ArrayList<String>();
    for (Field f : form.getClass().getDeclaredFields()) {
        var range = f.getAnnotation(Range.class);
        if (range == null) continue;
        int value = f.getInt(form);
        if (value < range.min() || value > range.max()) found.add(f.getName() + " is " + value);
    }
    return found;
}

void main() throws Exception {
    IO.println(problems(new Form(11, 90)));
}
```

Output:

```text
[cgpa is 11]
```

**The cost:** mistakes appear only while running, it is slower than a direct call, and it can reach into private code. Leave it to frameworks where you can.

## Common mistakes

- Calling `System.gc()` to "fix" memory.
- Setting `-Xmx` to all of a container's memory. Leave room for everything outside the heap.
- Copying JVM flags from an old blog. Measure first, and change one thing at a time.
- Turning a loop into strange code to help the JIT. Clear code is usually what it handles best.

## Interview questions

**Can Java leak memory?**  
Yes. The collector removes what cannot be reached. A forgotten reference in a static map is still reachable.

**Heap or stack: which is faster?**  
Creating objects is quick on both, as the heap uses thread-local areas. The cost comes from collecting them later.

**What is a stop-the-world pause?**  
A moment when all program threads stop so the collector can work safely. ZGC keeps these very short.

**What does Spring use reflection for?**  
Finding classes with annotations, creating them, and passing in what they need.

**What is the difference between `-Xms` and `-Xmx`?**  
The starting heap size and the largest heap size.

## Exercises

1. Cause a `StackOverflowError`, and count how deep the calls went.
2. Run a program with `-Xmx32m -Xlog:gc` that fills a list. Read the log.
3. Write an annotation `@NotBlank`, and extend the checker above.
4. Take a heap dump of a running program and find its largest object.

---

[Previous](14-threading-model.md) | [All Java pages](README.md)
