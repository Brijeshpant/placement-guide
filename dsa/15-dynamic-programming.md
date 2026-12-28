# 15. Dynamic programming

[Previous](14-graphs.md) | [All topics](README.md) | [Next](16-greedy.md)

**In short:** Solve each smaller problem once, store it, and build up.

**Think of it like this.** Building stairs. Each new step rests on steps already finished.

## When to use it

Look for these clues:

- "How many ways", or a minimum or maximum
- The same smaller question keeps returning
- Greedy gives a wrong answer on a small example

## See it work

**Worked problem:** Fewest coins for an amount

![The best way to make 6 reuses the stored answer for 3](images/15-dynamic-programming.svg)

1. The coins are 1, 3 and 4, and the amount is 6.
2. Ask: what was the **last** coin?
3. If 4, add one coin to the best for 2, giving 3 coins.
4. If 3, add one coin to the best for 3, giving **2 coins**.
5. If 1, add one coin to the best for 5, giving 3 coins. Take the smallest.

## Why it works

Plain recursion solves the same small amounts many times. Storing each answer means each amount is solved once. Greedy fails here: it picks 4 + 1 + 1.

## From brute force to optimised

| Step | Approach |
| --- | --- |
| Brute force | Plain recursion solves the same amounts again and again: exponential. |
| Optimised | Fill a table from small to large: O(amount x coins). |
| Keep in mind | Cost = number of states x work per state. Often you can keep only the last row. |

```python
def coin_change_brute(coins, amount):             # exponential
    if amount == 0:
        return 0
    options = [coin_change_brute(coins, amount - c) for c in coins if c <= amount]
    options = [o for o in options if o >= 0]
    return min(options) + 1 if options else -1

def coin_change(coins, amount):                   # O(amount * coins)
    best = [0] + [float("inf")] * amount
    for total in range(1, amount + 1):
        for c in coins:
            if c <= total:
                best[total] = min(best[total], best[total - c] + 1)
    return best[amount] if best[amount] != float("inf") else -1
```

<details>
<summary>Java version</summary>

```java
// Dynamic programming: coin change, O(amount * coins)
static int coinChange(int[] coins, int amount) {
    int[] best = new int[amount + 1];
    Arrays.fill(best, amount + 1);
    best[0] = 0;
    for (int total = 1; total <= amount; total++)
        for (int c : coins) if (c <= total) best[total] = Math.min(best[total], best[total - c] + 1);
    return best[amount] > amount ? -1 : best[amount];
}
```

</details>

Tested in [`code/dsa_solutions.py`](../code/dsa_solutions.py) and [`code/DsaSolutions.java`](../code/DsaSolutions.java).

## Common mistakes

Coding before defining the state in one sentence. Wrong starting values.

## Variations to expect

Count the ways, print the actual choice, limited supply of each item.

## Interview follow-ups

**What are the steps?**  
Define the state in one sentence, find how it depends on smaller states, set the starting values, choose the order.

**Top-down or bottom-up?**  
Top-down is recursion with a memory, and is easier to write. Bottom-up avoids deep recursion and makes saving space easier.

**How do you recover the choices?**  
Store which option won at each state, then walk back.

## Practice problems

Try each for 30 minutes before opening the approach. They get harder down the list.

### 1. [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) (Easy)

Count the ways to climb n steps, taking 1 or 2 at a time.

<details>
<summary>Approach</summary>

The last move came from step n-1 or n-2, so ways(n) = ways(n-1) + ways(n-2).

**Cost:** O(n) time, O(1) space

</details>

### 2. [House Robber](https://leetcode.com/problems/house-robber/) (Medium)

Take the most money without taking from two neighbours.

<details>
<summary>Approach</summary>

For each house: skip it (keep the best so far) or take it (its money + the best from two back).

**Cost:** O(n) time, O(1) space

</details>

### 3. [Coin Change](https://leetcode.com/problems/coin-change/) (Medium)

Make an amount with the fewest coins.

<details>
<summary>Approach</summary>

best[a] = 1 + the smallest best[a - coin]. Start with best[0] = 0 and the rest impossible.

**Cost:** O(amount x coins) time

</details>

### 4. [Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/) (Medium)

Find the longest rising sequence, not necessarily side by side.

<details>
<summary>Approach</summary>

best[i] = 1 + the best among earlier smaller values. A faster way keeps the smallest ending for each length and uses binary search.

**Cost:** O(n^2), or O(n log n)

</details>

### 5. [Unique Paths](https://leetcode.com/problems/unique-paths/) (Medium)

Count paths across a grid, moving only right or down.

<details>
<summary>Approach</summary>

Each cell is reached from above or from the left, so add those two counts.

**Cost:** O(rows x columns) time

</details>

### 6. [Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/) (Medium)

Find the longest sequence of letters shared by two strings, in order.

<details>
<summary>Approach</summary>

If the letters match, use the diagonal + 1. Otherwise take the better of dropping one letter from either string.

**Cost:** O(n x m) time

</details>

### 7. [Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/) (Medium)

Split numbers into two groups with equal sums.

<details>
<summary>Approach</summary>

The total must be even. Ask which sums up to half are reachable. Loop sums downwards, so each number is used once.

**Cost:** O(n x sum) time

</details>

### 8. [Edit Distance](https://leetcode.com/problems/edit-distance/) (Medium)

Find the fewest inserts, deletes and replacements to change one word into another.

<details>
<summary>Approach</summary>

If letters match, copy the diagonal. Otherwise take 1 + the smallest of the three neighbours.

**Cost:** O(n x m) time

</details>

## Check yourself

- [ ] I can explain the picture without reading the text
- [ ] I wrote the optimised code from memory
- [ ] I can state its time and space cost, and why
- [ ] I solved at least three problems without help

[Previous](14-graphs.md) | [All topics](README.md) | [Next](16-greedy.md)
