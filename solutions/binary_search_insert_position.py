"""
Pattern: Binary Search (lower/upper bound)
Problem: LeetCode 35 - Search Insert Position  [Easy]
Link: https://leetcode.com/problems/search-insert-position/

Question:
    Given a sorted array of distinct integers and a target, return its index, or the index where it would be inserted.

Intuition:
    This is a lower bound: the first index whose value is >= target. Keep lo/hi as a half-open range and halve it each step; when they meet, lo is the answer.

When to use this pattern:
    Finding the first position satisfying a monotonic condition.

Complexity:
    Time O(log n), space O(1).
"""
from typing import List


def search_insert(nums: List[int], target: int) -> int:
    lo, hi = 0, len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo


if __name__ == "__main__":
    assert search_insert([1, 3, 5, 6], 5) == 2
    assert search_insert([1, 3, 5, 6], 2) == 1
    assert search_insert([1, 3, 5, 6], 7) == 4
    assert search_insert([1, 3, 5, 6], 0) == 0
    assert search_insert([], 3) == 0
    print("binary_search_insert_position.py: all tests passed")
