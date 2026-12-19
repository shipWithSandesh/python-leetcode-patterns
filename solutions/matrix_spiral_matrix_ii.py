"""
Pattern: Matrix Traversal
Problem: LeetCode 59 - Spiral Matrix II  [Medium]
Link: https://leetcode.com/problems/spiral-matrix-ii/

Question:
    Generate an n x n matrix filled with 1..n^2 in spiral order.

Intuition:
    Keep four boundaries (top, bottom, left, right). Fill the top row, right column, bottom row, left column, shrinking the boundary after each side, until all numbers are placed.

When to use this pattern:
    Layer-by-layer matrix traversal with shrinking boundaries.

Complexity:
    Time  O(n^2)
    Space O(1) extra (output excluded)
"""
from typing import List


def generate_matrix(n: int) -> List[List[int]]:
    grid = [[0] * n for _ in range(n)]
    top, bottom, left, right = 0, n - 1, 0, n - 1
    k = 1
    while top <= bottom and left <= right:
        for c in range(left, right + 1):
            grid[top][c] = k
            k += 1
        top += 1
        for r in range(top, bottom + 1):
            grid[r][right] = k
            k += 1
        right -= 1
        if top <= bottom:
            for c in range(right, left - 1, -1):
                grid[bottom][c] = k
                k += 1
            bottom -= 1
        if left <= right:
            for r in range(bottom, top - 1, -1):
                grid[r][left] = k
                k += 1
            left += 1
    return grid


if __name__ == "__main__":
    assert generate_matrix(1) == [[1]]
    assert generate_matrix(3) == [[1, 2, 3], [8, 9, 4], [7, 6, 5]]
    assert generate_matrix(2) == [[1, 2], [4, 3]]
    assert generate_matrix(4)[1][1] == 13
    print("matrix_spiral_matrix_ii.py: all tests passed")
