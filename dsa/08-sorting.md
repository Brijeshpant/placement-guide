# 8. Sorting

[Previous](07-binary-search.md) | [All topics](README.md) | [Next](09-backtracking.md)

**In short:** Putting data in order often makes the real problem simple.

**Think of it like this.** Sorting exam papers with friends. Split the pile, let each person sort a part, then merge the sorted piles.

## When to use it

Look for these clues:

- Order would reveal neighbours, overlaps or duplicates
- You need the kth item, or items grouped
- The problem gets easy once data is in order

## See it work

**Worked problem:** Merge sort

![Split to single items, then merge in order](images/08-sorting.svg)

1. Split `[5, 2, 4, 1]` until each part has one item.
2. Merge pairs: `[2, 5]` and `[1, 4]`.
3. Merge again, always taking the smaller front item: 1, 2, 4, 5.

## Why it works

There are about log n levels of splitting, and each level handles all n items once. That gives n log n. Merging is quick because both halves are already in order.

## From brute force to optimised

| Step | Approach |
| --- | --- |
| Brute force | Bubble or insertion sort: O(n^2). |
| Optimised | Merge sort: O(n log n) always, O(n) space, stable. Quicksort: O(n log n) average, O(n^2) worst. |
| Keep in mind | Counting sort reaches O(n + k) when values are small whole numbers. |

```python
def merge_sort(nums):                             # O(n log n) time, O(n) space
    if len(nums) <= 1:
        return nums[:]
    mid = len(nums) // 2
    a, b = merge_sort(nums[:mid]), merge_sort(nums[mid:])
    out, i, j = [], 0, 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:                          # <= keeps the sort stable
            out.append(a[i]); i += 1
        else:
            out.append(b[j]); j += 1
    return out + a[i:] + b[j:]
```

<details>
<summary>Java version</summary>

```java
// Sorting: merge sort, O(n log n)
static int[] mergeSort(int[] a) {
    if (a.length <= 1) return a.clone();
    int mid = a.length / 2;
    int[] x = mergeSort(Arrays.copyOfRange(a, 0, mid));
    int[] y = mergeSort(Arrays.copyOfRange(a, mid, a.length));
    int[] out = new int[a.length];
    for (int i = 0, j = 0, k = 0; k < out.length; k++)
        out[k] = (j == y.length || (i < x.length && x[i] <= y[j])) ? x[i++] : y[j++];
    return out;
}
```

</details>

Tested in [`code/dsa_solutions.py`](../code/dsa_solutions.py) and [`code/DsaSolutions.java`](../code/DsaSolutions.java).

## Common mistakes

Sorting when a hash map gives O(n). Not knowing whether the sort is stable.

## Variations to expect

Sort by a custom key, sort three values in one pass, sort a linked list.

## Interview follow-ups

**What is a stable sort?**  
Equal items keep their original order. It matters when sorting by one field and then another.

**Merge sort or quicksort?**  
Merge sort is always O(n log n) but uses extra space. Quicksort works in place and is often fast, with a rare O(n^2) case.

**Can sorting beat n log n?**  
Yes, without comparing, for example by counting small whole numbers.

## Practice problems

Try each for 30 minutes before opening the approach. They get harder down the list.

### 1. [Merge Sorted Array](https://leetcode.com/problems/merge-sorted-array/) (Easy)

Merge two sorted arrays into the first, which has spare room at the end.

<details>
<summary>Approach</summary>

Fill from the back with the larger value, so nothing is overwritten.

**Cost:** O(n + m) time, O(1) space

</details>

### 2. [Sort Colors](https://leetcode.com/problems/sort-colors/) (Medium)

Sort an array holding only 0, 1 and 2, in one pass.

<details>
<summary>Approach</summary>

Three pointers: swap 0s to the front and 2s to the back. After swapping a 2, check the new value before moving on.

**Cost:** O(n) time, O(1) space

</details>

### 3. [Sort List](https://leetcode.com/problems/sort-list/) (Medium)

Sort a linked list in O(n log n).

<details>
<summary>Approach</summary>

Find the middle with fast and slow pointers, split, sort both halves, and merge.

**Cost:** O(n log n) time

</details>

### 4. [Largest Number](https://leetcode.com/problems/largest-number/) (Medium)

Join numbers to make the largest possible number.

<details>
<summary>Approach</summary>

Sort as text with a custom rule: a comes before b if a+b is larger than b+a. Handle all zeros.

**Cost:** O(n log n) comparisons

</details>

### 5. [Merge Intervals](https://leetcode.com/problems/merge-intervals/) (Medium)

Join all overlapping ranges.

<details>
<summary>Approach</summary>

Sort by start. If a range starts before the last one ends, stretch the end. Otherwise add it.

**Cost:** O(n log n) time

</details>

### 6. [Kth Largest Element in An Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) (Medium)

Find the kth largest value.

<details>
<summary>Approach</summary>

Keep a min-heap of size k. Quickselect is O(n) on average, using a random pivot.

**Cost:** O(n log k) with a heap

</details>

## Check yourself

- [ ] I can explain the picture without reading the text
- [ ] I wrote the optimised code from memory
- [ ] I can state its time and space cost, and why
- [ ] I solved at least three problems without help

[Previous](07-binary-search.md) | [All topics](README.md) | [Next](09-backtracking.md)
