"""
Pattern: Fast & Slow Pointers (cycle in an implicit list)
Problem: LeetCode 287 - Find the Duplicate Number  [Medium]
Link: https://leetcode.com/problems/find-the-duplicate-number/

Question:
    nums has n+1 integers in [1, n] with exactly one repeated value. Find it
    without modifying nums and using O(1) extra space.

Intuition:
    Treat i -> nums[i] as a linked list. Because values are in [1, n] and one
    repeats, two indices point to the same next node: a cycle exists and its
    entrance is the duplicate. Floyd: meet inside the cycle, then restart one
    pointer from 0; moving both one step at a time they meet at the entrance.

When to use this pattern:
    Array values act as pointers; cycle detection / entrance (LC 142).

Complexity:
    Time  O(n)
    Space O(1)
"""
from typing import List


def find_duplicate(nums: List[int]) -> int:
    slow = fast = 0
    while True:
        slow = nums[slow]
        fast = nums[nums[fast]]
        if slow == fast:
            break
    slow = 0
    while slow != fast:
        slow = nums[slow]
        fast = nums[fast]
    return slow


if __name__ == "__main__":
    assert find_duplicate([1, 3, 4, 2, 2]) == 2
    assert find_duplicate([3, 1, 3, 4, 2]) == 3
    assert find_duplicate([1, 1]) == 1
    assert find_duplicate([2, 2, 2, 2, 2]) == 2
    assert find_duplicate([1, 4, 4, 2, 4]) == 4
    print("fast_slow_pointers_find_duplicate.py: all tests passed")
