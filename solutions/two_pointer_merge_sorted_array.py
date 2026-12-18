"""
Pattern: Two Pointers (merge from the back)
Problem: LeetCode 88 - Merge Sorted Array  [Easy]
Link: https://leetcode.com/problems/merge-sorted-array/

Question:
    nums1 has m real values followed by n zeros of spare room; merge sorted nums2 into nums1 in place.

Intuition:
    Merging from the front would overwrite unread values. Fill from the back instead: the largest remaining element goes into the last free slot, so no unread value is ever clobbered.

When to use this pattern:
    Merging two sorted sequences when one has spare capacity at its end.

Complexity:
    Time  O(m + n)
    Space O(1)
"""
from typing import List


def merge(nums1: List[int], m: int, nums2: List[int], n: int) -> None:
    i, j, k = m - 1, n - 1, m + n - 1
    while j >= 0:
        if i >= 0 and nums1[i] > nums2[j]:
            nums1[k] = nums1[i]
            i -= 1
        else:
            nums1[k] = nums2[j]
            j -= 1
        k -= 1


if __name__ == "__main__":
    a = [1, 2, 3, 0, 0, 0]
    merge(a, 3, [2, 5, 6], 3)
    assert a == [1, 2, 2, 3, 5, 6]
    a = [1]
    merge(a, 1, [], 0)
    assert a == [1]
    a = [0]
    merge(a, 0, [1], 1)
    assert a == [1]
    a = [4, 5, 6, 0, 0, 0]
    merge(a, 3, [1, 2, 3], 3)
    assert a == [1, 2, 3, 4, 5, 6]
    print("two_pointer_merge_sorted_array.py: all tests passed")
