"""
Pattern: Two Pointers
Problem: LeetCode 16 - 3Sum Closest  [Medium]
Link: https://leetcode.com/problems/3sum-closest/

Question:
    Find three numbers in nums whose sum is closest to target; return that sum.

Intuition:
    Sort, fix one number, then sweep two pointers inward: if the sum is too small move left up, else move right down. Track the closest sum seen.

When to use this pattern:
    Sorted arrays where you look for pairs/triples near a target: 3Sum (LC 15), 4Sum.

Complexity:
    Time O(n^2), Space O(1)
"""
from typing import List


def three_sum_closest(nums: List[int], target: int) -> int:
    nums = sorted(nums)
    best = nums[0] + nums[1] + nums[2]
    for i in range(len(nums) - 2):
        l, r = i + 1, len(nums) - 1
        while l < r:
            s = nums[i] + nums[l] + nums[r]
            if abs(s - target) < abs(best - target):
                best = s
            if s == target:
                return s
            if s < target:
                l += 1
            else:
                r -= 1
    return best


if __name__ == "__main__":
    assert three_sum_closest([-1, 2, 1, -4], 1) == 2
    assert three_sum_closest([0, 0, 0], 1) == 0
    assert three_sum_closest([1, 1, 1, 0], -100) == 2
    assert three_sum_closest([1, 2, 5, 10, 11], 12) == 13
    print("two_pointer_3sum_closest.py: all tests passed")
