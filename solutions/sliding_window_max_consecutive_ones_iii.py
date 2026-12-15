"""
Pattern: Sliding Window
Problem: LeetCode 1004 - Max Consecutive Ones III  [Medium]
Link: https://leetcode.com/problems/max-consecutive-ones-iii/

Question:
    Given a binary array and k, return the longest subarray of 1s after flipping at most k zeros.

Intuition:
    Longest window containing at most k zeros. Expand right; when zeros exceed k, shrink from the left.

When to use this pattern:
    Longest subarray/substring with at most k violations: Longest Repeating Character Replacement (LC 424).

Complexity:
    Time O(n), Space O(1)
"""
from typing import List


def longest_ones(nums: List[int], k: int) -> int:
    left = zeros = best = 0
    for right, x in enumerate(nums):
        if x == 0:
            zeros += 1
        while zeros > k:
            if nums[left] == 0:
                zeros -= 1
            left += 1
        best = max(best, right - left + 1)
    return best


if __name__ == "__main__":
    assert longest_ones([1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0], 2) == 6
    assert longest_ones([0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 1], 3) == 10
    assert longest_ones([0, 0], 0) == 0
    assert longest_ones([1, 1], 0) == 2
    print("sliding_window_max_consecutive_ones_iii.py: all tests passed")
