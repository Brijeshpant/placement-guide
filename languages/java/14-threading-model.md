# 14. The threading model

[Previous](13-design-and-patterns.md) | [All Java pages](README.md) | [Next](15-inside-the-jvm.md)

**In short:** two things go wrong between threads. Their steps mix (**atomicity**), and one does not see what the other wrote (**visibility**). The Java Memory Model says exactly when you are safe.

**Think of it like this.** Office workers with notebooks. Each copies numbers from the wall board into a notebook and works there. Unless they agree when to update the board, two people can work with different numbers.

![Each thread may work with its own copy until something forces an update](../images/java-visibility.svg)

Read [page 9](09-concurrency.md) first.

## The life of a thread

![New, runnable, then waiting or blocked, and finally terminated](../images/java-thread-states.svg)

| State | Meaning |
| --- | --- |
| `NEW` | Created, not started |
| `RUNNABLE` | Running, or ready and waiting for a CPU |
| `BLOCKED` | Waiting to enter a `synchronized` block |
| `WAITING` | Waiting for a signal, with no time limit: `join`, `wait`, `park` |
| `TIMED_WAITING` | The same with a limit: `sleep`, `wait(100)` |
| `TERMINATED` | Finished. It cannot be started again |

```java
void main() throws InterruptedException {
    var lock = new Object();
    var t = Thread.ofPlatform().unstarted(() -> { synchronized (lock) { } });
    IO.println(t.getState());
    synchronized (lock) {
        t.start();
        while (t.getState() != Thread.State.BLOCKED) Thread.onSpinWait();
        IO.println(t.getState());            // it wants the lock we are holding
    }
    t.join();
    IO.println(t.getState());
}
```

Output:

```text
NEW
BLOCKED
TERMINATED
```

## Visibility and `volatile`

Without a rule between the threads, the compiler and CPU may reorder steps or keep a value in a register. A loop such as `while (!stop)` could then run for ever, even after another thread sets `stop = true`.

```java
class Worker implements Runnable {
    private volatile boolean stop;           // every read sees the latest write
    private long rounds;
    public void run() { while (!stop) rounds++; }
    void stop() { stop = true; }
}

void main() throws InterruptedException {
    var w = new Worker();
    var t = Thread.ofPlatform().start(w);
    Thread.sleep(20);
    w.stop();
    t.join(2000);
    IO.println("stopped: " + !t.isAlive());
}
```

Output:

```text
stopped: true
```

Remove `volatile`, and this may still work on your computer, or may never stop. "It worked when I tried it" proves nothing here.

## Happens-before: the rule behind it all

If action A **happens-before** action B, then B sees everything A did. The main ways to get this:

| This | Happens-before |
| --- | --- |
| An earlier line in one thread | Later lines in the same thread |
| Releasing a lock | The next thread taking the **same** lock |
| Writing a `volatile` field | Later reads that see that write |
| `thread.start()` | Everything in that thread |
| Everything in a thread | Another thread returning from its `join()` |
| Putting into a concurrent collection | Another thread taking it out |

**If two threads use the same data, at least one writes, and no such rule connects them, you have a data race.**

## What each tool guarantees

| | One at a time | Others see changes | Can give up waiting |
| --- | --- | --- | --- |
| `volatile` | No | Yes | Not needed |
| `AtomicInteger` | One operation | Yes | Not needed |
| `synchronized` | A whole block | Yes | No |
| `ReentrantLock` | A whole block | Yes | Yes, with `tryLock` |

Atomics use **compare-and-set**: "change 5 to 6, but only if it is still 5". If another thread was faster, try again.

```java
void main() {
    var best = new AtomicInteger(5);
    IO.println(best.compareAndSet(5, 6) + " " + best.compareAndSet(5, 7) + " " + best);
    IO.println(best.accumulateAndGet(9, Math::max));     // retries by itself
}
```

Output:

```text
true false 6
9
```

## Locks with a time limit

```java
void main() throws Exception {
    var lock = new ReentrantLock();
    lock.lock();                                          // main holds it
    try (var pool = Executors.newSingleThreadExecutor()) {
        boolean got = pool.submit(() -> lock.tryLock(50, TimeUnit.MILLISECONDS)).get();
        IO.println("other thread got it: " + got);        // gave up, no deadlock
    } finally {
        lock.unlock();                                    // always in finally
    }
}
```

Output:

```text
other thread got it: false
```

**Reentrant** means a thread that holds a lock can take it again. `synchronized` is reentrant too.

`ReadWriteLock` lets many readers in together, but only one writer. It helps when reads are long and far more common than writes.

## Waiting for a condition

`wait` releases the lock and sleeps. `notifyAll` wakes those waiting.

```java
class Mailbox {
    private String letter;
    synchronized void put(String s) throws InterruptedException {
        while (letter != null) wait();        // a loop, never an if
        letter = s;
        notifyAll();
    }
    synchronized String take() throws InterruptedException {
        while (letter == null) wait();
        String s = letter;
        letter = null;
        notifyAll();
        return s;
    }
}

void main() throws Exception {
    var box = new Mailbox();
    var sender = Thread.startVirtualThread(() -> {
        try { for (var s : List.of("a", "b", "c")) box.put(s); }
        catch (InterruptedException e) { Thread.currentThread().interrupt(); }
    });
    IO.println(box.take() + box.take() + box.take());
    sender.join();
}
```

Output:

```text
abc
```

**Why a loop?** A thread can wake without a signal, or another thread may have taken the letter first. In real code, use `BlockingQueue`. Interviewers ask for this version to see whether you understand it.

## How a thread pool decides

```java
void main() {
    var gate = new CountDownLatch(1);
    var pool = new ThreadPoolExecutor(1, 2, 1, TimeUnit.SECONDS, new ArrayBlockingQueue<>(1));
    Runnable task = () -> { try { gate.await(); } catch (InterruptedException e) { } };
    for (int i = 1; i <= 4; i++) {
        try {
            pool.execute(task);
            IO.println("task " + i + ": threads=" + pool.getPoolSize() + " queued=" + pool.getQueue().size());
        } catch (RejectedExecutionException e) {
            IO.println("task " + i + ": rejected");
        }
    }
    gate.countDown();
    pool.shutdown();
}
```

Output:

```text
task 1: threads=1 queued=0
task 2: threads=1 queued=1
task 3: threads=2 queued=1
task 4: rejected
```

**The surprise:** extra threads are added only **after the queue is full**.

1. Fewer than the core number of threads? Start one.
2. Otherwise, put the task in the queue.
3. Queue full? Start a thread, up to the maximum.
4. Still no room? Reject the task.

`newFixedThreadPool` has a queue with no limit, so a slow system can fill the memory. For servers, prefer a limited queue and decide what happens when it is full.

**How many threads?** For calculation, about the number of CPU cores. For waiting on platform threads: cores x (1 + waiting time / working time). For waiting on virtual threads, one per task.

## Virtual threads: what happens underneath

![Many virtual threads share a few carrier threads](../images/java-virtual-threads.svg)

1. The JVM runs virtual threads on a small group of platform threads, called **carriers**.
2. When a virtual thread waits for the network, it is **unmounted**. Its stack moves to the heap.
3. The carrier runs another virtual thread at once.
4. When the data arrives, the first one continues, perhaps on a different carrier.

- **Pinning** means that it cannot be unmounted. Java 24 removed the usual cause, `synchronized`. Calls through native code can still pin.
- They do not take turns by force. A long calculation keeps its carrier busy.
- Millions of threads can each hold a `ThreadLocal`, so prefer scoped values.

## Helpers that coordinate

| Tool | Use |
| --- | --- |
| `CountDownLatch` | Wait until N things are done, once |
| `CyclicBarrier` | N threads wait for each other, again and again |
| `Semaphore` | Let at most N in at once |
| `Phaser` | A barrier whose members can change |

```java
void main() throws InterruptedException {
    var limit = new Semaphore(3);
    var now = new AtomicInteger();
    var most = new AtomicInteger();
    try (var pool = Executors.newVirtualThreadPerTaskExecutor()) {
        for (int i = 0; i < 50; i++) pool.submit(() -> {
            limit.acquire();
            try {
                most.accumulateAndGet(now.incrementAndGet(), Math::max);
                Thread.sleep(2);
            } finally { now.decrementAndGet(); limit.release(); }
            return null;
        });
    }
    IO.println("never more than 3 at once: " + (most.get() <= 3));
}
```

Output:

```text
never more than 3 at once: true
```

## Three ways to get stuck

| Problem | What happens | Fix |
| --- | --- | --- |
| Deadlock | Each waits for the other's lock | One fixed lock order, or `tryLock` |
| Livelock | Both keep politely stepping aside | Wait a random time before retrying |
| Starvation | One never gets a turn | Fair locks, shorter locked sections |

**Finding a deadlock:** run `jps` for the process number, then `jstack <pid>`. For deadlocked platform threads, it prints the lock each one holds and wants.

## Safe publication

An object can be seen half-built if it is shared carelessly. Share it through a `final` field, a `volatile` field, a lock, a static initialiser or a concurrent collection. **Objects whose fields are all `final` are safe once built,** as long as `this` does not escape from the constructor.

This is why old "double-checked locking" needs `volatile`:

```java
static class Config {                              // "static" only for the short form: see page 13
    private static volatile Config one;            // without volatile, this is broken
    static Config get() {
        Config c = one;
        if (c == null) {
            synchronized (Config.class) {
                c = one;
                if (c == null) one = c = new Config();
            }
        }
        return c;
    }
}

void main() {
    IO.println(Config.get() == Config.get());
}
```

Output:

```text
true
```

The holder version on [page 13](13-design-and-patterns.md) is simpler.

## Interview questions

**Is `volatile` enough for a counter?**  
No. `count++` is read, add, write. Visibility does not make three steps into one.

**`notify` or `notifyAll`?**  
`notifyAll`, unless every waiting thread is the same and one wake-up is enough. `notify` can wake the wrong one.

**Why must `wait` be called while holding the lock?**  
Otherwise the signal could arrive between checking the condition and going to sleep, and be missed.

**What does a static synchronized method lock?**  
The `Class` object. An instance method locks `this`. So the two do not block each other.

**How do you stop a thread?**  
Ask it to. Call `interrupt()`, and have the task check `isInterrupted()` or handle `InterruptedException`. `Thread.stop` is not usable.

**What is a daemon thread?**  
One that does not keep the JVM alive. Virtual threads are always daemon threads.

**How does `ConcurrentHashMap` stay fast?**  
Reads normally take no lock. Writes lock only one bucket, or use compare-and-set when it is empty.

## Exercises

1. Print odd and even numbers in order, using two threads.
2. Build a deadlock, find it with `jstack`, then fix it.
3. Write a rate limiter that allows 5 calls a second.
4. Explain why `if (!map.containsKey(k)) map.put(k, v)` is unsafe, even with a `ConcurrentHashMap`.

<details>
<summary>Answer to 1</summary>

```java
class Turns {
    private int next = 1;
    synchronized void print(int remainder, int max, StringBuilder out) throws InterruptedException {
        while (next <= max) {
            if (next % 2 == remainder) {
                out.append(next++).append(' ');
                notifyAll();
            } else wait();
        }
        notifyAll();
    }
}

void main() throws InterruptedException {
    var turns = new Turns();
    var out = new StringBuilder();
    Thread[] both = new Thread[2];
    for (int i = 0; i < 2; i++) {
        int remainder = i;
        both[i] = Thread.ofPlatform().start(() -> {
            try { turns.print(remainder, 10, out); } catch (InterruptedException e) { }
        });
    }
    for (var t : both) t.join();
    IO.println(out);
}
```

Output:

```text
1 2 3 4 5 6 7 8 9 10
```

</details>

---

[Previous](13-design-and-patterns.md) | [All Java pages](README.md) | [Next](15-inside-the-jvm.md)
