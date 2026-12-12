"""
Pattern: DP on Trees (Catalan numbers)
Problem: LeetCode 96 - Unique Binary Search Trees  [Medium]
Link: https://leetcode.com/problems/unique-binary-search-trees/

Question:
    Given n, count the structurally unique BSTs that store values 1..n.

Intuition:
    Pick each i as root: i-1 nodes go left, n-i go right, and the two sides are independent, so count = left * right. dp[n] = sum dp[i-1]*dp[n-i]. This is the Catalan number sequence.

When to use this pattern:
    Counting tree shapes where subtrees are independent subproblems.

Complexity:
    Time  O(n^2)
    Space O(n)
"""
def num_trees(n: int) -> int:
    dp = [1, 1] + [0] * max(0, n - 1)
    for nodes in range(2, n + 1):
        dp[nodes] = sum(dp[i - 1] * dp[nodes - i] for i in range(1, nodes + 1))
    return dp[n]


if __name__ == "__main__":
    assert num_trees(3) == 5
    assert num_trees(1) == 1
    assert num_trees(4) == 14
    assert num_trees(19) == 1767263190
    print("dp_on_trees_unique_bsts.py: all tests passed")
