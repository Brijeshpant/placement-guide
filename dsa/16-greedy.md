# 16. Greedy algorithms

[Previous](15-dynamic-programming.md) | [All topics](README.md) | [Next](17-tries.md)

**In short:** Take the best local choice and never go back.

**Think of it like this.** Watching the most films in a day. Always pick the one that **ends** first, because it leaves the most time.

## When to use it

Look for these clues:

- A simple local rule seems enough
- Meetings, ranges or deadlines
- Sorting makes the next choice obvious

## See it work

**Worked problem:** Most meetings without overlap

![Always take the meeting that ends first](images/16-greedy.svg)

1. Sort the meetings by end time: A, B, C, D, E.
2. Take A, which ends at 3.
3. B starts at 2, before A ends. Skip it.
4. Take C, which starts at 4. Skip D. Take E. That makes 3 meetings.

## Why it works

Suppose a best plan starts with some other meeting. Swap in the one that ends earliest. It still fits, and the plan is no worse. This is called an exchange argument.

## From brute force to optimised

| Step | Approach |
| --- | --- |
| Brute force | Try every group of intervals: O(2^n). |
| Optimised | Sort by end time and take each one that fits: O(n log n). |
| Keep in mind | Sorting usually decides the cost. |

```python
from itertools import combinations

def max_intervals_brute(items):                   # O(2^n)
    def fits(group):
        group = sorted(group)
        return all(a[1] <= b[0] for a, b in zip(group, group[1:]))
    return max(r for r in range(len(items) + 1)
               for group in combinations(items, r) if fits(group))

def max_intervals(items):                         # O(n log n), sort by END
    count, last_end = 0, float("-inf")
    for start, end in sorted(items, key=lambda x: x[1]):
        if start >= last_end:
            count += 1
            last_end = end
    return count
```

<details>
<summary>Java version</summary>

```java
// Greedy: most non-overlapping intervals, O(n log n)
static int maxIntervals(int[][] items) {
    int[][] s = items.clone();
    Arrays.sort(s, Comparator.comparingInt(x -> x[1]));
    int count = 0, lastEnd = Integer.MIN_VALUE;
    for (int[] x : s) if (x[0] >= lastEnd) { count++; lastEnd = x[1]; }
    return count;
}
```

</details>

Tested in [`code/dsa_solutions.py`](../code/dsa_solutions.py) and [`code/DsaSolutions.java`](../code/DsaSolutions.java).

## Common mistakes

Assuming greedy works. Coins 1, 3, 4 for amount 6 break it.

## Variations to expect

Minimum removals, minimum rooms, weighted intervals (which need DP).

## Interview follow-ups

**How do you know greedy is right?**  
Give an exchange argument, or try hard to find a small counterexample.

**Why not sort by start time or by length?**  
An early start can last all day. A short meeting can overlap two others.

**What if meetings have different values?**  
Greedy fails. Use DP with binary search.

## Practice problems

Try each for 30 minutes before opening the approach. They get harder down the list.

### 1. [Assign Cookies](https://leetcode.com/problems/assign-cookies/) (Easy)

Give cookies to children so the most are satisfied.

<details>
<summary>Approach</summary>

Sort both. Give the smallest cookie that is big enough to the least greedy child.

**Cost:** O(n log n) time

</details>

### 2. [Jump Game](https://leetcode.com/problems/jump-game/) (Medium)

Say whether you can reach the end, given the longest jump at each position.

<details>
<summary>Approach</summary>

Track the furthest reachable position. If you stand beyond it, fail.

**Cost:** O(n) time, O(1) space

</details>

### 3. [Jump Game II](https://leetcode.com/problems/jump-game-ii/) (Medium)

Reach the end in the fewest jumps.

<details>
<summary>Approach</summary>

Treat each jump as a range. When you reach the end of the current range, count a jump and extend to the furthest seen.

**Cost:** O(n) time, O(1) space

</details>

### 4. [Non Overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/) (Medium)

Remove the fewest ranges so none overlap.

<details>
<summary>Approach</summary>

Sort by end and keep every range that fits. The answer is the total minus those kept.

**Cost:** O(n log n) time

</details>

### 5. [Gas Station](https://leetcode.com/problems/gas-station/) (Medium)

Find the starting station for a full circle.

<details>
<summary>Approach</summary>

If total fuel is less than total cost, it is impossible. Otherwise, whenever the tank goes negative, start from the next station.

**Cost:** O(n) time, O(1) space

</details>

### 6. [Partition Labels](https://leetcode.com/problems/partition-labels/) (Medium)

Cut a string into as many parts as possible, with each letter in one part only.

<details>
<summary>Approach</summary>

Record the last position of each letter. Extend the current part to the furthest last position, and cut when you reach it.

**Cost:** O(n) time

</details>

### 7. [Candy](https://leetcode.com/problems/candy/) (Hard)

Give the fewest sweets so that a child with a higher rating gets more than each neighbour.

<details>
<summary>Approach</summary>

Go left to right for left neighbours, then right to left for right neighbours, keeping the larger value.

**Cost:** O(n) time, O(n) space

</details>

## Check yourself

- [ ] I can explain the picture without reading the text
- [ ] I wrote the optimised code from memory
- [ ] I can state its time and space cost, and why
- [ ] I solved at least three problems without help

[Previous](15-dynamic-programming.md) | [All topics](README.md) | [Next](17-tries.md)
