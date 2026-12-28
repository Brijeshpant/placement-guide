# 6. Prefix sums

[Previous](05-sliding-window.md) | [All topics](README.md) | [Next](07-binary-search.md)

**In short:** Store running totals. The sum of any range is one total minus another.

**Think of it like this.** A car's distance meter. To find the length of one leg, subtract the reading at the start from the reading at the end.

## When to use it

Look for these clues:

- Many questions about sums of ranges
- Subarray sums, with negative numbers allowed
- "Equal number of" or "divisible by"

## See it work

**Worked problem:** Count subarrays that add to k

![Later total - earlier total = sum of the part between](images/06-prefix-sums.svg)

1. Values are `[3, 4, -1, 2]` and the target k is 5.
2. The running totals, starting at 0, are 0, 3, 7, 6, 8.
3. At total 8, look for an earlier total of 8 - 5 = 3. It exists.
4. So the part after that point, `[4, -1, 2]`, adds to 5.

## Why it works

Any subarray sum is one running total minus an earlier one. Instead of trying every start, ask the map how many earlier totals equal total - k.

## From brute force to optimised

| Step | Approach |
| --- | --- |
| Brute force | Add up every subarray: O(n^2). |
| Optimised | Keep a map of earlier totals and look up `total - k`: O(n) time and space. |
| Keep in mind | Building the totals costs O(n) once, then each range query is O(1). |

```python
from collections import defaultdict

def subarray_sum_brute(nums, k):                  # O(n^2)
    count = 0
    for i in range(len(nums)):
        total = 0
        for j in range(i, len(nums)):
            total += nums[j]
            count += total == k
    return count

def subarray_sum(nums, k):                        # O(n), works with negatives
    seen = defaultdict(int, {0: 1})
    total = count = 0
    for n in nums:
        total += n
        count += seen[total - k]
        seen[total] += 1
    return count
```

<details>
<summary>Java version</summary>

```java
// Prefix sums: subarrays that add to k, O(n)
static int subarraySum(int[] a, int k) {
    Map<Integer, Integer> seen = new HashMap<>(Map.of(0, 1));
    int total = 0, count = 0;
    for (int n : a) {
        total += n;
        count += seen.getOrDefault(total - k, 0);
        seen.merge(total, 1, Integer::sum);
    }
    return count;
}
```

</details>

Tested in [`code/dsa_solutions.py`](../code/dsa_solutions.py) and [`code/DsaSolutions.java`](../code/DsaSolutions.java).

## Common mistakes

Forgetting to start the map with total 0 seen once.

## Variations to expect

Divisible by K, equal zeros and ones, two-dimensional sums.

## Interview follow-ups

**Why start with total 0 seen once?**  
So that a subarray starting at the first item is counted.

**Why does a sliding window not work here?**  
With negative numbers, a longer window can have a smaller sum, so you cannot tell which way to move.

**What if values change often?**  
Use a Fenwick tree or segment tree, with O(log n) updates and queries.

## Practice problems

Try each for 30 minutes before opening the approach. They get harder down the list.

### 1. [Range Sum Query Immutable](https://leetcode.com/problems/range-sum-query-immutable/) (Easy)

Answer many range-sum questions on a fixed array.

<details>
<summary>Approach</summary>

Build running totals once. The sum from i to j is total[j+1] - total[i].

**Cost:** O(n) to build, O(1) per question

</details>

### 2. [Find Pivot Index](https://leetcode.com/problems/find-pivot-index/) (Easy)

Find the position where the sum on the left equals the sum on the right.

<details>
<summary>Approach</summary>

Know the full total. While scanning, the right sum is total minus left minus the current value.

**Cost:** O(n) time, O(1) space

</details>

### 3. [Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) (Medium)

Count subarrays that add to k. Values can be negative.

<details>
<summary>Approach</summary>

Count earlier totals in a map. At each step, add how often total - k has been seen. Start with total 0 seen once.

**Cost:** O(n) time, O(n) space

</details>

### 4. [Contiguous Array](https://leetcode.com/problems/contiguous-array/) (Medium)

Find the longest subarray with equal zeros and ones.

<details>
<summary>Approach</summary>

Treat 0 as -1. Equal counts means the same running total twice, so store the first index of each total.

**Cost:** O(n) time, O(n) space

</details>

### 5. [Subarray Sums Divisible by K](https://leetcode.com/problems/subarray-sums-divisible-by-k/) (Medium)

Count subarrays whose sum divides evenly by k.

<details>
<summary>Approach</summary>

Two totals with the same remainder have a difference divisible by k. Count remainders, and keep them non-negative.

**Cost:** O(n) time, O(k) space

</details>

### 6. [Range Sum Query 2D - Immutable](https://leetcode.com/problems/range-sum-query-2d-immutable/) (Medium)

Answer rectangle-sum questions on a fixed grid.

<details>
<summary>Approach</summary>

Store totals from the top-left corner. Take the big rectangle, subtract two strips, and add back the corner removed twice.

**Cost:** O(1) per question

</details>

## Check yourself

- [ ] I can explain the picture without reading the text
- [ ] I wrote the optimised code from memory
- [ ] I can state its time and space cost, and why
- [ ] I solved at least three problems without help

[Previous](05-sliding-window.md) | [All topics](README.md) | [Next](07-binary-search.md)
