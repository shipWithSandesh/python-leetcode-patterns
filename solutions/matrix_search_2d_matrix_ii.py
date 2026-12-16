"""
Pattern: Matrix Traversal (staircase search)
Problem: LeetCode 240 - Search a 2D Matrix II  [Medium]
Link: https://leetcode.com/problems/search-a-2d-matrix-ii/

Question:
    Each row is sorted ascending left to right and each column ascending top
    to bottom. Return True if target exists in the matrix.

Intuition:
    Start at the top-right corner. If the value is bigger than target, the
    whole column below it is bigger too, so move left. If smaller, the whole
    row to its left is smaller, so move down. Each step removes a row or a
    column.

When to use this pattern:
    Matrices sorted in two directions; any time a corner gives you a
    "one way is bigger, the other smaller" decision.

Complexity:
    Time  O(m + n)
    Space O(1)
"""
from typing import List


def search_matrix(matrix: List[List[int]], target: int) -> bool:
    if not matrix or not matrix[0]:
        return False
    r, c = 0, len(matrix[0]) - 1
    while r < len(matrix) and c >= 0:
        v = matrix[r][c]
        if v == target:
            return True
        if v > target:
            c -= 1
        else:
            r += 1
    return False


if __name__ == "__main__":
    m = [[1, 4, 7, 11, 15], [2, 5, 8, 12, 19], [3, 6, 9, 16, 22],
         [10, 13, 14, 17, 24], [18, 21, 23, 26, 30]]
    assert search_matrix(m, 5) is True
    assert search_matrix(m, 20) is False
    assert search_matrix(m, 30) is True
    assert search_matrix([[1]], 1) is True
    assert search_matrix([[]], 1) is False
    print("matrix_search_2d_matrix_ii: all tests passed")
