# 14. Graphs and graph traversal

[Previous](13-heaps.md) | [All topics](README.md) | [Next](15-dynamic-programming.md)

**In short:** Items and the links between them. Mark what you have visited.

**Think of it like this.** A map of towns and roads. Mark each town you visit, or you may drive in circles.

## When to use it

Look for these clues:

- Grids, networks or dependencies
- "Connected", "reachable" or "fewest steps"
- Tasks that must happen before others

## See it work

**Worked problem:** Can every course be finished?

![Take a course when it waits for nothing](images/14-graphs.svg)

1. Beside each course, write how many courses it still waits for.
2. Course 0 waits for nothing, so take it.
3. Courses 1 and 2 now wait for nothing. Take both.
4. Course 3 waited for two, and both are done. Take it. All four are finished.

## Why it works

A course joins the queue only when everything before it is done. In a cycle, each course waits for another, so none can ever join. Fewer courses finished than exist means there is a cycle.

## From brute force to optimised

| Step | Approach |
| --- | --- |
| Brute force | Follow every path again from each node, repeating work. |
| Optimised | BFS or DFS with a visited set: O(V + E). Use Kahn's algorithm for dependency order. |
| Keep in mind | Dijkstra with a heap costs O((V + E) log V) and needs non-negative weights. |

```python
from collections import defaultdict, deque

def can_finish_dfs(n, prereqs):                   # O(V + E), three colours
    graph = defaultdict(list)
    for course, before in prereqs:
        graph[before].append(course)
    state = [0] * n                               # 0 new, 1 in progress, 2 done
    def ok(v):
        if state[v]:
            return state[v] == 2
        state[v] = 1
        if not all(ok(w) for w in graph[v]):
            return False
        state[v] = 2
        return True
    return all(ok(v) for v in range(n))

def can_finish(n, prereqs):                       # O(V + E), Kahn's algorithm
    graph, waiting = defaultdict(list), [0] * n
    for course, before in prereqs:
        graph[before].append(course)
        waiting[course] += 1
    queue = deque(i for i in range(n) if waiting[i] == 0)
    done = 0
    while queue:
        v = queue.popleft()
        done += 1
        for w in graph[v]:
            waiting[w] -= 1
            if waiting[w] == 0:
                queue.append(w)
    return done == n
```

<details>
<summary>Java version</summary>

```java
// Graphs: course schedule, O(V + E)
static boolean canFinish(int n, int[][] prereqs) {
    List<List<Integer>> graph = new ArrayList<>();
    for (int i = 0; i < n; i++) graph.add(new ArrayList<>());
    int[] waiting = new int[n];
    for (int[] p : prereqs) { graph.get(p[1]).add(p[0]); waiting[p[0]]++; }
    Deque<Integer> queue = new ArrayDeque<>();
    for (int i = 0; i < n; i++) if (waiting[i] == 0) queue.add(i);
    int done = 0;
    while (!queue.isEmpty()) {
        int v = queue.poll();
        done++;
        for (int w : graph.get(v)) if (--waiting[w] == 0) queue.add(w);
    }
    return done == n;
}
```

</details>

Tested in [`code/dsa_solutions.py`](../code/dsa_solutions.py) and [`code/DsaSolutions.java`](../code/DsaSolutions.java).

## Common mistakes

Marking nodes when they leave the queue instead of when they enter.

## Variations to expect

Return the order, find any cycle, weighted edges, count groups with union-find.

## Interview follow-ups

**BFS or DFS?**  
BFS for the fewest steps when all steps cost the same. DFS for exploring, cycles and connected groups.

**When do you need Dijkstra?**  
When steps have different, non-negative costs. With negative costs, use Bellman-Ford.

**How do you store a graph?**  
As a list of neighbours per node. A matrix suits small, dense graphs.

## Practice problems

Try each for 30 minutes before opening the approach. They get harder down the list.

### 1. [Flood Fill](https://leetcode.com/problems/flood-fill/) (Easy)

Recolour a connected area of an image.

<details>
<summary>Approach</summary>

DFS or BFS from the start, changing matching neighbours. Stop at once if the new colour equals the old one.

**Cost:** O(cells) time

</details>

### 2. [Number of Islands](https://leetcode.com/problems/number-of-islands/) (Medium)

Count groups of connected land.

<details>
<summary>Approach</summary>

Scan the grid. Each unvisited land cell starts one search that marks its whole island.

**Cost:** O(cells) time

</details>

### 3. [Clone Graph](https://leetcode.com/problems/clone-graph/) (Medium)

Copy a connected graph.

<details>
<summary>Approach</summary>

Keep a map from old node to new. Create the copy before visiting neighbours, so loops are safe.

**Cost:** O(V + E) time

</details>

### 4. [Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) (Medium)

Rot spreads to neighbours each minute. Find the time until none are fresh.

<details>
<summary>Approach</summary>

Start BFS from all rotten oranges together. Each level is one minute. Check for fresh ones left over.

**Cost:** O(cells) time

</details>

### 5. [Course Schedule](https://leetcode.com/problems/course-schedule/) (Medium)

Say whether all courses can be finished, given prerequisites.

<details>
<summary>Approach</summary>

It is possible only if there is no cycle. Repeatedly take courses with nothing left to wait for.

**Cost:** O(V + E) time

</details>

### 6. [Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) (Medium)

Give a valid order for the courses.

<details>
<summary>Approach</summary>

The same method: record courses as they leave the queue. If some are missing, no order exists.

**Cost:** O(V + E) time

</details>

### 7. [Network Delay Time](https://leetcode.com/problems/network-delay-time/) (Medium)

Find how long a signal takes to reach every node.

<details>
<summary>Approach</summary>

Dijkstra: always settle the nearest unsettled node, using a heap. The answer is the largest distance.

**Cost:** O(E log V) time

</details>

### 8. [Word Ladder](https://leetcode.com/problems/word-ladder/) (Hard)

Change one word to another, one letter at a time, in the fewest steps.

<details>
<summary>Approach</summary>

Words are nodes, linked if they differ by one letter. BFS gives the fewest steps. Group words by patterns such as h*t.

**Cost:** O(words x length^2) time

</details>

## Check yourself

- [ ] I can explain the picture without reading the text
- [ ] I wrote the optimised code from memory
- [ ] I can state its time and space cost, and why
- [ ] I solved at least three problems without help

[Previous](13-heaps.md) | [All topics](README.md) | [Next](15-dynamic-programming.md)
