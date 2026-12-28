"""One worked problem per DSA topic: brute force first, then the optimised version.

Run:  python3 dsa_solutions.py
Every optimised answer is checked against the brute force on random inputs.
Study tip: cover the optimised version, write it yourself, then run the tests.
"""
import heapq
import random
from collections import Counter, defaultdict, deque
from itertools import combinations


# 1. Complexity: the same answer at three different costs ------------------
def has_duplicate_n2(nums):                       # O(n^2) time, O(1) space
    return any(nums[i] == nums[j]
               for i in range(len(nums)) for j in range(i + 1, len(nums)))

def has_duplicate_sort(nums):                     # O(n log n) time
    s = sorted(nums)
    return any(a == b for a, b in zip(s, s[1:]))

def has_duplicate_set(nums):                      # O(n) time, O(n) space
    return len(set(nums)) != len(nums)


# 2. Arrays: product of array except self -----------------------------------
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


# 3. Hash map: two sum ------------------------------------------------------
def two_sum_brute(nums, target):                  # O(n^2)
    for i, j in combinations(range(len(nums)), 2):
        if nums[i] + nums[j] == target:
            return True
    return False

def two_sum(nums, target):                        # O(n) time, O(n) space
    seen = {}
    for i, n in enumerate(nums):
        if target - n in seen:
            return [seen[target - n], i]
        seen[n] = i
    return []


# 4. Two pointers: container with most water --------------------------------
def max_area_brute(h):                            # O(n^2)
    return max((min(h[i], h[j]) * (j - i)
                for i, j in combinations(range(len(h)), 2)), default=0)

def max_area(h):                                  # O(n)
    left, right, best = 0, len(h) - 1, 0
    while left < right:
        best = max(best, min(h[left], h[right]) * (right - left))
        if h[left] < h[right]:                    # the shorter wall limits us
            left += 1
        else:
            right -= 1
    return best


# 5. Sliding window: longest substring without repeats ----------------------
def longest_unique_brute(s):                      # O(n^3)
    return max((j - i for i in range(len(s)) for j in range(i + 1, len(s) + 1)
                if len(set(s[i:j])) == j - i), default=0)

def longest_unique(s):                            # O(n)
    window, left, best = set(), 0, 0
    for right, ch in enumerate(s):
        while ch in window:
            window.remove(s[left])
            left += 1
        window.add(ch)
        best = max(best, right - left + 1)
    return best


# 6. Prefix sums: subarrays that add to k -----------------------------------
def subarray_sum_brute(nums, k):                  # O(n^2)
    count = 0
    for i in range(len(nums)):
        total = 0
        for j in range(i, len(nums)):
            total += nums[j]
            count += total == k
    return count

def subarray_sum(nums, k):                        # O(n), works with negatives
    seen = defaultdict(int, {0: 1})
    total = count = 0
    for n in nums:
        total += n
        count += seen[total - k]
        seen[total] += 1
    return count


# 7. Binary search on the answer: Koko eating bananas -----------------------
def _hours(piles, speed):
    return sum((p + speed - 1) // speed for p in piles)

def min_speed_brute(piles, h):                    # O(n * max pile)
    speed = 1
    while _hours(piles, speed) > h:
        speed += 1
    return speed

def min_speed(piles, h):                          # O(n log max pile); needs h >= len(piles)
    low, high = 1, max(piles)
    while low < high:
        mid = (low + high) // 2
        if _hours(piles, mid) <= h:
            high = mid
        else:
            low = mid + 1
    return low


# 8. Sorting: merge sort ----------------------------------------------------
def merge_sort(nums):                             # O(n log n) time, O(n) space
    if len(nums) <= 1:
        return nums[:]
    mid = len(nums) // 2
    a, b = merge_sort(nums[:mid]), merge_sort(nums[mid:])
    out, i, j = [], 0, 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:                          # <= keeps the sort stable
            out.append(a[i]); i += 1
        else:
            out.append(b[j]); j += 1
    return out + a[i:] + b[j:]


# 9. Backtracking: subsets --------------------------------------------------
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


# 10. Linked list: reverse --------------------------------------------------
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


# 11. Stack: daily temperatures ---------------------------------------------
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


# 12. Trees: validate a binary search tree ----------------------------------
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


# 13. Heap: kth largest -----------------------------------------------------
def kth_largest_sort(nums, k):                    # O(n log n)
    return sorted(nums, reverse=True)[k - 1]

def kth_largest(nums, k):                         # O(n log k)
    heap = []
    for n in nums:
        heapq.heappush(heap, n)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]


# 14. Graphs: course schedule (topological sort) ----------------------------
def can_finish_dfs(n, prereqs):                   # O(V + E), three colours
    graph = defaultdict(list)
    for course, before in prereqs:
        graph[before].append(course)
    state = [0] * n                               # 0 new, 1 in progress, 2 done
    def ok(v):
        if state[v]:
            return state[v] == 2
        state[v] = 1
        if not all(ok(w) for w in graph[v]):
            return False
        state[v] = 2
        return True
    return all(ok(v) for v in range(n))

def can_finish(n, prereqs):                       # O(V + E), Kahn's algorithm
    graph, waiting = defaultdict(list), [0] * n
    for course, before in prereqs:
        graph[before].append(course)
        waiting[course] += 1
    queue = deque(i for i in range(n) if waiting[i] == 0)
    done = 0
    while queue:
        v = queue.popleft()
        done += 1
        for w in graph[v]:
            waiting[w] -= 1
            if waiting[w] == 0:
                queue.append(w)
    return done == n


# 15. Dynamic programming: coin change --------------------------------------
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


# 16. Greedy: most non-overlapping intervals --------------------------------
def max_intervals_brute(items):                   # O(2^n)
    def fits(group):
        group = sorted(group)
        return all(a[1] <= b[0] for a, b in zip(group, group[1:]))
    return max(r for r in range(len(items) + 1)
               for group in combinations(items, r) if fits(group))

def max_intervals(items):                         # O(n log n), sort by END
    count, last_end = 0, float("-inf")
    for start, end in sorted(items, key=lambda x: x[1]):
        if start >= last_end:
            count += 1
            last_end = end
    return count


# 17. Trie ------------------------------------------------------------------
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


# 18. Bit manipulation: single number ---------------------------------------
def single_number_count(nums):                    # O(n) time, O(n) space
    return next(n for n, c in Counter(nums).items() if c == 1)

def single_number(nums):                          # O(n) time, O(1) space
    x = 0
    for n in nums:
        x ^= n                                    # pairs cancel out
    return x


def run_tests(rounds=300):
    rnd = random.Random(7)
    for _ in range(rounds):
        a = [rnd.randint(-6, 6) for _ in range(rnd.randint(1, 9))]
        pos = [rnd.randint(1, 12) for _ in range(rnd.randint(1, 9))]
        assert has_duplicate_n2(a) == has_duplicate_sort(a) == has_duplicate_set(a)
        assert product_except_self_brute(a) == product_except_self(a)
        target = rnd.randint(-8, 8)
        pair = two_sum(a, target)
        assert bool(pair) == two_sum_brute(a, target)
        assert not pair or (pair[0] != pair[1] and a[pair[0]] + a[pair[1]] == target)
        assert max_area_brute(pos) == max_area(pos)
        s = "".join(rnd.choice("abcd") for _ in range(rnd.randint(0, 9)))
        assert longest_unique_brute(s) == longest_unique(s)
        assert subarray_sum_brute(a, target) == subarray_sum(a, target)
        h = rnd.randint(len(pos), len(pos) + 15)
        assert min_speed_brute(pos, h) == min_speed(pos, h)
        assert merge_sort(a) == sorted(a)
        distinct = sorted(set(a))[:6]
        assert sorted(subsets(distinct)) == sorted(subsets_bitmask(distinct))
        assert to_values(reverse_list(build_list(a))) == a[::-1]
        assert daily_temperatures_brute(pos) == daily_temperatures(pos)
        k = rnd.randint(1, len(a))
        assert kth_largest_sort(a, k) == kth_largest(a, k)
        n = rnd.randint(1, 5)
        edges = [(rnd.randrange(n), rnd.randrange(n)) for _ in range(rnd.randint(0, 5))]
        assert can_finish_dfs(n, edges) == can_finish(n, edges)
        coins, amount = rnd.sample(range(1, 7), 2), rnd.randint(0, 11)
        assert coin_change_brute(coins, amount) == coin_change(coins, amount)
        items = [(x, x + rnd.randint(1, 4)) for x in
                 (rnd.randint(0, 9) for _ in range(rnd.randint(0, 6)))]
        assert max_intervals_brute(items) == max_intervals(items)
        nums = distinct[1:] * 2 + [distinct[0]]
        rnd.shuffle(nums)
        assert single_number_count(nums) == single_number(nums) == distinct[0]
        def random_tree(d):
            if d == 0 or rnd.random() < 0.3:
                return None
            return TreeNode(rnd.randint(0, 9), random_tree(d - 1), random_tree(d - 1))
        t = random_tree(3)
        assert is_bst_inorder(t) == is_bst(t)
    assert is_bst(TreeNode(2, TreeNode(1), TreeNode(3)))
    trie = Trie()
    trie.insert("apple")
    assert trie.search("apple") and not trie.search("app") and trie.starts_with("app")
    print("All 18 topics passed")


if __name__ == "__main__":
    run_tests()
