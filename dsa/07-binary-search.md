# 7. Binary search

[Previous](06-prefix-sums.md) | [All topics](README.md) | [Next](08-sorting.md)

**In short:** Look at the middle and discard the half that cannot contain the answer.

**Think of it like this.** Opening a paper dictionary in the middle, then ignoring the half that cannot hold your word.

## When to use it

Look for these clues:

- The data is sorted
- Answers go "no, no, yes, yes" as a value grows
- "Smallest speed, size or time that works"

## See it work

**Worked problem:** Slowest eating speed that finishes in time

![One change from no to yes, so half can be ruled out each time](images/07-binary-search.svg)

1. Piles are `[3, 6, 7, 11]`, and there are 8 hours.
2. Speeds 1, 2 and 3 are too slow. From speed 4, every speed works.
3. Try the middle of 1 to 11, which is 6. It works, so look lower.
4. Keep halving until only 4 is left.

## Why it works

If a speed works, every faster speed also works. That single change from "no" to "yes" means one test rules out half of the range.

## From brute force to optimised

| Step | Approach |
| --- | --- |
| Brute force | Try every speed from 1 upwards: O(n x max). |
| Optimised | Search over the range of possible speeds: O(n log max). |
| Keep in mind | Each step halves the range, so a million options need about 20 steps. |

```python
def _hours(piles, speed):
    return sum((p + speed - 1) // speed for p in piles)

def min_speed_brute(piles, h):                    # O(n * max pile)
    speed = 1
    while _hours(piles, speed) > h:
        speed += 1
    return speed

def min_speed(piles, h):                          # O(n log max pile); needs h >= len(piles)
    low, high = 1, max(piles)
    while low < high:
        mid = (low + high) // 2
        if _hours(piles, mid) <= h:
            high = mid
        else:
            low = mid + 1
    return low
```

<details>
<summary>Java version</summary>

```java
// Binary search on the answer: Koko, O(n log max)
static int minSpeed(int[] piles, int h) {
    int low = 1, high = Arrays.stream(piles).max().getAsInt();
    while (low < high) {
        int mid = low + (high - low) / 2;      // avoids int overflow
        long hours = 0;
        for (int p : piles) hours += (p + (long) mid - 1) / mid;
        if (hours <= h) high = mid; else low = mid + 1;
    }
    return low;
}
```

</details>

Tested in [`code/dsa_solutions.py`](../code/dsa_solutions.py) and [`code/DsaSolutions.java`](../code/DsaSolutions.java).

## Common mistakes

Endless loops from `low = mid`, and mixing the `<` and `<=` styles.

## Variations to expect

First and last position, rotated array, minimise the maximum.

## Interview follow-ups

**Why write low + (high - low) / 2 in Java?**  
low + high can overflow an int. Python integers do not overflow.

**How do you avoid endless loops?**  
Make sure each branch shrinks the range. Here that is low = mid + 1 and high = mid.

**How many steps for a million values?**  
About 20.

## Practice problems

Try each for 30 minutes before opening the approach. They get harder down the list.

### 1. [Binary Search](https://leetcode.com/problems/binary-search/) (Easy)

Find a target in sorted data.

<details>
<summary>Approach</summary>

Compare with the middle and discard half. Decide first whether your upper limit is included.

**Cost:** O(log n) time

</details>

### 2. [Search Insert Position](https://leetcode.com/problems/search-insert-position/) (Easy)

Find where a target is, or where it should go.

<details>
<summary>Approach</summary>

Search for the first value that is at least the target.

**Cost:** O(log n) time

</details>

### 3. [Search a 2D Matrix](https://leetcode.com/problems/search-a-2d-matrix/) (Medium)

Search a grid whose rows continue in sorted order.

<details>
<summary>Approach</summary>

Treat it as one long list. Position m is at row m // columns, column m % columns.

**Cost:** O(log(rows x columns)) time

</details>

### 4. [Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/) (Medium)

Find the slowest eating speed that finishes all piles in h hours.

<details>
<summary>Approach</summary>

If a speed works, every faster one works. Binary search for the first speed that works.

**Cost:** O(n log max) time

</details>

### 5. [Find First and Last Position of Element in Sorted Array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/) (Medium)

Find where a repeated value starts and ends.

<details>
<summary>Approach</summary>

Run two searches: the first value >= target, and the first value > target. The end is one before the second.

**Cost:** O(log n) time

</details>

### 6. [Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) (Medium)

Search a sorted array that has been rotated.

<details>
<summary>Approach</summary>

One half around the middle is always in order. Check whether the target lies in that half, and choose a side.

**Cost:** O(log n) time

</details>

### 7. [Median of Two Sorted Arrays](https://leetcode.com/problems/median-of-two-sorted-arrays/) (Hard)

Find the middle value of two sorted arrays together.

<details>
<summary>Approach</summary>

Binary search a cut in the shorter array. The other cut follows. The cut is right when everything on the left is at most everything on the right.

**Cost:** O(log min(n, m)) time

</details>

## Check yourself

- [ ] I can explain the picture without reading the text
- [ ] I wrote the optimised code from memory
- [ ] I can state its time and space cost, and why
- [ ] I solved at least three problems without help

[Previous](06-prefix-sums.md) | [All topics](README.md) | [Next](08-sorting.md)
