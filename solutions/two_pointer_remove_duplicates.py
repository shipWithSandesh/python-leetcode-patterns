"""
Pattern: Two Pointers (read/write)
Problem: LeetCode 26 - Remove Duplicates from Sorted Array  [Easy]
Link: https://leetcode.com/problems/remove-duplicates-from-sorted-array/

Question:
    Remove duplicates from a sorted array in place; return the count k of unique values, which must occupy the first k slots.

Intuition:
    Keep a write pointer at the end of the unique prefix. Scan with a read pointer; whenever the value differs from the last written one, write it. Sortedness means duplicates are adjacent.

When to use this pattern:
    In-place filtering of a sorted or otherwise ordered array.

Complexity:
    Time  O(n)
    Space O(1)
"""
from typing import List


def remove_duplicates(nums: List[int]) -> int:
    if not nums:
        return 0
    write = 1
    for read in range(1, len(nums)):
        if nums[read] != nums[write - 1]:
            nums[write] = nums[read]
            write += 1
    return write


if __name__ == "__main__":
    a = [1, 1, 2]
    k = remove_duplicates(a)
    assert k == 2 and a[:k] == [1, 2]
    a = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    k = remove_duplicates(a)
    assert k == 5 and a[:k] == [0, 1, 2, 3, 4]
    assert remove_duplicates([]) == 0
    assert remove_duplicates([7]) == 1
    print("two_pointer_remove_duplicates.py: all tests passed")
