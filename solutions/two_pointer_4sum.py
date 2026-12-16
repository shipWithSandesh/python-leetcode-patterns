"""
Pattern: Two Pointers (k-Sum)
Problem: LeetCode 18 - 4Sum  [Medium]
Link: https://leetcode.com/problems/4sum/

Question:
    Given an array nums and a target, return all unique quadruplets that
    sum to target.

Intuition:
    Sort the array. Fix the first two numbers with nested loops, then find
    the remaining pair with two pointers moving inward. Skip equal values at
    every level so quadruplets are unique. It is 3Sum with one more loop.

When to use this pattern:
    Any k-sum problem on a sortable array: 2Sum II (LC 167), 3Sum (LC 15),
    3Sum Closest (LC 16). Reduce k-sum to (k-1)-sum, ending in two pointers.

Complexity:
    Time  O(n^3)
    Space O(1) extra (ignoring output and sort)
"""
from typing import List


def four_sum(nums: List[int], target: int) -> List[List[int]]:
    nums.sort()
    n = len(nums)
    res: List[List[int]] = []
    for i in range(n - 3):
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        for j in range(i + 1, n - 2):
            if j > i + 1 and nums[j] == nums[j - 1]:
                continue
            lo, hi = j + 1, n - 1
            while lo < hi:
                s = nums[i] + nums[j] + nums[lo] + nums[hi]
                if s == target:
                    res.append([nums[i], nums[j], nums[lo], nums[hi]])
                    lo += 1
                    hi -= 1
                    while lo < hi and nums[lo] == nums[lo - 1]:
                        lo += 1
                    while lo < hi and nums[hi] == nums[hi + 1]:
                        hi -= 1
                elif s < target:
                    lo += 1
                else:
                    hi -= 1
    return res


if __name__ == "__main__":
    assert sorted(four_sum([1, 0, -1, 0, -2, 2], 0)) == sorted(
        [[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]])
    assert four_sum([2, 2, 2, 2, 2], 8) == [[2, 2, 2, 2]]
    assert four_sum([1, 2], 3) == []
    assert four_sum([0, 0, 0, 0], 1) == []
    print("two_pointer_4sum: all tests passed")
