"""
Pattern: Dynamic Programming (1D rolling)
Problem: LeetCode 120 - Triangle  [Medium]
Link: https://leetcode.com/problems/triangle/

Question:
    Find the minimum path sum from the top of a triangle to the bottom, moving to adjacent numbers on the row below.

Intuition:
    Go bottom-up. Start with the last row as the DP array; for each row above, dp[j] = row[j] + min(dp[j], dp[j+1]). The answer collapses to dp[0], using only O(n) extra space.

When to use this pattern:
    Grid or triangle paths where each cell depends on a couple of neighbours in the next row.

Complexity:
    Time  O(n^2) for n rows
    Space O(n)
"""
from typing import List


def minimum_total(triangle: List[List[int]]) -> int:
    dp = triangle[-1][:]
    for i in range(len(triangle) - 2, -1, -1):
        for j in range(i + 1):
            dp[j] = triangle[i][j] + min(dp[j], dp[j + 1])
    return dp[0]


if __name__ == "__main__":
    assert minimum_total([[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]]) == 11
    assert minimum_total([[-10]]) == -10
    assert minimum_total([[1], [2, 3]]) == 3
    assert minimum_total([[-1], [-2, -3], [-4, -5, -6]]) == -10
    print("dp_triangle.py: all tests passed")
