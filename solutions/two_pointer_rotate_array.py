"""
Pattern: Two Pointers (reverse in place)
Problem: LeetCode 189 - Rotate Array  [Medium]
Link: https://leetcode.com/problems/rotate-array/

Question:
    Rotate an array to the right by k steps, in place.

Intuition:
    Reversing the whole array moves the last k elements to the front but backwards. Reverse the first k and the remaining n-k separately to restore their order. Use k %= n.

When to use this pattern:
    In-place rotations or block swaps with O(1) extra space.

Complexity:
    Time O(n), space O(1).
"""
from typing import List


def rotate(nums: List[int], k: int) -> None:
    n = len(nums)
    if n == 0:
        return
    k %= n

    def reverse(lo: int, hi: int) -> None:
        while lo < hi:
            nums[lo], nums[hi] = nums[hi], nums[lo]
            lo += 1
            hi -= 1

    reverse(0, n - 1)
    reverse(0, k - 1)
    reverse(k, n - 1)


if __name__ == "__main__":
    a = [1, 2, 3, 4, 5, 6, 7]
    rotate(a, 3)
    assert a == [5, 6, 7, 1, 2, 3, 4]
    b = [-1, -100, 3, 99]
    rotate(b, 2)
    assert b == [3, 99, -1, -100]
    c = [1, 2]
    rotate(c, 5)
    assert c == [2, 1]
    d: List[int] = []
    rotate(d, 3)
    assert d == []
    print("two_pointer_rotate_array.py: all tests passed")
