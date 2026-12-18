"""
Pattern: Dynamic Programming (unbounded knapsack)
Problem: LeetCode 279 - Perfect Squares  [Medium]
Link: https://leetcode.com/problems/perfect-squares/

Question:
    Return the fewest perfect squares (1, 4, 9, ...) that sum to n.

Intuition:
    Coin change where the coins are the perfect squares. dp[i] = 1 + min(dp[i - s*s]) over all squares s*s <= i, with dp[0] = 0.

When to use this pattern:
    Minimum number of items from an unlimited set to hit an exact total.

Complexity:
    Time  O(n * sqrt(n))
    Space O(n)
"""
def num_squares(n: int) -> int:
    dp = [0] + [n] * n
    for i in range(1, n + 1):
        s = 1
        while s * s <= i:
            dp[i] = min(dp[i], dp[i - s * s] + 1)
            s += 1
    return dp[n]


if __name__ == "__main__":
    assert num_squares(12) == 3
    assert num_squares(13) == 2
    assert num_squares(1) == 1
    assert num_squares(7) == 4
    assert num_squares(100) == 1
    print("dp_perfect_squares.py: all tests passed")
