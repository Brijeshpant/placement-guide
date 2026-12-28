# Data structures and algorithms

Eighteen topics, one page each. Every page has a plain explanation, a picture, tested Python and Java code, and practice problems with hidden approaches.

| # | Topic | Worked problem | Problems |
| --- | --- | --- | --- |
| 1 | [Time and space complexity](01-complexity.md) | Contains duplicate | 5 |
| 2 | [Arrays and strings](02-arrays-and-strings.md) | Product of array except self | 7 |
| 3 | [Hash maps and hash sets](03-hashing.md) | Two sum | 7 |
| 4 | [Two pointers](04-two-pointers.md) | Container with most water | 6 |
| 5 | [Sliding window](05-sliding-window.md) | Longest substring without repeats | 7 |
| 6 | [Prefix sums](06-prefix-sums.md) | Count subarrays that add to k | 6 |
| 7 | [Binary search](07-binary-search.md) | Slowest eating speed that finishes in time | 7 |
| 8 | [Sorting](08-sorting.md) | Merge sort | 6 |
| 9 | [Recursion and backtracking](09-backtracking.md) | List every subset | 7 |
| 10 | [Linked lists](10-linked-lists.md) | Reverse a linked list | 7 |
| 11 | [Stacks and queues](11-stacks-and-queues.md) | Days until a warmer temperature | 6 |
| 12 | [Trees and binary search trees](12-trees.md) | Check that a tree is a search tree | 8 |
| 13 | [Heaps and priority queues](13-heaps.md) | Kth largest value | 6 |
| 14 | [Graphs and graph traversal](14-graphs.md) | Can every course be finished? | 8 |
| 15 | [Dynamic programming](15-dynamic-programming.md) | Fewest coins for an amount | 8 |
| 16 | [Greedy algorithms](16-greedy.md) | Most meetings without overlap | 7 |
| 17 | [Tries](17-tries.md) | Prefix tree | 6 |
| 18 | [Bit manipulation](18-bit-manipulation.md) | The number without a pair | 7 |

**119 different problems** in all. A few appear under two topics.

## How to study a topic

1. Look at the picture first, and guess what is happening.
2. Read the explanation, then the code.
3. Close the page and write the code from memory.
4. Solve the problems in order. Open an approach only after 30 minutes.
5. Log each one in `my/dsa-problems.csv`. Redo any that needed help after 1 day, 1 week and 1 month.

## Targets

| Milestone | Topics | Problems solved | You should be able to |
| --- | --- | --- | --- |
| Day 30 | 1-6 | 32 | Solve a new easy problem in 20 minutes |
| Day 60 | 7, 8, 10, 11 | 64 | Name the pattern within 5 minutes of reading |
| Day 90 | 9, 12 | 96 | Solve a new medium problem in 35 minutes |
| Week 30 | 13-18, then revision | 220, counting repeats | Solve 2 mediums in 60 to 70 minutes, explaining aloud |

**Short of time?** Skip tries, bits and the hard problems first.

## What each kind of company expects

- **Mass-hiring IT services:** topics 1-5, 8, 10 and 11, mostly easy.
- **Higher-paid IT services tracks:** add 7, 9, 12, 14, 15 and 16.
- **Product companies:** all 18, with graphs and DP at medium level.

## Which pattern fits?

| Clue in the problem | Try |
| --- | --- |
| Sorted input | [Binary search](07-binary-search.md), [two pointers](04-two-pointers.md) |
| Longest or shortest continuous part | [Sliding window](05-sliding-window.md) |
| Subarray sum, with negatives | [Prefix sums](06-prefix-sums.md) |
| Counting or fast lookup | [Hashing](03-hashing.md) |
| Next greater or smaller item | [Stack](11-stacks-and-queues.md) |
| Top K items | [Heap](13-heaps.md) |
| Fewest steps, equal cost | [Graph BFS](14-graphs.md) |
| Order of tasks with dependencies | [Topological sort](14-graphs.md) |
| All combinations | [Backtracking](09-backtracking.md) |
| Number of ways, or best with repeated subproblems | [Dynamic programming](15-dynamic-programming.md) |
| Overlapping ranges | [Greedy](16-greedy.md), [sorting](08-sorting.md) |
| Prefixes or autocomplete | [Trie](17-tries.md) |

## What to say in a coding interview

1. Repeat the problem in your own words. Ask about limits, duplicates and empty input.
2. Give the brute force and its cost in one sentence.
3. Say what work is repeated, and name the pattern that removes it.
4. Code while explaining. Use clear names.
5. Walk through one example by hand, then an edge case.
6. State time and space, and offer one improvement.

If you are stuck, say what you have tried and where it fails. Silence costs more than a wrong idea.
