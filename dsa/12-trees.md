# 12. Trees and binary search trees

[Previous](11-stacks-and-queues.md) | [All topics](README.md) | [Next](13-heaps.md)

**In short:** Each node leads smaller trees. In a BST, everything left is smaller and everything right is larger.

**Think of it like this.** A family tree. To count generations, ask each child for their count, take the larger, and add one.

## When to use it

Look for these clues:

- The input is a tree
- A node's answer depends on its children
- Levels, or the nearest node

## See it work

**Worked problem:** Check that a tree is a search tree

![7 is fine for its parent, but breaks the rule of the root](images/12-trees.svg)

1. The root 8 allows any value.
2. Going left from 8 means values must be below 8. Going right means above 8.
3. Node 7 is left of 10, which looks fine on its own.
4. But it sits in the right side of 8, so it must be above 8. The tree is **not** valid.

## Why it works

A node must obey every ancestor, not only its parent. Passing the allowed range down carries all those rules in two numbers.

## From brute force to optimised

| Step | Approach |
| --- | --- |
| Brute force | List all values in order and check they increase: O(n) extra space. |
| Optimised | Pass a lower and upper limit down the tree: O(n) time, O(height) space. |
| Keep in mind | A balanced tree has height log n. A lopsided one has height n. |

```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def is_bst_inorder(root):                         # O(n) time, O(n) extra list
    out = []
    def walk(node):
        if node:
            walk(node.left); out.append(node.val); walk(node.right)
    walk(root)
    return all(a < b for a, b in zip(out, out[1:]))

def is_bst(node, low=float("-inf"), high=float("inf")):   # O(n), O(height)
    if not node:
        return True
    return (low < node.val < high
            and is_bst(node.left, low, node.val)
            and is_bst(node.right, node.val, high))
```

<details>
<summary>Java version</summary>

```java
// Trees: validate BST, O(n)
static class TreeNode { int val; TreeNode left, right; TreeNode(int v, TreeNode l, TreeNode r) { val = v; left = l; right = r; } }
static boolean isBst(TreeNode n, long low, long high) {
    return n == null || (low < n.val && n.val < high
            && isBst(n.left, low, n.val) && isBst(n.right, n.val, high));
}
```

</details>

Tested in [`code/dsa_solutions.py`](../code/dsa_solutions.py) and [`code/DsaSolutions.java`](../code/DsaSolutions.java).

## Common mistakes

Checking only parent against child in a BST. Missing the empty-node case.

## Variations to expect

Iterative traversal, build a tree from two traversals, lowest common ancestor.

## Interview follow-ups

**Which visiting order gives sorted values?**  
In-order: left, node, right.

**Why keep trees balanced?**  
So the height stays near log n. A lopsided tree is as slow as a list.

**DFS or BFS?**  
DFS for answers built from children. BFS for levels or the shortest path. Their memory use depends on the tree's shape.

## Practice problems

Try each for 30 minutes before opening the approach. They get harder down the list.

### 1. [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) (Easy)

Find the number of levels in a tree.

<details>
<summary>Approach</summary>

One plus the larger depth of the two children. An empty tree has depth 0.

**Cost:** O(n) time

</details>

### 2. [Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/) (Easy)

Mirror a tree.

<details>
<summary>Approach</summary>

Swap the two children, then do the same inside each.

**Cost:** O(n) time

</details>

### 3. [Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/) (Easy)

Find the longest path between any two nodes, counted in links.

<details>
<summary>Approach</summary>

At each node, left depth + right depth is a candidate. Return the depth to the parent, and track the best separately.

**Cost:** O(n) time

</details>

### 4. [Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) (Medium)

List values level by level.

<details>
<summary>Approach</summary>

BFS. Fix the size of the queue before each level, and process exactly that many.

**Cost:** O(n) time

</details>

### 5. [Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/) (Medium)

Check that a tree follows the search-tree rule.

<details>
<summary>Approach</summary>

Pass down the allowed range. Going left lowers the upper limit. Going right raises the lower limit.

**Cost:** O(n) time

</details>

### 6. [Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/) (Medium)

Find the lowest node that has both given nodes under it.

<details>
<summary>Approach</summary>

Return a node if it is one of the two. If both sides return something, the current node is the answer.

**Cost:** O(n) time

</details>

### 7. [Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) (Medium)

Find the kth smallest value in a search tree.

<details>
<summary>Approach</summary>

Visiting left, node, right gives sorted order. Stop at the kth.

**Cost:** O(height + k) time

</details>

### 8. [Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) (Hard)

Find the largest sum along any path.

<details>
<summary>Approach</summary>

At each node, ignore negative child sums. The candidate is node + left + right. Return node + the better side.

**Cost:** O(n) time

</details>

## Check yourself

- [ ] I can explain the picture without reading the text
- [ ] I wrote the optimised code from memory
- [ ] I can state its time and space cost, and why
- [ ] I solved at least three problems without help

[Previous](11-stacks-and-queues.md) | [All topics](README.md) | [Next](13-heaps.md)
