# 12. Classes in depth

[Previous](11-tests-and-tools.md) | [All Java pages](README.md) | [Next](13-design-and-patterns.md)

**In short:** interviewers like questions about the order in which Java builds an object, which method it picks, and what an inner class secretly holds.

**Think of it like this.** Building a house follows a fixed order: the ground, the parents' floor, then your floor. Nobody can furnish your room before the floor exists.

Read [page 3](03-object-oriented-java.md) first.

## The order of creation

```java
class Parent {
    static { IO.println("1 parent static"); }
    { IO.println("3 parent fields and blocks"); }
    Parent() { IO.println("4 parent constructor"); }
}

class Child extends Parent {
    static { IO.println("2 child static"); }
    { IO.println("5 child fields and blocks"); }
    Child() { IO.println("6 child constructor"); }
}

void main() {
    new Child();
    IO.println("-- second object --");
    new Child();
}
```

Output:

```text
1 parent static
2 child static
3 parent fields and blocks
4 parent constructor
5 child fields and blocks
6 child constructor
-- second object --
3 parent fields and blocks
4 parent constructor
5 child fields and blocks
6 child constructor
```

- **Static parts run once,** when the class is first used.
- For each object, the parent is finished before the child's fields are set.

### The trap this creates

```java
class Report {
    Report() { print(); }                 // calls a method the child may replace
    void print() { IO.println("report"); }
}

class SalesReport extends Report {
    private String title = "Sales";
    @Override void print() { IO.println("title is " + title); }
}

void main() {
    new SalesReport();
}
```

Output:

```text
title is null
```

The parent's constructor runs the **child's** `print`, but the child's field is not set yet. **Never call an overridable method from a constructor.**

## Which method runs?

Java decides in two steps:

1. **While compiling:** choose the method **signature**, using the types of the variables.
2. **While running:** choose the **version** of it, using the real object.

```java
class Animal { String sound() { return "..."; } }
class Dog extends Animal { @Override String sound() { return "woof"; } }

String greet(Animal a) { return "animal says " + a.sound(); }
String greet(Dog d) { return "dog says " + d.sound(); }

void main() {
    Animal a = new Dog();
    IO.println(greet(a));          // signature from the variable, sound from the object
    IO.println(greet(new Dog()));
}
```

Output:

```text
animal says woof
dog says woof
```

| | Overloading | Overriding |
| --- | --- | --- |
| Where | Same class or a child | Child class |
| Parameters | Must differ | Must be the same |
| Return type | Can be anything | Same, or a more specific type |
| Chosen | When compiling | When running |
| Also called | Static binding | Dynamic binding |

**Rules for overriding:** access cannot be narrower, new or broader checked exceptions are not allowed, and `private`, `static` and `final` methods cannot be overridden.

**Fields are never overridden.** If both classes have a field with the same name, the variable's type decides which one you get.

## Four kinds of nested class

| Kind | Needs an outer object? | Use it for |
| --- | --- | --- |
| Static nested | No | A helper that belongs with the class, such as a `Builder` |
| Inner (non-static) | Yes, and it can keep it alive | Something tied to one outer object, such as an iterator |
| Local | Declared inside a method | Rare. A one-off helper |
| Anonymous | Declared and created at once | An interface with several methods. Otherwise use a lambda |

```java
class Playlist {
    private final List<String> songs = new ArrayList<>();
    Playlist add(String s) { songs.add(s); return this; }

    class Cursor {                              // inner: can read this playlist's songs
        private int at = 0;
        String next() { return songs.get(at++); }
    }

    static class Limits {                       // static nested: knows no playlist
        static final int MAX = 100;
    }
}

void main() {
    var list = new Playlist().add("One").add("Two");
    Playlist.Cursor cursor = list.new Cursor();
    IO.println(cursor.next() + " " + cursor.next() + " " + Playlist.Limits.MAX);
}
```

Output:

```text
One Two 100
```

**Make nested classes `static` unless they need the outer object.** An inner object that uses its outer object keeps it in memory. That is a classic leak.

## What every object inherits

| Method of `Object` | What to know |
| --- | --- |
| `equals`, `hashCode` | Override both or neither. See [page 4](04-equality-records-and-enums.md) |
| `toString` | Override it. It makes logs and debugging readable |
| `getClass` | The real class while running |
| `wait`, `notify`, `notifyAll` | Thread signals. See [page 14](14-threading-model.md) |
| `clone` | Awkward and best avoided. Write a copy constructor |
| `finalize` | Outdated. Use `try`-with-resources |

## Interfaces can do more than you expect

```java
interface Priced {
    int paise();                                         // to be implemented
    default String label() { return "Rs " + rupees(paise()); }
    private static String rupees(int p) { return "%.2f".formatted(p / 100.0); }
    static Priced free() { return () -> 0; }
}

void main() {
    Priced tea = () -> 1550;
    IO.println(tea.label() + ", " + Priced.free().label());
}
```

Output:

```text
Rs 15.50, Rs 0.00
```

**If two interfaces give the same default method,** your class must override it. It can choose one with `First.super.label()`.

## Common mistakes

- Expecting overloading to use the real object's type.
- Hiding a field in a child class.
- Doing heavy work in a static block. If it throws, the class becomes unusable, and later errors are confusing (`NoClassDefFoundError`).

## Interview questions

**What is a covariant return type?**  
An overriding method may return a more specific type than the parent's method.

**Can you override a method that throws a checked exception?**  
Yes. Your version may throw the same one, a narrower one or none, but not a broader one.

**Can an abstract class have a constructor?**  
Yes. It runs when a child is created.

**Can an interface have private methods?**  
Yes, since Java 9, to share code between default methods.

**Why does a lambda differ from an anonymous class?**  
Inside a lambda, `this` is the surrounding object. Inside an anonymous class, `this` is the new object.

## Exercises

1. Predict the output of the first two samples, then add a field and predict again.
2. Write a class whose constructor takes the same type and makes a deep copy.
3. Write two interfaces with a clashing default method and resolve it.

<details>
<summary>Answer to 3</summary>

```java
interface Walks { default String move() { return "walk"; } }
interface Swims { default String move() { return "swim"; } }

class Duck implements Walks, Swims {
    public String move() { return Walks.super.move() + " and " + Swims.super.move(); }
}

void main() {
    IO.println(new Duck().move());
}
```

Output:

```text
walk and swim
```

</details>

---

[Previous](11-tests-and-tools.md) | [All Java pages](README.md) | [Next](13-design-and-patterns.md)
