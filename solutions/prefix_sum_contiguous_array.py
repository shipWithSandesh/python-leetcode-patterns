"""
Pattern: Prefix Sum + Hash Map
Problem: LeetCode 525 - Contiguous Array  [Medium]
Link: https://leetcode.com/problems/contiguous-array/

Question:
    Find the longest contiguous subarray of a binary array with equal numbers of 0s and 1s.

Intuition:
    Map 0 to -1 and 1 to +1. Equal counts means a subarray sums to 0, so two equal prefix sums bound it. Store the first index of each prefix sum.

When to use this pattern:
    Longest/count of subarrays with a balance condition: Subarray Sum Equals K (LC 560).

Complexity:
    Time O(n), Space O(n)
"""
from typing import List


def find_max_length(nums: List[int]) -> int:
    first = {0: -1}
    bal = best = 0
    for i, x in enumerate(nums):
        bal += 1 if x else -1
        if bal in first:
            best = max(best, i - first[bal])
        else:
            first[bal] = i
    return best


if __name__ == "__main__":
    assert find_max_length([0, 1]) == 2
    assert find_max_length([0, 1, 0]) == 2
    assert find_max_length([0, 0, 1, 0, 0, 0, 1, 1]) == 6
    assert find_max_length([1, 1, 1]) == 0
    assert find_max_length([]) == 0
    print("prefix_sum_contiguous_array.py: all tests passed")
