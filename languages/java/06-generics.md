# 6. Generics

[Previous](05-collections.md) | [All Java pages](README.md) | [Next](07-exceptions-and-files.md)

**In short:** generics let one class work with many types, while the compiler still catches mistakes.

**Think of it like this.** A labelled box. "Box of mangoes" means nobody can put a shoe in, and you need not check when you take something out.

## Why they exist

```java
class Box<T> {                       // T is filled in by whoever uses the box
    private T item;
    void put(T item) { this.item = item; }
    T get() { return item; }
}

void main() {
    var box = new Box<String>();
    box.put("mango");
    // box.put(42);                  // does not compile, which is the point
    IO.println(box.get().length());  // no cast needed
}
```

Output:

```text
5
```

Before generics, everything was `Object`. A wrong type was found only when the program crashed.

## Generic methods and limits

```java
<T extends Comparable<T>> T largest(List<T> items) {
    T best = items.getFirst();
    for (T item : items) if (item.compareTo(best) > 0) best = item;
    return best;
}

void main() {
    IO.println(largest(List.of(3, 9, 4)));
    IO.println(largest(List.of("pear", "zebra", "apple")));
}
```

Output:

```text
9
zebra
```

`T extends Comparable<T>` means "any type that can compare itself". Without the limit, `compareTo` would not compile.

## Wildcards: the part people find hard

`List<Integer>` is **not** a `List<Number>`, even though an `Integer` is a `Number`. If it were, you could add a `Double` to a list of integers.

```java
double total(List<? extends Number> from) {         // I only READ numbers from it
    double sum = 0;
    for (Number n : from) sum += n.doubleValue();
    return sum;
}

void fill(List<? super Integer> to) {               // I only WRITE integers to it
    to.add(1);
    to.add(2);
}

void main() {
    IO.println(total(List.of(1, 2, 3)));
    IO.println(total(List.of(1.5, 2.5)));
    List<Number> numbers = new ArrayList<>();
    fill(numbers);
    IO.println(numbers);
}
```

Output:

```text
6.0
4.0
[1, 2]
```

**Remember PECS:** Producer `extends`, Consumer `super`.

- The list **gives** you values: `? extends`.
- The list **receives** your values: `? super`.
- It does both: use no wildcard.

## Type erasure

The compiler checks generic types and then mostly removes them. While running, both of these are just `ArrayList`:

```java
void main() {
    IO.println(new ArrayList<String>().getClass() == new ArrayList<Integer>().getClass());
}
```

Output:

```text
true
```

So you cannot write `new T()`, `new T[10]` or `x instanceof List<String>` when the type is unknown. You also cannot use primitives: write `List<Integer>`, not `List<int>`.

## Common mistakes

- Using a raw type, such as `List list = new ArrayList();`. It turns off the checks.
- Expecting `List<Dog>` to fit where `List<Animal>` is asked for. Use `List<? extends Animal>`.
- Adding wildcards to return types. They make life harder for the caller.

## Interview questions

**What is type erasure, and why?**  
Generic types are removed after checking, so that new code could still work with older Java libraries.

**`List<?>` or `List<Object>`?**  
`List<?>` accepts a list of anything but lets you add nothing except null. `List<Object>` accepts only a list declared that way.

**Why are arrays different?**  
A `String[]` can be used as an `Object[]`, so a wrong store fails while running. Generic lists catch it when compiling.

## Exercises

1. Write a `Pair<A, B>` record with a `swap` method.
2. Write `<T> void swap(List<T> list, int i, int j)`.
3. Write a method that copies from one list to another using PECS.

<details>
<summary>Answer to 3</summary>

```java
<T> void copy(List<? extends T> from, List<? super T> to) {
    for (T item : from) to.add(item);
}

void main() {
    List<Object> target = new ArrayList<>();
    copy(List.of(1, 2), target);
    copy(List.of("three"), target);
    IO.println(target);
}
```

Output:

```text
[1, 2, three]
```

</details>

---

[Previous](05-collections.md) | [All Java pages](README.md) | [Next](07-exceptions-and-files.md)
