# 4. Two pointers

[Previous](03-hashing.md) | [All topics](README.md) | [Next](05-sliding-window.md)

**In short:** Two indexes move through the data, and each move rules out options for good.

**Think of it like this.** Two people walking towards each other from the ends of a line.

## When to use it

Look for these clues:

- The input is sorted, or can be
- You need a pair or triplet
- You compare both ends, or rewrite an array in place

## See it work

**Worked problem:** Container with most water

![Move the shorter wall: it is what limits the water](images/04-two-pointers.svg)

1. Start with the widest pair: walls 1 and 7. The area is 1 x 8 = 8.
2. The wall of height 1 is the limit, so move it.
3. Now walls 8 and 7 are 7 apart. The area is 7 x 7 = 49.
4. Keep moving the shorter wall. Nothing beats 49.

## Why it works

The area is limited by the shorter wall. Keeping it while moving the other side makes the width smaller and can never raise the height. So every pair using that wall can be skipped safely.

## From brute force to optimised

| Step | Approach |
| --- | --- |
| Brute force | Try every pair of walls: O(n^2). |
| Optimised | Start at both ends and move the shorter wall: O(n) time, O(1) space. |
| Keep in mind | Sorting first costs O(n log n), which often decides the total. |

```python
from itertools import combinations

def max_area_brute(h):                            # O(n^2)
    return max((min(h[i], h[j]) * (j - i)
                for i, j in combinations(range(len(h)), 2)), default=0)

def max_area(h):                                  # O(n)
    left, right, best = 0, len(h) - 1, 0
    while left < right:
        best = max(best, min(h[left], h[right]) * (right - left))
        if h[left] < h[right]:                    # the shorter wall limits us
            left += 1
        else:
            right -= 1
    return best
```

<details>
<summary>Java version</summary>

```java
// Two pointers: container with most water, O(n)
static int maxArea(int[] h) {
    int l = 0, r = h.length - 1, best = 0;
    while (l < r) {
        best = Math.max(best, Math.min(h[l], h[r]) * (r - l));
        if (h[l] < h[r]) l++; else r--;
    }
    return best;
}
```

</details>

Tested in [`code/dsa_solutions.py`](../code/dsa_solutions.py) and [`code/DsaSolutions.java`](../code/DsaSolutions.java).

## Common mistakes

Not skipping duplicates in 3Sum, or using `<=` when both pointers must differ.

## Variations to expect

Closest sum instead of exact, count pairs, remove duplicates in place.

## Interview follow-ups

**Do both pointers always start at the ends?**  
No. They can start together, as in fast and slow pointers, or on two different arrays.

**What if both walls are equal?**  
Move either one. Any better pair would need both to change.

**How do you skip duplicates in 3Sum?**  
After using a value, move past every equal value next to it.

## Practice problems

Try each for 30 minutes before opening the approach. They get harder down the list.

### 1. [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) (Easy)

Say whether text reads the same both ways, ignoring case and punctuation.

<details>
<summary>Approach</summary>

Move in from both ends, skipping anything that is not a letter or digit, and compare.

**Cost:** O(n) time, O(1) space

</details>

### 2. [Move Zeroes](https://leetcode.com/problems/move-zeroes/) (Easy)

Move zeros to the end, keeping the order of the rest.

<details>
<summary>Approach</summary>

Keep a write position. Swap each non-zero value into it and move it forward.

**Cost:** O(n) time, O(1) space

</details>

### 3. [Two Sum II Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) (Medium)

Two Sum on sorted input, with constant space.

<details>
<summary>Approach</summary>

Start at both ends. If the sum is too small, move left forward. If too big, move right back.

**Cost:** O(n) time, O(1) space

</details>

### 4. [3Sum](https://leetcode.com/problems/3sum/) (Medium)

Find all different triplets that add to zero.

<details>
<summary>Approach</summary>

Sort. Fix one number, then find a pair on its right with two pointers. Skip repeated values at every position.

**Cost:** O(n^2) time

</details>

### 5. [Container with Most Water](https://leetcode.com/problems/container-with-most-water/) (Medium)

Choose two walls that hold the most water.

<details>
<summary>Approach</summary>

Start with the widest pair. Move the shorter wall, because keeping it can never give a larger area.

**Cost:** O(n) time, O(1) space

</details>

### 6. [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) (Hard)

Given wall heights, find how much rain is held.

<details>
<summary>Approach</summary>

Water above a bar is min(highest left, highest right) minus its height. With two pointers, work on the side whose highest wall is lower.

**Cost:** O(n) time, O(1) space

</details>

## Check yourself

- [ ] I can explain the picture without reading the text
- [ ] I wrote the optimised code from memory
- [ ] I can state its time and space cost, and why
- [ ] I solved at least three problems without help

[Previous](03-hashing.md) | [All topics](README.md) | [Next](05-sliding-window.md)
