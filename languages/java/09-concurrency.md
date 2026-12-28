# 9. Concurrency

[Previous](08-lambdas-and-streams.md) | [All Java pages](README.md) | [Next](10-modern-java.md)

**In short:** threads let a program do several things at once. The hard part is sharing data safely.

**Think of it like this.** Two cooks sharing one kitchen finish sooner, until both reach for the same pan.

## The problem: a race condition

`count++` looks like one step but is three: read, add, write. Two threads can read the same old value, and one update is lost.

![Two threads read 5, and both write 6](../images/java-race.svg)

```java
void main() throws InterruptedException {
    var safe = new AtomicInteger();
    int[] unsafe = {0};
    Runnable work = () -> {
        for (int i = 0; i < 100_000; i++) { unsafe[0]++; safe.incrementAndGet(); }
    };
    Thread a = Thread.ofPlatform().start(work), b = Thread.ofPlatform().start(work);
    a.join();                            // wait for each to finish
    b.join();
    IO.println("safe: " + safe.get());
    IO.println("unsafe is never too high: " + (unsafe[0] <= 200_000));
}
```

Output:

```text
safe: 200000
unsafe is never too high: true
```

Print `unsafe[0]` yourself and run it a few times. The value is often below 200,000, and changes.

## Tools for sharing safely

| Tool | Use it for |
| --- | --- |
| Do not share | Best choice: give each thread its own data |
| Objects that cannot change | Safe with no locks: records, `List.copyOf` |
| `AtomicInteger`, `LongAdder` | One counter |
| `synchronized` | A few lines that must run by one thread at a time |
| `ReentrantLock` | As above, plus a time limit or "try" |
| `ConcurrentHashMap` | A shared map |
| `BlockingQueue` | Passing work from producers to consumers |
| `volatile` | One flag that other threads must see. It does **not** make `++` safe |

```java
class Wallet {
    private int balance = 100;
    synchronized boolean spend(int amount) {      // check and change as one step
        if (balance < amount) return false;
        balance -= amount;
        return true;
    }
}

void main() throws Exception {
    var wallet = new Wallet();
    try (var pool = Executors.newFixedThreadPool(2)) {
        var first = pool.submit(() -> wallet.spend(80));
        var second = pool.submit(() -> wallet.spend(80));
        IO.println(first.get() ^ second.get());   // exactly one succeeds
    }
}
```

Output:

```text
true
```

## Executors: do not create threads by hand

A pool reuses threads. `submit` returns a `Future`, a ticket for a result that will be ready later.

```java
void main() throws Exception {
    try (var pool = Executors.newFixedThreadPool(3)) {
        var tasks = new ArrayList<Callable<Integer>>();
        for (int n = 1; n <= 4; n++) { int k = n; tasks.add(() -> k * k); }
        int total = 0;
        for (Future<Integer> f : pool.invokeAll(tasks)) total += f.get();
        IO.println(total);
    }                                              // close waits for the tasks
}
```

Output:

```text
30
```

## Virtual threads (final in Java 21)

A normal (platform) thread is backed by an operating system thread, so thousands are expensive. A **virtual thread** is light. While it waits for the network or disk, it steps aside and lets another run.

```java
void main() {
    var done = new AtomicInteger();
    try (var pool = Executors.newVirtualThreadPerTaskExecutor()) {
        for (int i = 0; i < 10_000; i++)
            pool.submit(() -> { Thread.sleep(50); return done.incrementAndGet(); });
    }
    IO.println(done.get() + " tasks finished");
}
```

Output:

```text
10000 tasks finished
```

| Work | Use |
| --- | --- |
| Mostly waiting: web calls, databases | Virtual threads, one per task |
| Mostly calculating | A fixed pool about the size of the CPU core count |

- Virtual threads do not make code faster. They let more tasks **wait** at once.
- Do not pool them. To limit calls to a database, use a `Semaphore`.
- Before Java 24, waiting inside `synchronized` could block the carrier thread. Java 24 removed most of that problem.

## Combining results: CompletableFuture

```java
void main() {
    var price = CompletableFuture.supplyAsync(() -> 100);
    var tax = CompletableFuture.supplyAsync(() -> 18);
    IO.println(price.thenCombine(tax, Integer::sum)
            .thenApply(total -> "Total: " + total)
            .exceptionally(e -> "Could not work it out")
            .join());
}
```

Output:

```text
Total: 118
```

With virtual threads, plain step-by-step code is often easier to read than long chains.

## Scoped values (final in Java 25)

A scoped value shares something, such as the current user, with every method called inside a block. It cannot be changed there, and it disappears at the end. It is a safer choice than `ThreadLocal` for many cases.

```java
static final ScopedValue<String> USER = ScopedValue.newInstance();

void audit() { IO.println("done by " + USER.get()); }

void main() {
    ScopedValue.where(USER, "Asha").run(this::audit);
    IO.println(USER.isBound());
}
```

Output:

```text
done by Asha
false
```

## Deadlock

Thread 1 holds lock A and wants B. Thread 2 holds B and wants A. Neither can move.

**Prevent it:** always take locks in the same order, hold them briefly, never call unknown code while holding one, and use `tryLock` with a time limit.

## Common mistakes

- Calling `run()` instead of `start()`. `run()` executes in the current thread.
- Checking and then acting on a shared map in two steps. Use `computeIfAbsent` or `merge`.
- Swallowing `InterruptedException`. Restore it with `Thread.currentThread().interrupt()`, or pass it on.
- Testing once and assuming it is safe. Race conditions hide.

## Interview questions

**Process or thread?**  
A process has its own memory. Threads in a process share it.

**`synchronized` or `volatile`?**  
`volatile` makes a write visible to others. `synchronized` does that **and** lets one thread in at a time.

**`wait` or `sleep`?**  
`wait` releases the lock and needs a signal. `sleep` only pauses and keeps any lock.

**What is happens-before?**  
A promise about order: if one action happens-before another, the second sees its results. Unlocking and then locking the same lock gives this, and so does a volatile write followed by a read.

**When would you not use virtual threads?**  
For heavy calculation, where the CPU is the limit.

## Exercises

1. Run the race sample ten times and write down each `unsafe` value.
2. Write a producer and a consumer using `ArrayBlockingQueue`.
3. Create a deadlock on purpose with two locks, then fix it.
4. Download 50 pages with virtual threads, with at most 5 at a time.

<details>
<summary>Answer to 2</summary>

```java
void main() throws InterruptedException {
    var queue = new ArrayBlockingQueue<Integer>(2);      // put waits when full
    var producer = Thread.startVirtualThread(() -> {
        try {
            for (int i = 1; i <= 4; i++) queue.put(i);
            queue.put(-1);                               // "no more work"
        } catch (InterruptedException e) { Thread.currentThread().interrupt(); }
    });
    int sum = 0;
    for (int n; (n = queue.take()) != -1; ) sum += n;
    producer.join();
    IO.println(sum);
}
```

Output:

```text
10
```

</details>

**Going deeper:** for thread states, `volatile`, happens-before and pool behaviour, see [page 14](14-threading-model.md).

---

[Previous](08-lambdas-and-streams.md) | [All Java pages](README.md) | [Next](10-modern-java.md)
