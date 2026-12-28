# 5. Sliding window

[Previous](04-two-pointers.md) | [All topics](README.md) | [Next](06-prefix-sums.md)

**In short:** Keep a continuous window. Grow it on the right, and shrink it on the left when it breaks the rule.

**Think of it like this.** Looking out of a train window. New scenery enters on one side as old scenery leaves on the other.

## When to use it

Look for these clues:

- The words longest, shortest or maximum
- A **continuous** part of an array or string
- A rule that breaks as the part grows

## See it work

**Worked problem:** Longest substring without repeats

![The window slides right and drops letters only when one repeats](images/05-sliding-window.svg)

1. Grow over `a`, `b`, `c`. All are different, so the length is 3.
2. The next `a` repeats. Drop the first `a`.
3. The next `b` repeats. Drop the first `b`.
4. The last `b` repeats again. Drop `c`, `a` and the old `b`. The best stays 3.

## Why it works

Neighbouring windows share most of their letters. You only update what entered and what left. Each letter enters once and leaves at most once, so the total work is O(n) even with a loop inside a loop.

## From brute force to optimised

| Step | Approach |
| --- | --- |
| Brute force | Check every substring: O(n^2) or worse. |
| Optimised | Each item enters and leaves once: O(n) time. |
| Keep in mind | Space depends on what the window remembers, such as a set of letters. |

```python
def longest_unique_brute(s):                      # O(n^3)
    return max((j - i for i in range(len(s)) for j in range(i + 1, len(s) + 1)
                if len(set(s[i:j])) == j - i), default=0)

def longest_unique(s):                            # O(n)
    window, left, best = set(), 0, 0
    for right, ch in enumerate(s):
        while ch in window:
            window.remove(s[left])
            left += 1
        window.add(ch)
        best = max(best, right - left + 1)
    return best
```

<details>
<summary>Java version</summary>

```java
// Sliding window: longest unique substring, O(n)
static int longestUnique(String s) {
    Set<Character> window = new HashSet<>();
    int left = 0, best = 0;
    for (int right = 0; right < s.length(); right++) {
        while (window.contains(s.charAt(right))) window.remove(s.charAt(left++));
        window.add(s.charAt(right));
        best = Math.max(best, right - left + 1);
    }
    return best;
}
```

</details>

Tested in [`code/dsa_solutions.py`](../code/dsa_solutions.py) and [`code/DsaSolutions.java`](../code/DsaSolutions.java).

## Common mistakes

Using it for sums when numbers can be negative. Recording the answer before the window is valid.

## Variations to expect

At most K distinct letters, exactly K, fixed size, return the substring itself.

## Interview follow-ups

**Why not O(n^2), with a while inside a for?**  
The left edge only moves forward, at most n steps in total.

**When does it fail?**  
For sums with negative numbers, because growing no longer always raises the sum. Use prefix sums.

**How do you count windows with exactly K?**  
Count those with at most K, and subtract those with at most K - 1.

## Practice problems

Try each for 30 minutes before opening the approach. They get harder down the list.

### 1. [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) (Easy)

Find the best profit from buying once and selling later.

<details>
<summary>Approach</summary>

Track the lowest price so far. At each price, check the profit from selling now.

**Cost:** O(n) time, O(1) space

</details>

### 2. [Maximum Average Subarray I](https://leetcode.com/problems/maximum-average-subarray-i/) (Easy)

Find the best average of any k values in a row.

<details>
<summary>Approach</summary>

Fixed window. Add the new value and subtract the one that leaves.

**Cost:** O(n) time, O(1) space

</details>

### 3. [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) (Medium)

Find the longest stretch with no repeated character.

<details>
<summary>Approach</summary>

Grow on the right. While the new character is already inside, remove from the left.

**Cost:** O(n) time

</details>

### 4. [Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/) (Medium)

You may change k letters. Find the longest stretch that can become one repeated letter.

<details>
<summary>Approach</summary>

A window is valid if its length minus its most common letter count is at most k. Shrink when it is not.

**Cost:** O(n) time

</details>

### 5. [Permutation in String](https://leetcode.com/problems/permutation-in-string/) (Medium)

Say whether one string contains any rearrangement of another.

<details>
<summary>Approach</summary>

Slide a window of the short string's length and compare letter counts, updating two counts at each step.

**Cost:** O(n) time

</details>

### 6. [Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/) (Hard)

Find the shortest part of s that contains every letter of t.

<details>
<summary>Approach</summary>

Grow until all needed counts are met. Then shrink from the left while still valid, recording the shortest.

**Cost:** O(n + m) time

</details>

### 7. [Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/) (Hard)

Give the largest value in every window of size k.

<details>
<summary>Approach</summary>

Keep a deque of indexes with values decreasing. Drop smaller values from the back and expired indexes from the front. The front is the maximum.

**Cost:** O(n) time, O(k) space

</details>

## Check yourself

- [ ] I can explain the picture without reading the text
- [ ] I wrote the optimised code from memory
- [ ] I can state its time and space cost, and why
- [ ] I solved at least three problems without help

[Previous](04-two-pointers.md) | [All topics](README.md) | [Next](06-prefix-sums.md)
