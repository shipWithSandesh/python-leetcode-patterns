"""
Pattern: Top K Elements (Heap)
Problem: LeetCode 973 - K Closest Points to Origin  [Medium]
Link: https://leetcode.com/problems/k-closest-points-to-origin/

Question:
    Return the k points closest to the origin (Euclidean distance).

Intuition:
    Compare squared distances (no sqrt needed). Keep a max-heap of size k: push each point with negated distance and pop the farthest when the heap exceeds k. What remains are the k closest.

When to use this pattern:
    "k smallest/largest/closest" where k is much smaller than n.

Complexity:
    Time O(n log k), space O(k).
"""
import heapq
from typing import List


def k_closest(points: List[List[int]], k: int) -> List[List[int]]:
    heap: list = []
    for x, y in points:
        heapq.heappush(heap, (-(x * x + y * y), x, y))
        if len(heap) > k:
            heapq.heappop(heap)
    return [[x, y] for _, x, y in heap]


if __name__ == "__main__":
    assert sorted(k_closest([[1, 3], [-2, 2]], 1)) == [[-2, 2]]
    assert sorted(k_closest([[3, 3], [5, -1], [-2, 4]], 2)) == [[-2, 4], [3, 3]]
    assert k_closest([[0, 1]], 1) == [[0, 1]]
    assert sorted(k_closest([[1, 1], [2, 2]], 2)) == [[1, 1], [2, 2]]
    print("top_k_elements_k_closest_points.py: all tests passed")
