"""
Pattern: Dynamic Programming (2D grid)
Problem: LeetCode 63 - Unique Paths II  [Medium]
Link: https://leetcode.com/problems/unique-paths-ii/

Question:
    Count paths from top-left to bottom-right moving right/down in a grid where 1 marks an obstacle.

Intuition:
    paths(r,c) = paths(r-1,c) + paths(r,c-1), and 0 on an obstacle. Keep a single row to save space.

When to use this pattern:
    Grid counting problems with restricted moves: Unique Paths (LC 62), Min Path Sum (LC 64).

Complexity:
    Time O(m*n), Space O(n)
"""
from typing import List


def unique_paths_with_obstacles(grid: List[List[int]]) -> int:
    n = len(grid[0])
    dp = [0] * n
    dp[0] = 1
    for row in grid:
        for c in range(n):
            if row[c] == 1:
                dp[c] = 0
            elif c > 0:
                dp[c] += dp[c - 1]
    return dp[-1]


if __name__ == "__main__":
    assert unique_paths_with_obstacles([[0, 0, 0], [0, 1, 0], [0, 0, 0]]) == 2
    assert unique_paths_with_obstacles([[0, 1], [0, 0]]) == 1
    assert unique_paths_with_obstacles([[1]]) == 0
    assert unique_paths_with_obstacles([[0]]) == 1
    assert unique_paths_with_obstacles([[0, 0], [1, 1]]) == 0
    print("dynamic_programming_2d_unique_paths_ii.py: all tests passed")
