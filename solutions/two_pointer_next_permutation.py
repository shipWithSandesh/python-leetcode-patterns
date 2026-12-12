"""
Pattern: Two Pointers (find pivot, swap, reverse suffix)
Problem: LeetCode 31 - Next Permutation  [Medium]
Link: https://leetcode.com/problems/next-permutation/

Question:
    Rearrange nums in place into the next lexicographically greater permutation (or the lowest order if none exists).

Intuition:
    Scan from the right for the first i with nums[i] < nums[i+1] (the pivot). Swap it with the smallest larger element in the suffix (found from the right), then reverse the suffix so it is the smallest possible. If no pivot, just reverse everything.

When to use this pattern:
    Generating the next ordering in place, using the structure of descending suffixes.

Complexity:
    Time  O(n)
    Space O(1)
"""
from typing import List


def next_permutation(nums: List[int]) -> None:
    i = len(nums) - 2
    while i >= 0 and nums[i] >= nums[i + 1]:
        i -= 1
    if i >= 0:
        j = len(nums) - 1
        while nums[j] <= nums[i]:
            j -= 1
        nums[i], nums[j] = nums[j], nums[i]
    nums[i + 1:] = reversed(nums[i + 1:])


if __name__ == "__main__":
    a = [1, 2, 3]; next_permutation(a); assert a == [1, 3, 2]
    a = [3, 2, 1]; next_permutation(a); assert a == [1, 2, 3]
    a = [1, 1, 5]; next_permutation(a); assert a == [1, 5, 1]
    a = [1, 3, 2]; next_permutation(a); assert a == [2, 1, 3]
    a = [1]; next_permutation(a); assert a == [1]
    print("two_pointer_next_permutation.py: all tests passed")
