# 2. Memory and references

[Previous](01-first-steps.md) | [All Java pages](README.md) | [Next](03-object-oriented-java.md)

**In short:** variables live on the stack, objects live on the heap, and an object variable holds only the address of its object.

**Think of it like this.** A reference is a house address on a piece of paper. Copying the paper gives you a second address for the **same** house, not a second house.

![Two variables can point to one object](../images/java-memory.svg)

## Stack and heap

| | Stack | Heap |
| --- | --- | --- |
| Holds | Method calls, local variables, references | All objects and arrays |
| Belongs to | One thread | Every thread |
| Freed | When the method returns | By the garbage collector |
| When full | `StackOverflowError` | `OutOfMemoryError` |

This is the model to use in interviews. The JVM may store things differently to go faster.

## Copying a reference

```java
void main() {
    int x = 5;
    int y = x;                 // copies the value
    y++;
    IO.println(x + " " + y);

    int[] a = {1, 2, 3};
    int[] b = a;               // copies the address: one array, two names
    b[0] = 99;
    IO.println(a[0]);

    int[] c = a.clone();       // a real second array
    c[0] = 7;
    IO.println(a[0]);
}
```

Output:

```text
5 6
99
99
```

## Java always passes by value

This is one of the most common interview questions. The method receives a **copy**. For an object, that copy is a copy of the **address**.

```java
void rename(StringBuilder s) { s.append("!"); }          // follows the address
void replace(StringBuilder s) { s = new StringBuilder("new"); }  // changes only the copy

void main() {
    var name = new StringBuilder("Asha");
    rename(name);
    IO.println(name);
    replace(name);
    IO.println(name);
}
```

Output:

```text
Asha!
Asha!
```

- `rename` goes to the same house and paints the door, so the caller sees it.
- `replace` writes a new address on its own paper. The caller's paper is unchanged.

## The string pool

```java
void main() {
    String a = "java";
    String b = "java";              // the same pooled object
    String c = new String("java");  // forces a new object
    IO.println(a == b);
    IO.println(a == c);             // different addresses
    IO.println(a.equals(c));        // same text
}
```

Output:

```text
true
false
true
```

Equal literals share one object. This is safe only because strings cannot change.

## Garbage collection

An object can be removed when nothing reachable refers to it. You do not free memory yourself, but you can still leak it by keeping references you no longer need.

- **Most objects die young,** so collectors check new objects often and old ones rarely.
- **G1** is the usual default. **ZGC** aims for very short pauses on large heaps.
- `System.gc()` is only a request. Do not rely on it.

**Common leaks:** a `static` map that only grows, listeners never removed, and `ThreadLocal` values left behind in a thread pool.

## `null`

```java
void main() {
    String city = null;
    try {
        IO.println(city.length());
    } catch (NullPointerException e) {
        IO.println("No city was set");
    }
    IO.println(Objects.requireNonNullElse(city, "unknown"));
}
```

Output:

```text
No city was set
unknown
```

The real error message names the variable that was null, so read it before you start debugging. For return values, `Optional` is clearer. See [page 8](08-lambdas-and-streams.md).

## Common mistakes

- Thinking `b = a` copies an object.
- Saying "objects are passed by reference". The reference is passed **by value**.
- Making a "copy" that shares its inner lists. That is a shallow copy.

## Interview questions

**Does Java pass by reference?**  
No, always by value. For objects, the value is the reference. The proof is that a method cannot make the caller's variable point somewhere else.

**What causes a StackOverflowError?**  
Too many nested calls, usually recursion with no stopping case.

**How would you look for a memory leak?**  
Watch the heap after each collection. If it keeps rising, take a heap dump and find what holds the objects.

**Shallow or deep copy?**  
Shallow copies the outer object and shares what is inside. Deep copies everything.

## Exercises

1. Draw the stack and heap for the array sample above.
2. Write a method that tries to swap two `int` values. Explain why it cannot work.
3. Write a class holding a `List`. Return the list safely, so callers cannot change your copy.

<details>
<summary>Answer to 3</summary>

```java
class Team {
    private final List<String> members;
    Team(List<String> members) { this.members = List.copyOf(members); }  // own fixed copy
    List<String> members() { return members; }
}

void main() {
    var names = new ArrayList<>(List.of("Asha"));
    var team = new Team(names);
    names.add("Dev");                       // does not reach the team
    IO.println(team.members());
}
```

Output:

```text
[Asha]
```

</details>

**Going deeper:** for class loading, garbage collectors and finding leaks, see [page 15](15-inside-the-jvm.md).

---

[Previous](01-first-steps.md) | [All Java pages](README.md) | [Next](03-object-oriented-java.md)
