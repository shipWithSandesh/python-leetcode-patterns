"""
Pattern: Dynamic Programming (unbounded knapsack)
Problem: LeetCode 518 - Coin Change II  [Medium]
Link: https://leetcode.com/problems/coin-change-ii/

Question:
    Count the combinations of coins that make up amount (unlimited coins of each kind).

Intuition:
    dp[a] = number of ways to make a. Loop over coins in the OUTER loop and amounts in the inner loop: each coin is then added in a fixed order, so [1,2] and [2,1] are not counted twice (combinations, not permutations).

When to use this pattern:
    Counting combinations with unlimited reuse of items.

Complexity:
    Time O(n * amount), space O(amount).
"""
from typing import List


def change(amount: int, coins: List[int]) -> int:
    dp = [0] * (amount + 1)
    dp[0] = 1
    for c in coins:
        for a in range(c, amount + 1):
            dp[a] += dp[a - c]
    return dp[amount]


if __name__ == "__main__":
    assert change(5, [1, 2, 5]) == 4
    assert change(3, [2]) == 0
    assert change(10, [10]) == 1
    assert change(0, [7]) == 1
    print("dynamic_programming_1d_coin_change_ii.py: all tests passed")
