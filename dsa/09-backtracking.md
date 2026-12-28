# 9. Recursion and backtracking

[Previous](08-sorting.md) | [All topics](README.md) | [Next](10-linked-lists.md)

**In short:** Make a choice, explore it, undo it, then try the next choice.

**Think of it like this.** Exploring a maze. At a dead end, walk back to the last junction and take a different turn.

## When to use it

Look for these clues:

- "All" combinations, orders or arrangements
- Small input limits, often under 20
- Choices made step by step, with rules

## See it work

**Worked problem:** List every subset

![Go deep, save every path, then step back](images/09-backtracking.svg)

1. Start with nothing. Save it.
2. Add 1, then 2, then 3, saving each time.
3. Step back to `[1]`, then add 3 to get `[1, 3]`.
4. Continue from 2, then from 3. All 8 subsets are found.

## Why it works

Each box is one state of the path. Going down adds a choice, and coming back removes it. Because the path is restored, every branch starts correctly.

## From brute force to optimised

| Step | Approach |
| --- | --- |
| Brute force | Generate everything, then filter out invalid results. |
| Optimised | Reject a bad path as soon as it breaks a rule. This is called pruning. |
| Keep in mind | Usually exponential: 2^n subsets, n! permutations. Space is the recursion depth. |

```python
def subsets_bitmask(nums):
    return [[nums[i] for i in range(len(nums)) if mask >> i & 1]
            for mask in range(1 << len(nums))]

def subsets(nums):                                # O(n * 2^n)
    result, path = [], []
    def explore(start):
        result.append(path[:])
        for i in range(start, len(nums)):
            path.append(nums[i])                  # choose
            explore(i + 1)                        # explore
            path.pop()                            # undo
    explore(0)
    return result
```

<details>
<summary>Java version</summary>

```java
// Backtracking: subsets, O(n * 2^n)
static List<List<Integer>> subsets(int[] a) {
    List<List<Integer>> result = new ArrayList<>();
    explore(a, 0, new ArrayList<>(), result);
    return result;
}
private static void explore(int[] a, int start, List<Integer> path, List<List<Integer>> result) {
    result.add(new ArrayList<>(path));
    for (int i = start; i < a.length; i++) {
        path.add(a[i]);
        explore(a, i + 1, path, result);
        path.remove(path.size() - 1);
    }
}
```

</details>

Tested in [`code/dsa_solutions.py`](../code/dsa_solutions.py) and [`code/DsaSolutions.java`](../code/DsaSolutions.java).

## Common mistakes

Saving the path itself instead of a copy. Forgetting to undo.

## Variations to expect

Input with duplicates, items can be reused, count instead of list.

## Interview follow-ups

**Why save a copy of the path?**  
The path keeps changing. Without a copy, every saved answer points to the same list.

**How do you handle repeated input values?**  
Sort, and at each level skip a value equal to the one just tried.

**Backtracking or DP?**  
Backtracking lists the answers. DP counts them or finds the best when smaller questions repeat.

## Practice problems

Try each for 30 minutes before opening the approach. They get harder down the list.

### 1. [Subsets](https://leetcode.com/problems/subsets/) (Medium)

List every subset of different numbers.

<details>
<summary>Approach</summary>

Every node of the choice tree is an answer. Save a copy, then add each later number, explore and undo.

**Cost:** O(n x 2^n) time

</details>

### 2. [Permutations](https://leetcode.com/problems/permutations/) (Medium)

List every order of the numbers.

<details>
<summary>Approach</summary>

At each position, try every number not yet used. Mark it, explore, unmark it.

**Cost:** O(n x n!) time

</details>

### 3. [Combination Sum](https://leetcode.com/problems/combination-sum/) (Medium)

Find combinations that add to a target. Numbers may be reused.

<details>
<summary>Approach</summary>

Pass the same index again to reuse a number, and move forward to skip it. Sort first, so you can stop once the sum is too big.

**Cost:** Exponential

</details>

### 4. [Generate Parentheses](https://leetcode.com/problems/generate-parentheses/) (Medium)

List every valid arrangement of n bracket pairs.

<details>
<summary>Approach</summary>

Add an open bracket while some remain. Add a closing one only if fewer have been closed than opened.

**Cost:** Grows as the Catalan numbers

</details>

### 5. [Letter Combinations of a Phone Number](https://leetcode.com/problems/letter-combinations-of-a-phone-number/) (Medium)

List every word the phone digits could spell.

<details>
<summary>Approach</summary>

One level of recursion for each digit, trying each of its letters.

**Cost:** O(n x 4^n) time

</details>

### 6. [Word Search](https://leetcode.com/problems/word-search/) (Medium)

Say whether a word can be traced through touching cells of a grid.

<details>
<summary>Approach</summary>

Start from every cell. Mark the cell as used, explore four directions for the next letter, then restore it.

**Cost:** O(cells x 3^length) time

</details>

### 7. [N-Queens](https://leetcode.com/problems/n-queens/) (Hard)

Place n queens so that none attack each other.

<details>
<summary>Approach</summary>

Place one per row. Keep sets of used columns and both diagonals (row - col and row + col) for instant checks.

**Cost:** About O(n!) time

</details>

## Check yourself

- [ ] I can explain the picture without reading the text
- [ ] I wrote the optimised code from memory
- [ ] I can state its time and space cost, and why
- [ ] I solved at least three problems without help

[Previous](08-sorting.md) | [All topics](README.md) | [Next](10-linked-lists.md)
