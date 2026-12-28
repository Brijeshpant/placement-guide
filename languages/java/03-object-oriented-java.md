# 3. Object-oriented Java

[Previous](02-memory-and-references.md) | [All Java pages](README.md) | [Next](04-equality-records-and-enums.md)

**In short:** a class describes data and the actions allowed on it. An object is one real example of that class.

**Think of it like this.** A class is the plan of a flat. Each built flat is an object, with its own furniture.

## A class that protects its data

```java
class Account {
    private static int opened = 0;       // one value shared by every account
    private final String owner;          // set once
    private long paise;                  // each object has its own

    Account(String owner) {              // constructor
        this.owner = owner;
        opened++;
    }

    void deposit(long amount) {
        if (amount <= 0) throw new IllegalArgumentException("Amount must be positive");
        paise += amount;
    }

    long balance() { return paise; }
    static int opened() { return opened; }
}

void main() {
    var a = new Account("Asha");
    a.deposit(500);
    new Account("Dev");
    IO.println(a.balance() + " " + Account.opened());
    try {
        a.deposit(-1);
    } catch (IllegalArgumentException e) {
        IO.println(e.getMessage());
    }
}
```

Output:

```text
500 2
Amount must be positive
```

`private` means no other class can set a negative balance. The rule lives in one place. This is **encapsulation**.

| Access | Same class | Same package | Subclass elsewhere | Everyone |
| --- | --- | --- | --- | --- |
| `private` | Yes | No | No | No |
| (none) | Yes | Yes | No | No |
| `protected` | Yes | Yes | Yes | No |
| `public` | Yes | Yes | Yes | Yes |

## The four ideas

| Idea | Plain meaning | Example |
| --- | --- | --- |
| Encapsulation | Hide data behind safe methods | `deposit` checks the amount |
| Abstraction | Show what, hide how | `Notifier.send` |
| Inheritance | Build on an existing class | `SavingsAccount extends Account` |
| Polymorphism | One call, many behaviours | Each notifier sends in its own way |

## Interfaces and polymorphism

```java
interface Notifier {
    void send(String to, String text);
    default void remind(String to) { send(to, "Drive closes at 6 pm"); }
}

class Email implements Notifier {
    public void send(String to, String text) { IO.println("Email to " + to + ": " + text); }
}

class Sms implements Notifier {
    public void send(String to, String text) { IO.println("SMS to " + to + ": " + text); }
}

void main() {
    List<Notifier> all = List.of(new Email(), new Sms());
    for (Notifier n : all) n.remind("Asha");   // the object decides, not the variable type
}
```

Output:

```text
Email to Asha: Drive closes at 6 pm
SMS to Asha: Drive closes at 6 pm
```

Adding WhatsApp later means writing one new class. The loop does not change.

**Interface or abstract class?**

| | Interface | Abstract class |
| --- | --- | --- |
| Says | What something **can do** | What something **is** |
| How many | A class can implement many | A class can extend one |
| Fields | Constants only | Any |
| Constructor | No | Yes |
| Choose when | Unrelated classes share an ability | Close relatives share state and code |

## Inheritance, and its traps

```java
class Animal {
    String name() { return "animal"; }
    static String kind() { return "Animal"; }
}

class Dog extends Animal {
    @Override String name() { return "dog, a kind of " + super.name(); }
    static String kind() { return "Dog"; }
}

void main() {
    Animal a = new Dog();
    IO.println(a.name());            // overriding: chosen by the real object
    IO.println(Animal.kind());       // static methods are not overridden
    IO.println(a instanceof Dog);
}
```

Output:

```text
dog, a kind of animal
Animal
true
```

- **Overriding:** the same method in a subclass, chosen **while running**.
- **Overloading:** the same name with different parameters, chosen **by the compiler**.
- Always write `@Override`. The compiler then catches spelling mistakes.

**Prefer composition.** Inherit only when the child truly **is** the parent in every way. A `Car` **has** an `Engine`. It is not one.

## Checks before the parent constructor

Before Java 25, `super(...)` had to be the first line. Now you can check values first:

```java
class Person {
    final int age;
    Person(int age) { this.age = age; }
}

class Voter extends Person {
    Voter(int age) {
        if (age < 18) throw new IllegalArgumentException("Too young: " + age);
        super(age);                    // allowed after the check since Java 25
    }
}

void main() {
    IO.println(new Voter(20).age);
    try { new Voter(15); } catch (IllegalArgumentException e) { IO.println(e.getMessage()); }
}
```

Output:

```text
20
Too young: 15
```

## `static` and `final`

| Keyword | On a variable | On a method | On a class |
| --- | --- | --- | --- |
| `static` | One shared copy | Called without an object | A nested class not tied to an outer object |
| `final` | Set once | Cannot be overridden | Cannot be extended |

A `final` list can still have items added. Only the **reference** is fixed.

## SOLID in one line each

- **S:** one reason to change.
- **O:** add new behaviour without editing old code.
- **L:** a subclass must work wherever its parent does.
- **I:** several small interfaces beat one large one.
- **D:** depend on interfaces, and receive them through the constructor.

## Common mistakes

- Public fields, or a setter for everything. Both break encapsulation.
- Calling an overridable method from a constructor. The subclass is not ready yet.
- Deep inheritance trees. Two levels is usually enough.

## Interview questions

**Why no multiple class inheritance?**  
If two parents had the same method, the choice would be unclear. Interfaces avoid most of this, and if two default methods clash, you must override.

**Can a constructor be private?**  
Yes, for example to control creation through a factory method.

**Can you override a private or static method?**  
No. A private method is not visible to the subclass, and a static one is only hidden.

**What is the diamond problem in Java?**  
Two interfaces giving the same default method. The class must write its own version, and can call `First.super.method()`.

## Exercises

1. Model a parking lot with cars, bikes and different prices.
2. Add a `SavingsAccount` with interest, without exposing the balance.
3. Take a class with a long `if/else` on a type field. Replace it with polymorphism.
4. Explain why `Square extends Rectangle` can break code that sets width and height separately.

**Going deeper:** for the order of creation, nested classes and overloading traps, see [page 12](12-classes-in-depth.md). For SOLID and patterns with code, see [page 13](13-design-and-patterns.md).

---

[Previous](02-memory-and-references.md) | [All Java pages](README.md) | [Next](04-equality-records-and-enums.md)
