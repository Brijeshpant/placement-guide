# Moving to another language

[All languages](README.md) | [Java](java/README.md) | [Python](python/README.md)

**In short:** ideas move between languages. Learn one language deeply, and the second takes weeks, not years.

Learn a second language when a job, course or team needs it, not to make a resume longer.

## Which language for which goal?

| Goal | Language | Why |
| --- | --- | --- |
| AI, data, automation | Python | Most libraries are here |
| Enterprise backend | Java | Very common in large companies |
| Web pages, full stack | JavaScript, then TypeScript | The only language every browser runs |
| Competitive programming, systems, games | C++ | Fast, with control of memory |
| Cloud tools and services | Go | Small and simple, good concurrency |

## The same ideas in four languages

| Idea | Python | Java | JavaScript | C++ |
| --- | --- | --- | --- | --- |
| Types checked | While running | By the compiler | While running | By the compiler |
| Growing list | `list` | `ArrayList` | `Array` | `vector` |
| Hash map | `dict` | `HashMap` | `Map` | `unordered_map` |
| Set | `set` | `HashSet` | `Set` | `unordered_set` |
| Sorted map | None built in | `TreeMap` | None built in | `map` |
| Smallest first | `heapq` | `PriorityQueue` | None built in | `priority_queue` (largest first) |
| No value | `None` | `null` | `null`, `undefined` | `nullptr`, `std::optional` |
| Memory | Automatic | Automatic | Automatic | You decide who owns it |
| Many waits at once | `asyncio`, threads | Virtual threads | Event loop | Threads, coroutines |

## One task, four languages

Count the words and print the most common, with ties in alphabetical order.

**Python**

```python
from collections import Counter

words = "to be or not to be".split()
best = min(Counter(words).items(), key=lambda kv: (-kv[1], kv[0]))
print(*best)
```

Output:

```text
be 2
```

**Java 25**

```java
void main() {
    var count = new TreeMap<String, Integer>();
    for (var w : "to be or not to be".split(" ")) count.merge(w, 1, Integer::sum);
    var best = count.firstEntry();
    for (var e : count.entrySet()) if (e.getValue() > best.getValue()) best = e;
    IO.println(best.getKey() + " " + best.getValue());
}
```

Output:

```text
be 2
```

**JavaScript**

```javascript
const count = new Map();
for (const w of "to be or not to be".split(" ")) count.set(w, (count.get(w) ?? 0) + 1);
const [best] = [...count].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]));
console.log(...best);
```

Output:

```text
be 2
```

**C++17**

```cpp
#include <iostream>
#include <map>
#include <sstream>
#include <string>

int main() {
    std::map<std::string, int> count;            // kept in key order
    std::istringstream in("to be or not to be");
    for (std::string w; in >> w; ) ++count[w];
    auto best = count.begin();
    for (auto it = count.begin(); it != count.end(); ++it)
        if (it->second > best->second) best = it;
    std::cout << best->first << ' ' << best->second << '\n';
}
```

Output:

```text
be 2
```

## JavaScript: what surprises people

```javascript
console.log(1 == "1", 1 === "1");            // always use ===
console.log([10, 9, 1].sort());              // sorts as TEXT by default
console.log([10, 9, 1].sort((a, b) => a - b));

console.log("first");
setTimeout(() => console.log("timer"), 0);   // waits until current code ends
Promise.resolve().then(() => console.log("promise"));
console.log("last");
```

Output:

```text
true false
[ 1, 10, 9 ]
[ 1, 9, 10 ]
first
last
promise
timer
```

- One thread runs your code. Waiting work is placed in queues, and promises go before timers.
- Use `const` by default and `let` if it changes. Avoid `var`.
- An arrow function takes `this` from the code around it.
- Learn **TypeScript** next. It adds types, and most teams use it.

## C++: what surprises people

```cpp
#include <iostream>
#include <memory>
#include <vector>

void byCopy(std::vector<int> v) { v[0] = 99; }
void byReference(std::vector<int>& v) { v[0] = 99; }

struct File {
    File() { std::cout << "open\n"; }
    ~File() { std::cout << "close\n"; }          // runs when the owner goes away
};

int main() {
    std::vector<int> v{1, 2};
    byCopy(v);
    std::cout << v[0] << '\n';                   // objects ARE copied by default
    byReference(v);
    std::cout << v[0] << '\n';
    {
        auto file = std::make_unique<File>();    // one owner, freed automatically
    }
    std::cout << "end\n";
}
```

Output:

```text
1
99
open
close
end
```

- Pass large objects as `const T&` to avoid copying.
- Avoid `new` and `delete`. Use containers and smart pointers.
- Reading past the end of an array is **undefined behaviour**: it may crash, or seem to work.
- `int` overflow is also undefined. Use `long long` in coding tests.

## Learning a second language in four weeks

| Week | Do this |
| --- | --- |
| 1 | Types, strings, loops, functions. Solve 10 easy problems you have solved before |
| 2 | Collections and classes. Solve 10 medium problems again |
| 3 | Errors, files, the build tool and tests. Rebuild a small old project |
| 4 | Its special ideas: ownership in C++, the event loop in JavaScript, the JVM in Java |

**The test:** can you explain what this language does **better and worse** than your first one? That is also the interview question.
