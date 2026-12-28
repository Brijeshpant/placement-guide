# 5. Collections

[Previous](04-equality-records-and-enums.md) | [All Java pages](README.md) | [Next](06-generics.md)

**In short:** choose a collection by asking what you do most: get by position, look up by key, check membership, or take the next item.

## Which one do I need?

| You need | Use | Main costs |
| --- | --- | --- |
| Items in order, by position | `ArrayList` | get O(1), add at end O(1) on average, insert in middle O(n) |
| Both ends: stack or queue | `ArrayDeque` | add and remove at ends O(1) |
| Look up by key | `HashMap` | O(1) on average |
| Keys in sorted order | `TreeMap` | O(log n) |
| Keys in the order added | `LinkedHashMap` | O(1) on average |
| No duplicates | `HashSet`, `TreeSet`, `LinkedHashSet` | as the maps above |
| Smallest item next | `PriorityQueue` | add and remove O(log n), look O(1) |
| Shared between threads | `ConcurrentHashMap` | O(1) on average |

`LinkedList` is rarely the best choice. `ArrayList` and `ArrayDeque` are usually faster, because their items sit together in memory.

## Lists

```java
void main() {
    var marks = new ArrayList<>(List.of(70, 85, 60));
    marks.add(90);
    marks.remove(Integer.valueOf(60));     // removes the value 60
    marks.remove(0);                       // removes the item at index 0
    IO.println(marks);
    IO.println(marks.getLast() + " " + marks.reversed());

    var fixed = List.of(1, 2, 3);
    try {
        fixed.add(4);
    } catch (UnsupportedOperationException e) {
        IO.println("List.of cannot change");
    }
}
```

Output:

```text
[85, 90]
90 [90, 85]
List.of cannot change
```

**Watch `remove`.** With a list of `Integer`, `remove(0)` uses the index, and `remove(Integer.valueOf(0))` uses the value.

## Maps

```java
void main() {
    var words = "to be or not to be".split(" ");

    Map<String, Integer> count = new TreeMap<>();
    for (String w : words) count.merge(w, 1, Integer::sum);
    IO.println(count);

    Map<Integer, List<String>> byLength = new TreeMap<>();
    for (String w : words) byLength.computeIfAbsent(w.length(), k -> new ArrayList<>()).add(w);
    IO.println(byLength);

    IO.println(count.getOrDefault("java", 0));
    for (var e : count.entrySet()) if (e.getValue() > 1) IO.print(e.getKey() + " ");
    IO.println();
}
```

Output:

```text
{be=2, not=1, or=1, to=2}
{2=[to, be, or, to, be], 3=[not]}
0
be to
```

Learn `merge`, `computeIfAbsent` and `getOrDefault`. They replace most `if (map.containsKey(...))` code.

## How HashMap works inside

![hashCode chooses the bucket, equals finds the key](../images/java-hashmap.svg)

1. Take `key.hashCode()` and mix its bits.
2. Use it to choose a bucket in an array, which starts with 16 buckets.
3. If the bucket holds entries, compare keys with `equals()`.
4. When the map is 75% full, the array doubles and entries are spread again.
5. A very crowded bucket turns from a list into a balanced tree, so the worst case is O(log n) for keys that can be compared.

**The order of a `HashMap` is not promised.** Never write code that depends on it.

## Sorting

```java
record Student(String name, double cgpa) {}

void main() {
    var list = new ArrayList<>(List.of(
            new Student("Dev", 8.0), new Student("Asha", 9.1), new Student("Bala", 8.0)));

    list.sort(Comparator.comparingDouble(Student::cgpa).reversed()
                        .thenComparing(Student::name));
    for (var s : list) IO.println(s.name() + " " + s.cgpa());

    var heap = new PriorityQueue<Integer>(Comparator.reverseOrder());   // largest first
    heap.addAll(List.of(3, 9, 5));
    IO.println(heap.poll());
}
```

Output:

```text
Asha 9.1
Bala 8.0
Dev 8.0
9
```

- **`Comparable`:** the class's own natural order, through `compareTo`.
- **`Comparator`:** any other order, given from outside.
- Do not write `(a, b) -> a - b`. It can overflow. Use `Integer.compare(a, b)`.

## Stack and queue

```java
void main() {
    Deque<String> stack = new ArrayDeque<>();
    stack.push("a"); stack.push("b");
    IO.println(stack.pop());               // last in, first out

    Queue<String> queue = new ArrayDeque<>();
    queue.offer("a"); queue.offer("b");
    IO.println(queue.poll());              // first in, first out
}
```

Output:

```text
b
a
```

Avoid the old `Stack` class. `ArrayDeque` does not accept `null`.

## Removing while looping

```java
void main() {
    var nums = new ArrayList<>(List.of(1, 2, 3, 4));
    try {
        for (Integer n : nums) if (n % 2 == 0) nums.remove(n);
    } catch (ConcurrentModificationException e) {
        IO.println("Cannot change the list inside for-each");
    }
    var safe = new ArrayList<>(List.of(1, 2, 3, 4));
    safe.removeIf(n -> n % 2 == 0);
    IO.println(safe);
}
```

Output:

```text
Cannot change the list inside for-each
[1, 3]
```

## Common mistakes

- `Arrays.asList(1, 2)` gives a fixed-size list. You can replace items but not add them.
- `Collections.unmodifiableList(x)` is a view, so changes to `x` still show. `List.copyOf(x)` is a real copy.
- Calling `list.contains` inside a loop: O(n^2). Put the items in a `HashSet` first.

## Interview questions

**ArrayList or LinkedList?**  
`ArrayList` for almost everything. A linked list must walk to a position, and its nodes are scattered in memory.

**HashMap or Hashtable?**  
`Hashtable` is old and locks everything. Use `HashMap`, or `ConcurrentHashMap` for threads.

**Why does ConcurrentHashMap refuse null?**  
`get` returning null would be unclear: is the key missing, or is its value null?

**Fail-fast or weakly consistent?**  
`ArrayList` loops try to throw if the list changes. `ConcurrentHashMap` loops carry on and may or may not show the change.

## Exercises

1. Find the first character that does not repeat in a string.
2. Build an LRU cache by extending `LinkedHashMap`.
3. Group words that are anagrams.
4. Return the 3 most common words, with ties in alphabetical order.

<details>
<summary>Answer to 2</summary>

```java
class LruCache<K, V> extends LinkedHashMap<K, V> {
    private final int limit;
    LruCache(int limit) { super(16, 0.75f, true); this.limit = limit; }  // true: order by use
    @Override protected boolean removeEldestEntry(Map.Entry<K, V> oldest) { return size() > limit; }
}

void main() {
    var cache = new LruCache<String, Integer>(2);
    cache.put("a", 1); cache.put("b", 2);
    cache.get("a");                 // a is now the most recent
    cache.put("c", 3);              // so b is removed
    IO.println(cache.keySet());
}
```

Output:

```text
[a, c]
```

</details>

---

[Previous](04-equality-records-and-enums.md) | [All Java pages](README.md) | [Next](06-generics.md)
