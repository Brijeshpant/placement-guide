# 13. Object-oriented design and patterns

[Previous](12-classes-in-depth.md) | [All Java pages](README.md) | [Next](14-threading-model.md)

**In short:** good design keeps each change small. A pattern is a named solution to a problem many people have had.

**Think of it like this.** Electrical sockets. You can change the lamp without rewiring the house, because both sides agreed on the plug.

## How objects relate

| Relationship | Meaning | Example | In code |
| --- | --- | --- | --- |
| Association | Uses or knows | A teacher and a student | A field or a parameter |
| Aggregation | Has, but does not own | A team and its players | Parts are passed in |
| Composition | Owns, and they end together | An order and its lines | Parts are created inside |
| Inheritance | Is a kind of | A savings account | `extends` |

**Coupling** is how much one class depends on another's details. Aim for low. **Cohesion** is how well a class's parts belong together. Aim for high.

## SOLID, with the reasons

### S: one reason to change

An `Invoice` class that calculates, saves **and** prints must change when tax rules, the database or the layout changes. Split it into three.

### O: add without editing

The `if` chain that grows with every new type is the warning sign. Use an interface, or a sealed type if the list is fixed.

### L: a child must keep the parent's promises

```java
class Rectangle {
    protected int w, h;
    void setWidth(int w) { this.w = w; }
    void setHeight(int h) { this.h = h; }
    int area() { return w * h; }
}

class Square extends Rectangle {
    @Override void setWidth(int s) { w = h = s; }
    @Override void setHeight(int s) { w = h = s; }
}

int areaOf4by5(Rectangle r) { r.setWidth(4); r.setHeight(5); return r.area(); }

void main() {
    IO.println(areaOf4by5(new Rectangle()));
    IO.println(areaOf4by5(new Square()));      // the promise is broken
}
```

Output:

```text
20
25
```

In maths, a square is a rectangle. In code, it cannot behave like a rectangle whose sides change separately. **Behaviour decides, not the name.**

### I: small interfaces

If a class must write `throw new UnsupportedOperationException()`, the interface is too big.

### D: depend on an interface

```java
interface Store { void save(String line); }

class OrderService {                              // knows nothing about files or databases
    private final Store store;
    OrderService(Store store) { this.store = store; }
    void place(String item) { store.save("order: " + item); }
}

void main() {
    var memory = new ArrayList<String>();
    new OrderService(memory::add).place("tea");   // a test needs no database
    IO.println(memory);
}
```

Output:

```text
[order: tea]
```

## Patterns you will meet

Learn these seven well. For each one, know the **problem** it solves.

### Strategy: swap a rule

```java
int total(List<Integer> prices, IntUnaryOperator discount) {
    return discount.applyAsInt(prices.stream().mapToInt(Integer::intValue).sum());
}

void main() {
    var cart = List.of(300, 200);
    IO.println(total(cart, sum -> sum));                 // no discount
    IO.println(total(cart, sum -> sum * 90 / 100));      // 10% off
}
```

Output:

```text
500
450
```

In modern Java, a strategy is often just a lambda. `Comparator` is one you already use.

### Factory: decide what to create in one place

```java
sealed interface Notifier permits Email, Sms { String send(String text); }
record Email() implements Notifier { public String send(String t) { return "email: " + t; } }
record Sms() implements Notifier { public String send(String t) { return "sms: " + t; } }

Notifier create(String kind) {
    return switch (kind) {
        case "email" -> new Email();
        case "sms" -> new Sms();
        default -> throw new IllegalArgumentException("Unknown kind: " + kind);
    };
}

void main() {
    IO.println(create("sms").send("Your test is at 10"));
}
```

Output:

```text
sms: Your test is at 10
```

### Builder: many optional settings

```java
static class Request {
    private final String url; private final int timeout; private final boolean retry;
    private Request(Builder b) { url = b.url; timeout = b.timeout; retry = b.retry; }

    static Builder to(String url) { return new Builder(url); }

    static class Builder {
        private final String url; private int timeout = 30; private boolean retry;
        private Builder(String url) { this.url = url; }
        Builder timeout(int seconds) { timeout = seconds; return this; }
        Builder retry() { retry = true; return this; }
        Request build() {
            if (timeout <= 0) throw new IllegalStateException("Timeout must be positive");
            return new Request(this);
        }
    }
    @Override public String toString() { return url + " " + timeout + "s retry=" + retry; }
}

void main() {
    IO.println(Request.to("/drives").timeout(5).retry().build());
}
```

Output:

```text
/drives 5s retry=true
```

> **Why `static class`?** In Java 25's short form, your whole file sits inside a hidden class, so each class you write is an **inner** class. Creating one from a static method then fails with "non-static variable this". Adding `static` fixes it. In a normal file with its own top-level class, leave it out.

This is clearer than `new Request("/drives", 5, true)`, where nobody knows what `true` means.

### Observer: tell everyone who asked

```java
class Drive {
    private final List<Consumer<String>> listeners = new ArrayList<>();
    void onChange(Consumer<String> listener) { listeners.add(listener); }
    void close() { listeners.forEach(l -> l.accept("closed")); }
}

void main() {
    var drive = new Drive();
    drive.onChange(state -> IO.println("email students: " + state));
    drive.onChange(state -> IO.println("update page: " + state));
    drive.close();
}
```

Output:

```text
email students: closed
update page: closed
```

Remember to let listeners leave, or they stay in memory for ever.

### Decorator: add a layer around something

```java
interface Fetcher { String get(String key); }

Fetcher cached(Fetcher inner) {
    var seen = new HashMap<String, String>();
    return key -> seen.computeIfAbsent(key, inner::get);
}

Fetcher logged(Fetcher inner) {
    return key -> { IO.println("asking for " + key); return inner.get(key); };
}

void main() {
    Fetcher slow = key -> { IO.println("slow lookup"); return key.toUpperCase(); };
    var fetcher = logged(cached(slow));
    fetcher.get("a");
    IO.println(fetcher.get("a"));           // logged again, but not looked up again
}
```

Output:

```text
asking for a
slow lookup
asking for a
A
```

Java's own `new BufferedReader(new FileReader(...))` is a decorator.

### Singleton: one shared object

```java
static class Settings {
    private Settings() { IO.println("loaded"); }
    private static class Holder { static final Settings ONE = new Settings(); }
    static Settings get() { return Holder.ONE; }     // created on first use, safe with threads
}

void main() {
    IO.println("start");
    IO.println(Settings.get() == Settings.get());
}
```

Output:

```text
start
loaded
true
```

The JVM guarantees that a class is initialised once, so no lock is needed. An `enum` with one value is even simpler. **Use singletons rarely.** They hide dependencies and make tests affect each other. Passing in one object is usually better.

### Adapter: make two shapes fit

Wrap a class you cannot change so that it matches the interface you need. `Arrays.asList` and `InputStreamReader` are examples.

## Worked design: a parking lot

1. **Ask:** vehicle types, pricing, several floors, many gates at once?
2. **Classes:** `ParkingLot`, `Floor`, `Spot`, `Ticket`, `Vehicle`.
3. **What may change?** Pricing, so make `PricingRule` a strategy. How a spot is chosen, so make `SpotFinder` one too.
4. **Rules:** a spot holds one vehicle. A ticket cannot be closed twice.
5. **Threads:** two gates must not give out the same spot. Choosing and taking a spot must be **one step**, under a lock or an atomic operation.
6. **Say what you left out,** such as payments, and why.

## Common mistakes

- Adding a pattern because you know it. Start simple, and add one when a real change hurts.
- One huge `Manager` or `Util` class.
- An interface for every class, with only one implementation and no test that needs it.

## Interview questions

**Composition or inheritance?**  
Composition by default. It can change while running and does not expose the parent's details. Inherit when the child can truly replace the parent.

**Strategy or State?**  
Both swap behaviour. With Strategy, the caller chooses. With State, the object changes its own behaviour as its state changes.

**Factory or Builder?**  
A factory decides **which** object. A builder controls **how** a complicated one is put together.

**Decorator or Proxy?**  
The structure is alike. A decorator adds behaviour. A proxy controls access, for example by loading late or checking permission.

## Exercises

1. Design a library: members, books, copies, fines. List what may change.
2. Rewrite a `switch` on a type in your own project using Strategy.
3. Design an elevator or Splitwise in 40 minutes, aloud, with a friend asking questions.
4. Find one pattern in a library you use, and explain why it is there.

---

[Previous](12-classes-in-depth.md) | [All Java pages](README.md) | [Next](14-threading-model.md)
