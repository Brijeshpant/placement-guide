# 10. Linked lists

[Previous](09-backtracking.md) | [All topics](README.md) | [Next](11-stacks-and-queues.md)

**In short:** Nodes joined by links. Inserting is cheap, but reaching a position takes O(n).

**Think of it like this.** A treasure hunt. Each clue tells you only where the next one is.

## When to use it

Look for these clues:

- The input is a chain of nodes
- You need the middle, a cycle, or the nth from the end
- You reorder links instead of values

## See it work

**Worked problem:** Reverse a linked list

![Turn one link at a time, and never lose the rest](images/10-linked-lists.svg)

1. Three names are needed: previous, current and next.
2. Save the next node, so the rest of the list is not lost.
3. Point the current node back at the previous one.
4. Move all three forward. At the end, previous is the new head.

## Why it works

Reversing needs no copying, because only the links change. Each node is visited once.

## From brute force to optimised

| Step | Approach |
| --- | --- |
| Brute force | Copy the values to an array and rebuild the list: O(n) space. |
| Optimised | Turn the links around while walking: O(n) time, O(1) space. |
| Keep in mind | A dummy first node removes most special cases. |

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val, self.next = val, next

def build_list(values):
    dummy = tail = ListNode()
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next

def to_values(node):
    out = []
    while node:
        out.append(node.val)
        node = node.next
    return out

def reverse_list(head):                           # O(n) time, O(1) space
    prev = None
    while head:
        head.next, prev, head = prev, head, head.next
    return prev
```

<details>
<summary>Java version</summary>

```java
// Linked list: reverse, O(n)
static class ListNode { int val; ListNode next; ListNode(int v, ListNode n) { val = v; next = n; } }
static ListNode reverse(ListNode head) {
    ListNode prev = null;
    while (head != null) {
        ListNode next = head.next;
        head.next = prev;
        prev = head;
        head = next;
    }
    return prev;
}
```

</details>

Tested in [`code/dsa_solutions.py`](../code/dsa_solutions.py) and [`code/DsaSolutions.java`](../code/DsaSolutions.java).

## Common mistakes

Losing the rest of the list by overwriting `next` too early.

## Variations to expect

Reverse part of the list, reverse in groups of K, do it recursively.

## Interview follow-ups

**Why use a dummy first node?**  
It removes special cases when the first node may change.

**Array or linked list?**  
Arrays give direct access and are usually faster in practice. Lists insert cheaply once you are at the right place.

**How do you find where a cycle starts?**  
After the two pointers meet, move one to the head. Step both by one, and they meet at the start of the cycle.

## Practice problems

Try each for 30 minutes before opening the approach. They get harder down the list.

### 1. [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) (Easy)

Reverse a linked list.

<details>
<summary>Approach</summary>

Save the next node, point the current one backwards, then move on.

**Cost:** O(n) time, O(1) space

</details>

### 2. [Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) (Easy)

Merge two sorted lists into one.

<details>
<summary>Approach</summary>

Use a dummy first node. Attach the smaller front node each time, then attach what is left.

**Cost:** O(n + m) time, O(1) space

</details>

### 3. [Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/) (Easy)

Say whether a list loops back on itself.

<details>
<summary>Approach</summary>

Move one pointer by one and another by two. They meet only if there is a loop.

**Cost:** O(n) time, O(1) space

</details>

### 4. [Remove Nth Node from End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) (Medium)

Remove the nth node from the end in one pass.

<details>
<summary>Approach</summary>

Start at a dummy node. Move one pointer n+1 steps ahead, then move both. The slow one stops just before the target.

**Cost:** O(n) time, O(1) space

</details>

### 5. [Reorder List](https://leetcode.com/problems/reorder-list/) (Medium)

Reorder as first, last, second, second last, and so on.

<details>
<summary>Approach</summary>

Find the middle, reverse the second half, then weave the halves together.

**Cost:** O(n) time, O(1) space

</details>

### 6. [Copy List with Random Pointer](https://leetcode.com/problems/copy-list-with-random-pointer/) (Medium)

Copy a list whose nodes also point to random nodes.

<details>
<summary>Approach</summary>

First pass: make a map from each old node to a new one. Second pass: connect both links using the map.

**Cost:** O(n) time, O(n) space

</details>

### 7. [Merge K Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) (Hard)

Merge k sorted lists.

<details>
<summary>Approach</summary>

Keep the front node of each list in a min-heap. Or merge lists in pairs until one is left.

**Cost:** O(n log k) time

</details>

## Check yourself

- [ ] I can explain the picture without reading the text
- [ ] I wrote the optimised code from memory
- [ ] I can state its time and space cost, and why
- [ ] I solved at least three problems without help

[Previous](09-backtracking.md) | [All topics](README.md) | [Next](11-stacks-and-queues.md)
