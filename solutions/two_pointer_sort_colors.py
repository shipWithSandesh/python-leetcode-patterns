"""
Pattern: Two Pointers (Dutch national flag, three-way partition)
Problem: LeetCode 75 - Sort Colors  [Medium]
Link: https://leetcode.com/problems/sort-colors/

Question:
    Sort an array of 0s, 1s and 2s in place, in one pass, without a library sort.

Intuition:
    Keep three regions: everything before low is 0, everything after high is 2, and mid scans the unknown middle. A 0 swaps into the low region, a 2 swaps into the high region (and mid does not advance since the swapped value is unseen), a 1 just advances.

When to use this pattern:
    In-place partitioning around a small set of known values.

Complexity:
    Time  O(n)
    Space O(1)
"""
from typing import List


def sort_colors(nums: List[int]) -> None:
    low, mid, high = 0, 0, len(nums) - 1
    while mid <= high:
        if nums[mid] == 0:
            nums[low], nums[mid] = nums[mid], nums[low]
            low += 1
            mid += 1
        elif nums[mid] == 2:
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1
        else:
            mid += 1


if __name__ == "__main__":
    a = [2, 0, 2, 1, 1, 0]; sort_colors(a); assert a == [0, 0, 1, 1, 2, 2]
    a = [2, 0, 1]; sort_colors(a); assert a == [0, 1, 2]
    a = [1]; sort_colors(a); assert a == [1]
    a = []; sort_colors(a); assert a == []
    print("two_pointer_sort_colors.py: all tests passed")
