"""
Pattern: Dynamic Programming (2D)
Problem: LeetCode 64 - Minimum Path Sum  [Medium]
Link: https://leetcode.com/problems/minimum-path-sum/

Question:
    Given an m x n grid of non-negative numbers, find a top-left to bottom-right path (moving only right or down) with minimum sum.

Intuition:
    The cheapest way to reach a cell is its own cost plus the cheaper of the cell above or to the left. Fill row by row, keeping only one row of state.

When to use this pattern:
    Grid paths with restricted moves and additive costs.

Complexity:
    Time O(m*n), space O(n).
"""
from typing import List


def min_path_sum(grid: List[List[int]]) -> int:
    n = len(grid[0])
    dp = [float("inf")] * n
    dp[0] = 0
    for row in grid:
        dp[0] += row[0]
        for j in range(1, n):
            dp[j] = min(dp[j], dp[j - 1]) + row[j]
    return dp[-1]


if __name__ == "__main__":
    assert min_path_sum([[1, 3, 1], [1, 5, 1], [4, 2, 1]]) == 7
    assert min_path_sum([[1, 2, 3], [4, 5, 6]]) == 12
    assert min_path_sum([[5]]) == 5
    assert min_path_sum([[1, 2, 3]]) == 6
    print("dynamic_programming_2d_min_path_sum.py: all tests passed")
