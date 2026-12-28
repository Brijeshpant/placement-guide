# 1. Time and space complexity

[All topics](README.md) | [Next](02-arrays-and-strings.md)

**In short:** Complexity describes how work grows as the input grows. Drop constants and keep the biggest term.

**Think of it like this.** Finding a name in a crowd. Asking every person takes longer as the crowd grows. A sorted list of names barely gets slower.

## When to use it

Look for these clues:

- You are about to choose an approach
- The interviewer asks "can you do better?"
- The input limits are given. They hint at the cost you need

In every interview answer. Read the input limits first: n up to 20 allows 2^n, n up to 5,000 allows n^2, n up to 100,000 needs about n log n, and anything larger needs O(n) or better.

## See it work

**Worked problem:** Contains duplicate

![As input grows, the biggest term takes over](images/01-complexity.svg)

- **O(log n):** each step halves the work. Binary search.
- **O(n):** one pass. Adding up a list.
- **O(n log n):** a good sort.
- **O(n^2):** every pair. Two nested loops.
- **O(2^n):** every subset. Only for very small inputs.

## Why it works

Constants depend on the machine, so they are dropped. For large inputs the biggest term decides everything: in n^2 + 100n, at n = 10,000 the first part is 100 times the second.

## From brute force to optimised

| Step | Approach |
| --- | --- |
| Brute force | Compare every pair to find a duplicate: O(n^2) time, O(1) space. |
| Optimised | Remember seen values in a set: O(n) time, O(n) space. Sorting first gives O(n log n). |
| Keep in mind | State time and space separately. Recursion uses stack space equal to its depth. |

```python
def has_duplicate_n2(nums):                       # O(n^2) time, O(1) space
    return any(nums[i] == nums[j]
               for i in range(len(nums)) for j in range(i + 1, len(nums)))

def has_duplicate_sort(nums):                     # O(n log n) time
    s = sorted(nums)
    return any(a == b for a, b in zip(s, s[1:]))

def has_duplicate_set(nums):                      # O(n) time, O(n) space
    return len(set(nums)) != len(nums)
```

<details>
<summary>Java version</summary>

```java
// Complexity / HashSet: O(n)
static boolean hasDuplicate(int[] a) {
    Set<Integer> seen = new HashSet<>();
    for (int n : a) if (!seen.add(n)) return true;
    return false;
}
```

</details>

Tested in [`code/dsa_solutions.py`](../code/dsa_solutions.py) and [`code/DsaSolutions.java`](../code/DsaSolutions.java).

## Common mistakes

Forgetting that `x in list` is O(n), slicing copies data, and sorting is never free.

## Variations to expect

Best, average and worst case; amortised cost of appending to a list; cost of string building in a loop.

## Interview follow-ups

**Two loops one after the other: O(n^2)?**  
No. O(n) + O(n) is O(n). Only nested loops multiply.

**Does recursion use space?**  
Yes. Each waiting call takes stack space, so depth n costs O(n).

**What does amortised mean?**  
The average over many operations. Adding to a list is usually cheap, with a rare expensive resize.

## Practice problems

Try each for 30 minutes before opening the approach. They get harder down the list.

### 1. [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) (Easy)

Say whether any value appears twice.

<details>
<summary>Approach</summary>

Keep a set of values already seen. If the next value is in the set, stop.

**Cost:** O(n) time, O(n) space

</details>

### 2. [Missing Number](https://leetcode.com/problems/missing-number/) (Easy)

An array holds n different numbers from 0 to n. Find the one that is missing.

<details>
<summary>Approach</summary>

The full sum is n(n+1)/2. Subtract the actual sum. Or XOR every index and value, so that everything except the missing number cancels.

**Cost:** O(n) time, O(1) space

</details>

### 3. [Majority Element](https://leetcode.com/problems/majority-element/) (Easy)

Find the value that fills more than half of the array.

<details>
<summary>Approach</summary>

Keep a candidate and a count. A matching value adds one, a different one subtracts one. At zero, choose a new candidate. The majority cannot be fully cancelled.

**Cost:** O(n) time, O(1) space

</details>

### 4. [First Missing Positive](https://leetcode.com/problems/first-missing-positive/) (Hard)

Find the smallest positive whole number not in the array, using constant extra space.

<details>
<summary>Approach</summary>

The answer is between 1 and n+1. Swap each value v in that range into index v-1. The first index holding the wrong value gives the answer.

**Cost:** O(n) time, O(1) space

</details>

### 5. [Sort An Array](https://leetcode.com/problems/sort-an-array/) (Medium)

Sort without using the built-in sort.

<details>
<summary>Approach</summary>

Write merge sort. It is O(n log n) even on bad input, unlike a simple quicksort.

**Cost:** O(n log n) time, O(n) space

</details>

## Check yourself

- [ ] I can explain the picture without reading the text
- [ ] I wrote the optimised code from memory
- [ ] I can state its time and space cost, and why
- [ ] I solved at least three problems without help

[All topics](README.md) | [Next](02-arrays-and-strings.md)
