"""
Pattern: Sliding Window (variable size, shrink while valid)
Problem: LeetCode 209 - Minimum Size Subarray Sum  [Medium]
Link: https://leetcode.com/problems/minimum-size-subarray-sum/

Question:
    Given positive integers nums and a target, return the minimal length of a contiguous subarray with sum >= target, or 0 if none.

Intuition:
    All numbers are positive, so extending the window only increases the sum and shrinking only decreases it. Expand right; whenever the sum reaches the target, record the length and shrink from the left as far as the sum stays valid.

When to use this pattern:
    Contiguous subarray optimisation where the sum is monotonic (non-negative values).

Complexity:
    Time O(n), space O(1).
"""
from typing import List


def min_subarray_len(target: int, nums: List[int]) -> int:
    best = float("inf")
    left = total = 0
    for right, x in enumerate(nums):
        total += x
        while total >= target:
            best = min(best, right - left + 1)
            total -= nums[left]
            left += 1
    return 0 if best == float("inf") else best


if __name__ == "__main__":
    assert min_subarray_len(7, [2, 3, 1, 2, 4, 3]) == 2
    assert min_subarray_len(4, [1, 4, 4]) == 1
    assert min_subarray_len(11, [1, 1, 1, 1, 1, 1, 1, 1]) == 0
    assert min_subarray_len(5, [5]) == 1
    print("sliding_window_min_size_subarray_sum.py: all tests passed")
