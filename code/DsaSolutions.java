import java.util.*;

/** Optimised Java versions of the problems in dsa_solutions.py.
 *  Run:  java DsaSolutions.java   (JDK 11 or newer) */
public class DsaSolutions {

    // 1. Complexity / HashSet: O(n)
    static boolean hasDuplicate(int[] a) {
        Set<Integer> seen = new HashSet<>();
        for (int n : a) if (!seen.add(n)) return true;
        return false;
    }

    // 2. Arrays: product except self, O(n)
    static int[] productExceptSelf(int[] a) {
        int[] out = new int[a.length];
        int left = 1, right = 1;
        for (int i = 0; i < a.length; i++) { out[i] = left; left *= a[i]; }
        for (int i = a.length - 1; i >= 0; i--) { out[i] *= right; right *= a[i]; }
        return out;
    }

    // 3. HashMap: two sum, O(n)
    static int[] twoSum(int[] a, int target) {
        Map<Integer, Integer> seen = new HashMap<>();
        for (int i = 0; i < a.length; i++) {
            Integer j = seen.get(target - a[i]);
            if (j != null) return new int[]{j, i};
            seen.put(a[i], i);
        }
        return new int[0];
    }

    // 4. Two pointers: container with most water, O(n)
    static int maxArea(int[] h) {
        int l = 0, r = h.length - 1, best = 0;
        while (l < r) {
            best = Math.max(best, Math.min(h[l], h[r]) * (r - l));
            if (h[l] < h[r]) l++; else r--;
        }
        return best;
    }

    // 5. Sliding window: longest unique substring, O(n)
    static int longestUnique(String s) {
        Set<Character> window = new HashSet<>();
        int left = 0, best = 0;
        for (int right = 0; right < s.length(); right++) {
            while (window.contains(s.charAt(right))) window.remove(s.charAt(left++));
            window.add(s.charAt(right));
            best = Math.max(best, right - left + 1);
        }
        return best;
    }

    // 6. Prefix sums: subarrays that add to k, O(n)
    static int subarraySum(int[] a, int k) {
        Map<Integer, Integer> seen = new HashMap<>(Map.of(0, 1));
        int total = 0, count = 0;
        for (int n : a) {
            total += n;
            count += seen.getOrDefault(total - k, 0);
            seen.merge(total, 1, Integer::sum);
        }
        return count;
    }

    // 7. Binary search on the answer: Koko, O(n log max)
    static int minSpeed(int[] piles, int h) {
        int low = 1, high = Arrays.stream(piles).max().getAsInt();
        while (low < high) {
            int mid = low + (high - low) / 2;      // avoids int overflow
            long hours = 0;
            for (int p : piles) hours += (p + (long) mid - 1) / mid;
            if (hours <= h) high = mid; else low = mid + 1;
        }
        return low;
    }

    // 8. Sorting: merge sort, O(n log n)
    static int[] mergeSort(int[] a) {
        if (a.length <= 1) return a.clone();
        int mid = a.length / 2;
        int[] x = mergeSort(Arrays.copyOfRange(a, 0, mid));
        int[] y = mergeSort(Arrays.copyOfRange(a, mid, a.length));
        int[] out = new int[a.length];
        for (int i = 0, j = 0, k = 0; k < out.length; k++)
            out[k] = (j == y.length || (i < x.length && x[i] <= y[j])) ? x[i++] : y[j++];
        return out;
    }

    // 9. Backtracking: subsets, O(n * 2^n)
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

    // 10. Linked list: reverse, O(n)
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

    // 11. Stack: daily temperatures, O(n)
    static int[] dailyTemperatures(int[] t) {
        int[] out = new int[t.length];
        Deque<Integer> stack = new ArrayDeque<>();
        for (int i = 0; i < t.length; i++) {
            while (!stack.isEmpty() && t[stack.peek()] < t[i]) { int j = stack.pop(); out[j] = i - j; }
            stack.push(i);
        }
        return out;
    }

    // 12. Trees: validate BST, O(n)
    static class TreeNode { int val; TreeNode left, right; TreeNode(int v, TreeNode l, TreeNode r) { val = v; left = l; right = r; } }
    static boolean isBst(TreeNode n, long low, long high) {
        return n == null || (low < n.val && n.val < high
                && isBst(n.left, low, n.val) && isBst(n.right, n.val, high));
    }

    // 13. Heap: kth largest, O(n log k)
    static int kthLargest(int[] a, int k) {
        PriorityQueue<Integer> heap = new PriorityQueue<>();
        for (int n : a) { heap.add(n); if (heap.size() > k) heap.poll(); }
        return heap.peek();
    }

    // 14. Graphs: course schedule, O(V + E)
    static boolean canFinish(int n, int[][] prereqs) {
        List<List<Integer>> graph = new ArrayList<>();
        for (int i = 0; i < n; i++) graph.add(new ArrayList<>());
        int[] waiting = new int[n];
        for (int[] p : prereqs) { graph.get(p[1]).add(p[0]); waiting[p[0]]++; }
        Deque<Integer> queue = new ArrayDeque<>();
        for (int i = 0; i < n; i++) if (waiting[i] == 0) queue.add(i);
        int done = 0;
        while (!queue.isEmpty()) {
            int v = queue.poll();
            done++;
            for (int w : graph.get(v)) if (--waiting[w] == 0) queue.add(w);
        }
        return done == n;
    }

    // 15. Dynamic programming: coin change, O(amount * coins)
    static int coinChange(int[] coins, int amount) {
        int[] best = new int[amount + 1];
        Arrays.fill(best, amount + 1);
        best[0] = 0;
        for (int total = 1; total <= amount; total++)
            for (int c : coins) if (c <= total) best[total] = Math.min(best[total], best[total - c] + 1);
        return best[amount] > amount ? -1 : best[amount];
    }

    // 16. Greedy: most non-overlapping intervals, O(n log n)
    static int maxIntervals(int[][] items) {
        int[][] s = items.clone();
        Arrays.sort(s, Comparator.comparingInt(x -> x[1]));
        int count = 0, lastEnd = Integer.MIN_VALUE;
        for (int[] x : s) if (x[0] >= lastEnd) { count++; lastEnd = x[1]; }
        return count;
    }

    // 17. Trie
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

    // 18. Bits: single number, O(n) time, O(1) space
    static int singleNumber(int[] a) { int x = 0; for (int n : a) x ^= n; return x; }

    static void check(boolean ok, String name) { if (!ok) throw new AssertionError(name); }

    public static void main(String[] args) {
        check(hasDuplicate(new int[]{1, 2, 1}) && !hasDuplicate(new int[]{1, 2}), "duplicate");
        check(Arrays.equals(productExceptSelf(new int[]{1, 2, 3, 4}), new int[]{24, 12, 8, 6}), "product");
        check(Arrays.equals(twoSum(new int[]{2, 7, 11, 15}, 9), new int[]{0, 1}), "twoSum");
        check(maxArea(new int[]{1, 8, 6, 2, 5, 4, 8, 3, 7}) == 49, "maxArea");
        check(longestUnique("abcabb") == 3, "longestUnique");
        check(subarraySum(new int[]{1, -1, 1, 1}, 1) == 5, "subarraySum");
        check(minSpeed(new int[]{3, 6, 7, 11}, 8) == 4, "minSpeed");
        check(Arrays.equals(mergeSort(new int[]{3, 1, 2, 1}), new int[]{1, 1, 2, 3}), "mergeSort");
        check(subsets(new int[]{1, 2, 3}).size() == 8, "subsets");
        ListNode r = reverse(new ListNode(1, new ListNode(2, null)));
        check(r.val == 2 && r.next.val == 1 && r.next.next == null, "reverse");
        check(Arrays.equals(dailyTemperatures(new int[]{73, 74, 71, 75}), new int[]{1, 2, 1, 0}), "temps");
        check(isBst(new TreeNode(2, new TreeNode(1, null, null), new TreeNode(3, null, null)), Long.MIN_VALUE, Long.MAX_VALUE), "bst");
        check(kthLargest(new int[]{3, 2, 1, 5, 6, 4}, 2) == 5, "kth");
        check(canFinish(2, new int[][]{{1, 0}}) && !canFinish(2, new int[][]{{1, 0}, {0, 1}}), "courses");
        check(coinChange(new int[]{1, 3, 4}, 6) == 2 && coinChange(new int[]{2}, 3) == -1, "coins");
        check(maxIntervals(new int[][]{{1, 4}, {2, 3}, {3, 5}}) == 2, "intervals");
        Trie t = new Trie(); t.insert("apple");
        check(t.search("apple") && !t.search("app") && t.startsWith("app"), "trie");
        check(singleNumber(new int[]{4, 1, 2, 1, 2}) == 4, "single");
        System.out.println("All 18 topics passed");
    }
}
