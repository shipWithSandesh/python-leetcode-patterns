"""
Pattern: Top K (min-heap of size k)
Problem: LeetCode 703 - Kth Largest Element in a Stream  [Easy]
Link: https://leetcode.com/problems/kth-largest-element-in-a-stream/

Question:
    Design a class that, after each add(val), returns the kth largest
    element seen so far in the stream.

Intuition:
    Keep a min-heap holding only the k largest values. Its root is then the
    kth largest. On each add, push the value and pop if the heap exceeds k.

When to use this pattern:
    Streaming "kth largest / top k" queries: Kth Largest in Array (LC 215),
    Top K Frequent (LC 347), K Closest Points (LC 973).

Complexity:
    Time  O(log k) per add
    Space O(k)
"""
import heapq
from typing import List


class KthLargest:
    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.heap: List[int] = []
        for x in nums:
            self.add(x)

    def add(self, val: int) -> int:
        heapq.heappush(self.heap, val)
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)
        return self.heap[0]


if __name__ == "__main__":
    kl = KthLargest(3, [4, 5, 8, 2])
    assert kl.add(3) == 4
    assert kl.add(5) == 5
    assert kl.add(10) == 5
    assert kl.add(9) == 8
    assert kl.add(4) == 8
    k1 = KthLargest(1, [])
    assert k1.add(-3) == -3
    assert k1.add(-2) == -2
    print("top_k_kth_largest_stream: all tests passed")
