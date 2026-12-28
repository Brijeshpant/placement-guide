# 17. Tries

[Previous](16-greedy.md) | [All topics](README.md) | [Next](18-bit-manipulation.md)

**In short:** A tree of letters. Words with the same start share the same path.

**Think of it like this.** A phone's word suggestions. Each letter you type narrows the possible words.

## When to use it

Look for these clues:

- Prefix search or autocomplete
- Many words searched at once
- Finding words inside a letter grid

## See it work

**Worked problem:** Prefix tree

![Words with the same start share the same path](images/17-tries.svg)

1. Insert `app`, `apple` and `ape`.
2. All three share `a` and `p`, so those letters are stored once.
3. A ring marks where a word ends.
4. `appl` is a path but has no ring, so it is a prefix and not a word.

## Why it works

The cost depends on the length of the word, not on how many words are stored. Shared beginnings are stored and checked once.

## From brute force to optimised

| Step | Approach |
| --- | --- |
| Brute force | Compare the prefix with every word: O(words x length). |
| Optimised | Walk one node per letter: O(length), however many words there are. |
| Keep in mind | Memory is the price: up to one node per letter stored. |

```python
class Trie:                                       # O(word length) per call
    def __init__(self):
        self.root = {}
    def insert(self, word):
        node = self.root
        for ch in word:
            node = node.setdefault(ch, {})
        node["$"] = True
    def _find(self, text):
        node = self.root
        for ch in text:
            if ch not in node:
                return None
            node = node[ch]
        return node
    def search(self, word):
        node = self._find(word)
        return node is not None and "$" in node
    def starts_with(self, prefix):
        return self._find(prefix) is not None
```

<details>
<summary>Java version</summary>

```java
// Trie
static class Trie {
    private final Map<Character, Trie> next = new HashMap<>();
    private boolean end;
    void insert(String w) {
        Trie n = this;
        for (char c : w.toCharArray()) n = n.next.computeIfAbsent(c, x -> new Trie());
        n.end = true;
    }
    private Trie find(String t) {
        Trie n = this;
        for (char c : t.toCharArray()) { n = n.next.get(c); if (n == null) return null; }
        return n;
    }
    boolean search(String w) { Trie n = find(w); return n != null && n.end; }
    boolean startsWith(String p) { return find(p) != null; }
}
```

</details>

Tested in [`code/dsa_solutions.py`](../code/dsa_solutions.py) and [`code/DsaSolutions.java`](../code/DsaSolutions.java).

## Common mistakes

Forgetting the end-of-word mark, so "app" is found when only "apple" exists.

## Variations to expect

Wildcard search, count words with a prefix, delete a word.

## Interview follow-ups

**Trie or hash set?**  
A set is simpler for whole words. A trie wins for prefixes.

**How do you save memory?**  
Join chains with a single child into one node. This is called a radix tree.

**How would you rank suggestions?**  
Store a count at each word's end, and keep the top few at each node.

## Practice problems

Try each for 30 minutes before opening the approach. They get harder down the list.

### 1. [Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix/) (Easy)

Find the starting letters shared by every word.

<details>
<summary>Approach</summary>

Compare letter by letter down the first word, and stop at the first difference or the end of any word.

**Cost:** O(total letters) time

</details>

### 2. [Implement Trie Prefix Tree](https://leetcode.com/problems/implement-trie-prefix-tree/) (Medium)

Build a structure with insert, search and prefix search.

<details>
<summary>Approach</summary>

Each node has a map from letter to child and an end mark. Search needs the mark, prefix search does not.

**Cost:** O(length) per call

</details>

### 3. [Design Add and Search Words Data Structure](https://leetcode.com/problems/design-add-and-search-words-data-structure/) (Medium)

Search words where a dot matches any letter.

<details>
<summary>Approach</summary>

Use a trie. On a normal letter, follow it. On a dot, try every child.

**Cost:** O(length) without dots

</details>

### 4. [Replace Words](https://leetcode.com/problems/replace-words/) (Medium)

Replace each word with its shortest listed root.

<details>
<summary>Approach</summary>

Put the roots in a trie. Walk each word and stop at the first end mark.

**Cost:** O(total letters) time

</details>

### 5. [Search Suggestions System](https://leetcode.com/problems/search-suggestions-system/) (Medium)

After each typed letter, suggest up to three products in alphabetical order.

<details>
<summary>Approach</summary>

Sort the products and binary search each prefix, or store the first three at each trie node.

**Cost:** O(n log n) comparisons to sort

</details>

### 6. [Word Search II](https://leetcode.com/problems/word-search-ii/) (Hard)

Find all listed words in a letter grid.

<details>
<summary>Approach</summary>

Build a trie of the words. Search the grid and the trie together, so a dead prefix stops early. Remove words once found.

**Cost:** O(cells x 3^length) worst case

</details>

## Check yourself

- [ ] I can explain the picture without reading the text
- [ ] I wrote the optimised code from memory
- [ ] I can state its time and space cost, and why
- [ ] I solved at least three problems without help

[Previous](16-greedy.md) | [All topics](README.md) | [Next](18-bit-manipulation.md)
