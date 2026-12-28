# 13. Heaps and priority queues

[Previous](12-trees.md) | [All topics](README.md) | [Next](14-graphs.md)

**In short:** The smallest (or largest) item is always on top.

**Think of it like this.** A contest with only K winners' chairs. Each new person challenges whoever has the lowest score.

## When to use it

Look for these clues:

- "Top K", "Kth" or "closest K"
- Repeatedly taking the smallest or largest
- Merging several sorted sources

## See it work

**Worked problem:** Kth largest value

![The heap keeps the best 2 and drops the smallest](images/13-heaps.svg)

1. Keep the 2 largest of `[5, 1, 8, 3]`.
2. 5 and 1 fill the heap.
3. 8 arrives. Now there are three, so drop the smallest, 1.
4. 3 arrives and is the smallest, so it leaves at once. The heap holds 5 and 8.

## Why it works

To keep the largest items, you must quickly find the weakest one you hold. That is why the K **largest** need a **min**-heap.

## From brute force to optimised

| Step | Approach |
| --- | --- |
| Brute force | Sort everything: O(n log n). |
| Optimised | Keep a heap of only K items: O(n log k) time, O(k) space. |
| Keep in mind | Push and pop cost O(log n). Reading the top is O(1). Building from a list is O(n). |

```python
import heapq

def kth_largest_sort(nums, k):                    # O(n log n)
    return sorted(nums, reverse=True)[k - 1]

def kth_largest(nums, k):                         # O(n log k)
    heap = []
    for n in nums:
        heapq.heappush(heap, n)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]
```

<details>
<summary>Java version</summary>

```java
// Heap: kth largest, O(n log k)
static int kthLargest(int[] a, int k) {
    PriorityQueue<Integer> heap = new PriorityQueue<>();
    for (int n : a) { heap.add(n); if (heap.size() > k) heap.poll(); }
    return heap.peek();
}
```

</details>

Tested in [`code/dsa_solutions.py`](../code/dsa_solutions.py) and [`code/DsaSolutions.java`](../code/DsaSolutions.java).

## Common mistakes

Expecting the whole heap to be sorted. Forgetting that Python only has a min-heap.

## Variations to expect

K closest, K most frequent, median of a stream.

## Interview follow-ups

**Is a heap sorted?**  
No. Only the top is guaranteed. Each parent is no larger than its children.

**How is it stored?**  
In an array. The children of index i are at 2i + 1 and 2i + 2.

**Why not just sort?**  
Sorting is fine for small data. A heap wins when K is small or data keeps arriving.

## Practice problems

Try each for 30 minutes before opening the approach. They get harder down the list.

### 1. [Last Stone Weight](https://leetcode.com/problems/last-stone-weight/) (Easy)

Smash the two heaviest stones repeatedly. Find what is left.

<details>
<summary>Approach</summary>

Use a max-heap (negative values in Python). Push back the difference if it is not zero.

**Cost:** O(n log n) time

</details>

### 2. [Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/) (Easy)

Report the kth largest value after each new number.

<details>
<summary>Approach</summary>

Keep a min-heap of the k largest. Its top is the answer.

**Cost:** O(log k) per number

</details>

### 3. [K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/) (Medium)

Find the k points nearest to the centre.

<details>
<summary>Approach</summary>

Keep a max-heap of size k by squared distance. No square root is needed.

**Cost:** O(n log k) time

</details>

### 4. [Task Scheduler](https://leetcode.com/problems/task-scheduler/) (Medium)

Run tasks with a waiting gap between equal tasks, in the least time.

<details>
<summary>Approach</summary>

The most common task sets the frame: (count - 1) x (gap + 1) + number of tasks tied for most common. The answer is at least the number of tasks.

**Cost:** O(n) time

</details>

### 5. [Top K Frequent Words](https://leetcode.com/problems/top-k-frequent-words/) (Medium)

Find the k most common words. Ties go in alphabetical order.

<details>
<summary>Approach</summary>

Count, then sort by (-count, word), or use a heap with that order.

**Cost:** O(n log n) or O(n log k) time

</details>

### 6. [Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/) (Hard)

Give the median at any time as numbers arrive.

<details>
<summary>Approach</summary>

Keep the lower half in a max-heap and the upper half in a min-heap, with sizes differing by at most one.

**Cost:** O(log n) to add, O(1) to read

</details>

## Check yourself

- [ ] I can explain the picture without reading the text
- [ ] I wrote the optimised code from memory
- [ ] I can state its time and space cost, and why
- [ ] I solved at least three problems without help

[Previous](12-trees.md) | [All topics](README.md) | [Next](14-graphs.md)
