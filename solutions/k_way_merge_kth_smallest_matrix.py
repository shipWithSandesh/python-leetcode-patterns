"""
Pattern: K-Way Merge (heap)
Problem: LeetCode 378 - Kth Smallest Element in a Sorted Matrix  [Medium]
Link: https://leetcode.com/problems/kth-smallest-element-in-a-sorted-matrix/

Question:
    Rows and columns are sorted ascending in an n x n matrix; return the kth smallest element.

Intuition:
    Treat each row as a sorted list. Seed a min-heap with the first element of each row and pop k times, pushing the next element of the popped row.

When to use this pattern:
    Merging several sorted sequences or finding the kth item across them.

Complexity:
    Time O(k log n), Space O(n)
"""
import heapq
from typing import List


def kth_smallest(matrix: List[List[int]], k: int) -> int:
    n = len(matrix)
    heap = [(matrix[r][0], r, 0) for r in range(min(n, k))]
    heapq.heapify(heap)
    val = 0
    for _ in range(k):
        val, r, c = heapq.heappop(heap)
        if c + 1 < n:
            heapq.heappush(heap, (matrix[r][c + 1], r, c + 1))
    return val


if __name__ == "__main__":
    assert kth_smallest([[1, 5, 9], [10, 11, 13], [12, 13, 15]], 8) == 13
    assert kth_smallest([[-5]], 1) == -5
    assert kth_smallest([[1, 2], [1, 3]], 2) == 1
    assert kth_smallest([[1, 2], [1, 3]], 4) == 3
    print("k_way_merge_kth_smallest_matrix.py: all tests passed")
