"""
Pattern: Two Pointers (read/write)
Problem: LeetCode 80 - Remove Duplicates from Sorted Array II  [Medium]
Link: https://leetcode.com/problems/remove-duplicates-from-sorted-array-ii/

Question:
    Remove duplicates in place so each value appears at most twice; return the new length.

Intuition:
    Generalise the read/write idea: the first two elements are always kept. After that, write nums[read] only if it differs from nums[write-2], i.e. it would not create a third copy.

When to use this pattern:
    In-place filtering where each value may be kept up to k times (k=2 here).

Complexity:
    Time  O(n)
    Space O(1)
"""
from typing import List


def remove_duplicates(nums: List[int]) -> int:
    write = 0
    for x in nums:
        if write < 2 or x != nums[write - 2]:
            nums[write] = x
            write += 1
    return write


if __name__ == "__main__":
    a = [1, 1, 1, 2, 2, 3]
    k = remove_duplicates(a)
    assert k == 5 and a[:k] == [1, 1, 2, 2, 3]
    b = [0, 0, 1, 1, 1, 1, 2, 3, 3]
    k = remove_duplicates(b)
    assert k == 7 and b[:k] == [0, 0, 1, 1, 2, 3, 3]
    assert remove_duplicates([]) == 0
    assert remove_duplicates([5]) == 1
    print("two_pointer_remove_duplicates_ii.py: all tests passed")
