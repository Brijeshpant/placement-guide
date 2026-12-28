# 18. Bit manipulation

[Previous](17-tries.md) | [All topics](README.md)

**In short:** Work directly on binary digits. XOR of a number with itself is 0.

**Think of it like this.** Light switches. Flipping the same switch twice leaves it as it was.

## When to use it

Look for these clues:

- Pairs that cancel
- Small sets stored as one number
- The problem forbids extra space or normal arithmetic

## See it work

**Worked problem:** The number without a pair

![Pairs cancel, and the single number remains](images/18-bit-manipulation.svg)

1. XOR gives 1 where bits differ, and 0 where they match.
2. So `x ^ x` is 0, and `x ^ 0` is x.
3. The order does not matter, so 4, 1, 2, 1, 2 becomes (1 ^ 1) ^ (2 ^ 2) ^ 4.
4. The pairs vanish and leave 4.

## Why it works

Each column of bits is independent. A value that appears twice flips its bits twice, which changes nothing. Only the single value's bits remain.

## From brute force to optimised

| Step | Approach |
| --- | --- |
| Brute force | Count each number in a map: O(n) space. |
| Optimised | XOR everything together: O(n) time, O(1) space. |
| Keep in mind | Bit operations are O(1) on fixed-size integers. |

```python
from collections import Counter

def single_number_count(nums):                    # O(n) time, O(n) space
    return next(n for n, c in Counter(nums).items() if c == 1)

def single_number(nums):                          # O(n) time, O(1) space
    x = 0
    for n in nums:
        x ^= n                                    # pairs cancel out
    return x
```

<details>
<summary>Java version</summary>

```java
// Bits: single number, O(n) time, O(1) space
static int singleNumber(int[] a) { int x = 0; for (int n : a) x ^= n; return x; }
```

</details>

Tested in [`code/dsa_solutions.py`](../code/dsa_solutions.py) and [`code/DsaSolutions.java`](../code/DsaSolutions.java).

## Common mistakes

Operator precedence: write `(x & 1) == 0`. Python integers have no fixed size.

## Variations to expect

Every other number appears three times, two single numbers.

## Interview follow-ups

**How do you check for a power of two?**  
n > 0 and (n & (n - 1)) == 0. A power of two has a single 1.

**What do shifts do?**  
x << 1 doubles x. x >> 1 halves it, rounding down.

**How do you store a set in a number?**  
Bit i is 1 if item i is present. Add with | and test with &.

## Practice problems

Try each for 30 minutes before opening the approach. They get harder down the list.

### 1. [Single Number](https://leetcode.com/problems/single-number/) (Easy)

Every value appears twice except one. Find it.

<details>
<summary>Approach</summary>

XOR all values. Pairs cancel, leaving the single one.

**Cost:** O(n) time, O(1) space

</details>

### 2. [Number of 1 Bits](https://leetcode.com/problems/number-of-1-bits/) (Easy)

Count the 1s in a number's binary form.

<details>
<summary>Approach</summary>

n & (n - 1) removes the lowest 1. Count how many times until zero.

**Cost:** O(number of 1s) time

</details>

### 3. [Counting Bits](https://leetcode.com/problems/counting-bits/) (Easy)

Count the 1s for every number from 0 to n.

<details>
<summary>Approach</summary>

Reuse earlier answers: bits(i) = bits(i // 2) + (i % 2).

**Cost:** O(n) time

</details>

### 4. [Reverse Bits](https://leetcode.com/problems/reverse-bits/) (Easy)

Reverse the 32 bits of a number.

<details>
<summary>Approach</summary>

Repeat 32 times: shift the result left, add the last bit of n, shift n right.

**Cost:** O(1) time

</details>

### 5. [Missing Number](https://leetcode.com/problems/missing-number/) (Easy)

An array holds n different numbers from 0 to n. Find the one that is missing.

<details>
<summary>Approach</summary>

The full sum is n(n+1)/2. Subtract the actual sum. Or XOR every index and value, so that everything except the missing number cancels.

**Cost:** O(n) time, O(1) space

</details>

### 6. [Single Number II](https://leetcode.com/problems/single-number-ii/) (Medium)

Every value appears three times except one. Find it.

<details>
<summary>Approach</summary>

For each bit position, count the 1s and take the remainder by 3. What is left belongs to the answer. Handle the sign bit with care.

**Cost:** O(n) time, O(1) space

</details>

### 7. [Sum of Two Integers](https://leetcode.com/problems/sum-of-two-integers/) (Medium)

Add two numbers without plus or minus.

<details>
<summary>Approach</summary>

XOR adds without carrying. AND shifted left gives the carry. Repeat until there is no carry. In Python, limit to 32 bits.

**Cost:** O(1) time

</details>

## Check yourself

- [ ] I can explain the picture without reading the text
- [ ] I wrote the optimised code from memory
- [ ] I can state its time and space cost, and why
- [ ] I solved at least three problems without help

[Previous](17-tries.md) | [All topics](README.md)
