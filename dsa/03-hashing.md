# 3. Hash maps and hash sets

[Previous](02-arrays-and-strings.md) | [All topics](README.md) | [Next](04-two-pointers.md)

**In short:** A key leads straight to its value, so lookups take O(1) on average.

**Think of it like this.** A cloakroom. Instead of searching every coat, you hand over a ticket and get yours straight away.

## When to use it

Look for these clues:

- "Have I seen this before?"
- Counting or grouping
- Finding a partner that completes something

## See it work

**Worked problem:** Two sum

![At 7, the map already holds the 2 we need](images/03-hashing.svg)

1. Target is 9. Read 2. Its partner is 7, which is not stored yet. Store 2.
2. Read 7. Its partner is 2, which **is** stored. Done.
3. The 11 and 15 are never read.

## Why it works

For each number only one partner can work: target - n. The slow way searches the list for it. The map answers in one step.

## From brute force to optimised

| Step | Approach |
| --- | --- |
| Brute force | Check every pair: O(n^2) time. |
| Optimised | Store each number with its index, and look up the partner: O(n) time, O(n) space. |
| Keep in mind | The worst case is O(n) per lookup if many keys collide. |

```python
from itertools import combinations

def two_sum_brute(nums, target):                  # O(n^2)
    for i, j in combinations(range(len(nums)), 2):
        if nums[i] + nums[j] == target:
            return True
    return False

def two_sum(nums, target):                        # O(n) time, O(n) space
    seen = {}
    for i, n in enumerate(nums):
        if target - n in seen:
            return [seen[target - n], i]
        seen[n] = i
    return []
```

<details>
<summary>Java version</summary>

```java
// HashMap: two sum, O(n)
static int[] twoSum(int[] a, int target) {
    Map<Integer, Integer> seen = new HashMap<>();
    for (int i = 0; i < a.length; i++) {
        Integer j = seen.get(target - a[i]);
        if (j != null) return new int[]{j, i};
        seen.put(a[i], i);
    }
    return new int[0];
}
```

</details>

Tested in [`code/dsa_solutions.py`](../code/dsa_solutions.py) and [`code/DsaSolutions.java`](../code/DsaSolutions.java).

## Common mistakes

Inserting before checking, so an item pairs with itself. Using a mutable list as a key.

## Variations to expect

Return all pairs, the input is sorted, the numbers arrive as a stream.

## Interview follow-ups

**How does a hash map find a key?**  
It turns the key into a number, uses that to choose a slot, then compares the real key.

**What is a collision?**  
Two keys choosing the same slot. They are kept in a small list, or the next free slot is used.

**When is a sorted array better?**  
When you need order, ranges or less memory.

## Practice problems

Try each for 30 minutes before opening the approach. They get harder down the list.

### 1. [Two Sum](https://leetcode.com/problems/two-sum/) (Easy)

Find the positions of two numbers that add to a target.

<details>
<summary>Approach</summary>

For each number, look up its partner in a map of number to index. Store the number after checking.

**Cost:** O(n) time, O(n) space

</details>

### 2. [Valid Anagram](https://leetcode.com/problems/valid-anagram/) (Easy)

Say whether two words use the same letters the same number of times.

<details>
<summary>Approach</summary>

If lengths differ, stop. Count letters in one word and subtract using the other. All counts must be zero.

**Cost:** O(n) time

</details>

### 3. [Ransom Note](https://leetcode.com/problems/ransom-note/) (Easy)

Say whether a note can be built from the letters of a magazine, using each letter once.

<details>
<summary>Approach</summary>

Count the magazine's letters. Subtract for each letter of the note, and fail if a count goes below zero.

**Cost:** O(n + m) time

</details>

### 4. [Group Anagrams](https://leetcode.com/problems/group-anagrams/) (Medium)

Put words with the same letters together.

<details>
<summary>Approach</summary>

Give every word a key that all its anagrams share: its sorted letters, or a tuple of 26 counts. Group by key in a map.

**Cost:** O(total letters) with counts

</details>

### 5. [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) (Medium)

Find the k most common values.

<details>
<summary>Approach</summary>

Count them. Then place values in buckets by count, and read from the highest bucket down. A heap of size k also works.

**Cost:** O(n) with buckets

</details>

### 6. [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) (Medium)

Find the longest run of consecutive numbers in unsorted data.

<details>
<summary>Approach</summary>

Put all numbers in a set. Start counting only at a number whose previous number is absent, so each run is walked once.

**Cost:** O(n) time, O(n) space

</details>

### 7. [LRU Cache](https://leetcode.com/problems/lru-cache/) (Medium)

Build a cache that removes the least recently used item when full, with O(1) operations.

<details>
<summary>Approach</summary>

Use a hash map from key to node, plus a doubly linked list in order of use. Move a node to the front on every use, and remove from the back.

**Cost:** O(1) per call

</details>

## Check yourself

- [ ] I can explain the picture without reading the text
- [ ] I wrote the optimised code from memory
- [ ] I can state its time and space cost, and why
- [ ] I solved at least three problems without help

[Previous](02-arrays-and-strings.md) | [All topics](README.md) | [Next](04-two-pointers.md)
