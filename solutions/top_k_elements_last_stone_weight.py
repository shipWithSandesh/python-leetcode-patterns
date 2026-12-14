"""
Pattern: Top K Elements (Heap)
Problem: LeetCode 1046 - Last Stone Weight  [Easy]
Link: https://leetcode.com/problems/last-stone-weight/

Question:
    Repeatedly smash the two heaviest stones: equal stones vanish, otherwise the difference remains. Return the weight of the last stone, or 0.

Intuition:
    We always need the two largest values, which is what a max-heap gives in O(log n). Python has a min-heap, so store negatives.

When to use this pattern:
    Repeatedly extracting the current max or min.

Complexity:
    Time O(n log n), space O(n).
"""
import heapq
from typing import List


def last_stone_weight(stones: List[int]) -> int:
    heap = [-s for s in stones]
    heapq.heapify(heap)
    while len(heap) > 1:
        a = -heapq.heappop(heap)
        b = -heapq.heappop(heap)
        if a != b:
            heapq.heappush(heap, -(a - b))
    return -heap[0] if heap else 0


if __name__ == "__main__":
    assert last_stone_weight([2, 7, 4, 1, 8, 1]) == 1
    assert last_stone_weight([1]) == 1
    assert last_stone_weight([3, 3]) == 0
    assert last_stone_weight([]) == 0
    print("top_k_elements_last_stone_weight.py: all tests passed")
