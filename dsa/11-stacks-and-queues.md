# 11. Stacks and queues

[Previous](10-linked-lists.md) | [All topics](README.md) | [Next](12-trees.md)

**In short:** A stack gives back the newest item first. A queue gives back the oldest first.

**Think of it like this.** A stack is a pile of plates: last on, first off. A queue is a ticket line: first in, first served.

## When to use it

Look for these clues:

- Matching or nesting
- "Next greater" or "next smaller"
- Undo, or work that waits for a later event

## See it work

**Worked problem:** Days until a warmer temperature

![A warmer day answers everyone waiting](images/11-stacks-and-queues.svg)

1. Read 73. Nothing is waiting, so it waits.
2. Read 71. It is not warmer than 73, so it waits on top.
3. Read 75. It is warmer than 71 (1 day later) and then 73 (2 days later). Both leave with answers.

## Why it works

The waiting temperatures never rise from bottom to top. A new day only has to beat the top. If it cannot, it beats nothing below.

## From brute force to optimised

| Step | Approach |
| --- | --- |
| Brute force | For each day, scan forward for a warmer one: O(n^2). |
| Optimised | Keep days still waiting on a stack: O(n), as each is pushed and popped once. |
| Keep in mind | Space is O(n) in the worst case. |

```python
def daily_temperatures_brute(t):                  # O(n^2)
    return [next((j - i for j in range(i + 1, len(t)) if t[j] > t[i]), 0)
            for i in range(len(t))]

def daily_temperatures(t):                        # O(n)
    out, stack = [0] * len(t), []
    for i, temp in enumerate(t):
        while stack and t[stack[-1]] < temp:
            j = stack.pop()
            out[j] = i - j
        stack.append(i)
    return out
```

<details>
<summary>Java version</summary>

```java
// Stack: daily temperatures, O(n)
static int[] dailyTemperatures(int[] t) {
    int[] out = new int[t.length];
    Deque<Integer> stack = new ArrayDeque<>();
    for (int i = 0; i < t.length; i++) {
        while (!stack.isEmpty() && t[stack.peek()] < t[i]) { int j = stack.pop(); out[j] = i - j; }
        stack.push(i);
    }
    return out;
}
```

</details>

Tested in [`code/dsa_solutions.py`](../code/dsa_solutions.py) and [`code/DsaSolutions.java`](../code/DsaSolutions.java).

## Common mistakes

Popping an empty stack. Using `list.pop(0)` in Python, which is O(n). Use `deque`.

## Variations to expect

Next smaller item, circular array, build a queue from two stacks.

## Interview follow-ups

**What is this pattern called?**  
A monotonic stack, because its values stay in order.

**Which Python type should a queue use?**  
collections.deque. Removing from the front of a list is O(n).

**How does a program use a stack?**  
Each function call adds a frame, which is removed on return.

## Practice problems

Try each for 30 minutes before opening the approach. They get harder down the list.

### 1. [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) (Easy)

Say whether brackets are correctly matched.

<details>
<summary>Approach</summary>

Push opening brackets. Each closing one must match the top. The stack must be empty at the end.

**Cost:** O(n) time

</details>

### 2. [Implement Queue Using Stacks](https://leetcode.com/problems/implement-queue-using-stacks/) (Easy)

Build a queue from two stacks.

<details>
<summary>Approach</summary>

Push onto one. To remove, use the second, refilling it from the first only when it is empty.

**Cost:** O(1) average per call

</details>

### 3. [Min Stack](https://leetcode.com/problems/min-stack/) (Medium)

Build a stack that can also give its minimum in O(1).

<details>
<summary>Approach</summary>

Store the minimum so far beside each value.

**Cost:** O(1) per call

</details>

### 4. [Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) (Medium)

For each day, find how many days until a warmer one.

<details>
<summary>Approach</summary>

Keep a stack of days still waiting. A warmer day answers those at the top.

**Cost:** O(n) time, O(n) space

</details>

### 5. [Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) (Medium)

Work out an expression written with operators after the numbers.

<details>
<summary>Approach</summary>

Push numbers. On an operator, pop two, in the right order, and push the result. Division cuts towards zero.

**Cost:** O(n) time

</details>

### 6. [Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/) (Hard)

Find the largest rectangle inside a bar chart.

<details>
<summary>Approach</summary>

Keep a stack of bars with rising heights. When a lower bar arrives, pop: the popped bar's rectangle ends here and starts after the new top.

**Cost:** O(n) time, O(n) space

</details>

## Check yourself

- [ ] I can explain the picture without reading the text
- [ ] I wrote the optimised code from memory
- [ ] I can state its time and space cost, and why
- [ ] I solved at least three problems without help

[Previous](10-linked-lists.md) | [All topics](README.md) | [Next](12-trees.md)
