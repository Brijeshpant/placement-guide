# 2. Arrays and strings

[Previous](01-complexity.md) | [All topics](README.md) | [Next](03-hashing.md)

**In short:** Data stored in order, with O(1) access by index. Most problems are about avoiding a second pass or extra memory.

**Think of it like this.** A row of numbered lockers. You can open any locker directly, but inserting one in the middle means shifting all the others.

## When to use it

Look for these clues:

- Position or order matters
- You are told to work in place
- Each answer depends on what is to the left and right

## See it work

**Worked problem:** Product of array except self

![Each answer = product on the left x product on the right](images/02-arrays-and-strings.svg)

1. Start with `[2, 3, 4, 5]`.
2. From the left, record the product of everything **before** each position: 1, 2, 6, 24.
3. From the right, record the product of everything **after** each position: 60, 20, 5, 1.
4. Multiply the two rows: 60, 40, 30, 24.

## Why it works

The brute force multiplies nearly the same numbers again for each position. Running products carry that work forward, so each number is used only twice.

## From brute force to optimised

| Step | Approach |
| --- | --- |
| Brute force | For each position, multiply everything else: O(n^2). |
| Optimised | One pass for the product on the left, one for the right: O(n) time, O(1) extra space. |
| Keep in mind | In-place work saves space but destroys the input. Ask whether that is allowed. |

```python
def product_except_self_brute(nums):              # O(n^2)
    out = []
    for i in range(len(nums)):
        p = 1
        for j, n in enumerate(nums):
            if i != j:
                p *= n
        out.append(p)
    return out

def product_except_self(nums):                    # O(n), no division
    out = [1] * len(nums)
    left = 1
    for i, n in enumerate(nums):
        out[i] = left
        left *= n
    right = 1
    for i in range(len(nums) - 1, -1, -1):
        out[i] *= right
        right *= nums[i]
    return out
```

<details>
<summary>Java version</summary>

```java
// Arrays: product except self, O(n)
static int[] productExceptSelf(int[] a) {
    int[] out = new int[a.length];
    int left = 1, right = 1;
    for (int i = 0; i < a.length; i++) { out[i] = left; left *= a[i]; }
    for (int i = a.length - 1; i >= 0; i--) { out[i] *= right; right *= a[i]; }
    return out;
}
```

</details>

Tested in [`code/dsa_solutions.py`](../code/dsa_solutions.py) and [`code/DsaSolutions.java`](../code/DsaSolutions.java).

## Common mistakes

Off-by-one errors, changing a list while looping over it, forgetting empty input.

## Variations to expect

Rotate an array, spiral matrix, do it without division, do it in place.

## Interview follow-ups

**What if there is a zero?**  
This method still works, because it never divides.

**How do you save space?**  
Store the left products in the answer, and keep the right product in one variable.

**Why is joining strings in a loop slow?**  
Strings cannot change, so each join may copy everything so far. Collect parts and join once.

## Practice problems

Try each for 30 minutes before opening the approach. They get harder down the list.

### 1. [Plus One](https://leetcode.com/problems/plus-one/) (Easy)

A number is stored as a list of digits. Add one.

<details>
<summary>Approach</summary>

Go from the right. A 9 becomes 0 and carries on. Any other digit goes up by one and you stop. If all were 9, put a 1 in front.

**Cost:** O(n) time

</details>

### 2. [Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix/) (Easy)

Find the starting letters shared by every word.

<details>
<summary>Approach</summary>

Compare letter by letter down the first word, and stop at the first difference or the end of any word.

**Cost:** O(total letters) time

</details>

### 3. [Rotate Array](https://leetcode.com/problems/rotate-array/) (Medium)

Move every item k places to the right, wrapping around.

<details>
<summary>Approach</summary>

Set k to k mod n. Reverse the whole array, then the first k items, then the rest.

**Cost:** O(n) time, O(1) space

</details>

### 4. [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) (Medium)

For each position, give the product of all the other values, without division.

<details>
<summary>Approach</summary>

Store the product of everything to the left. Then walk from the right, multiplying in a running product of everything to the right.

**Cost:** O(n) time, O(1) extra space

</details>

### 5. [Spiral Matrix](https://leetcode.com/problems/spiral-matrix/) (Medium)

List the values of a grid in spiral order.

<details>
<summary>Approach</summary>

Keep four edges. Walk one side, move that edge inwards, and check that the edges have not crossed.

**Cost:** O(rows x columns) time

</details>

### 6. [Rotate Image](https://leetcode.com/problems/rotate-image/) (Medium)

Turn a square grid 90 degrees clockwise, in place.

<details>
<summary>Approach</summary>

Swap across the diagonal, then reverse each row.

**Cost:** O(n^2) time, O(1) space

</details>

### 7. [Set Matrix Zeroes](https://leetcode.com/problems/set-matrix-zeroes/) (Medium)

If a cell is 0, clear its whole row and column.

<details>
<summary>Approach</summary>

Use the first row and first column as markers. Remember separately whether those two contained a zero, and clear them last.

**Cost:** O(rows x columns) time, O(1) space

</details>

## Check yourself

- [ ] I can explain the picture without reading the text
- [ ] I wrote the optimised code from memory
- [ ] I can state its time and space cost, and why
- [ ] I solved at least three problems without help

[Previous](01-complexity.md) | [All topics](README.md) | [Next](03-hashing.md)
