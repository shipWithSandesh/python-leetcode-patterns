"""
Pattern: Dynamic Programming (2D grid)
Problem: LeetCode 221 - Maximal Square  [Medium]
Link: https://leetcode.com/problems/maximal-square/

Question:
    In a binary matrix of '0'/'1', find the area of the largest square containing only 1s.

Intuition:
    Let dp[i][j] be the side of the largest all-1 square whose bottom-right corner is (i, j). If the cell is 1, dp = 1 + min(top, left, top-left); otherwise 0. The three neighbours limit how far the square can grow. Keep only the previous row for O(n) space.

When to use this pattern:
    Largest shape ending at a cell, where the answer depends on the neighbours above and to the left.

Complexity:
    Time  O(m * n)
    Space O(n)
"""
from typing import List


def maximal_square(matrix: List[List[str]]) -> int:
    if not matrix:
        return 0
    n = len(matrix[0])
    prev = [0] * (n + 1)
    best = 0
    for row in matrix:
        cur = [0] * (n + 1)
        for j in range(n):
            if row[j] == "1":
                cur[j + 1] = 1 + min(prev[j], prev[j + 1], cur[j])
                best = max(best, cur[j + 1])
        prev = cur
    return best * best


if __name__ == "__main__":
    g = [["1","0","1","0","0"],["1","0","1","1","1"],["1","1","1","1","1"],["1","0","0","1","0"]]
    assert maximal_square(g) == 4
    assert maximal_square([["0", "1"], ["1", "0"]]) == 1
    assert maximal_square([["0"]]) == 0
    assert maximal_square([["1","1","1"],["1","1","1"],["1","1","1"]]) == 9
    print("dp_maximal_square.py: all tests passed")
