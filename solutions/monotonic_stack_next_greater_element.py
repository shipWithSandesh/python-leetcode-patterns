"""
Pattern: Monotonic Stack
Problem: LeetCode 496 - Next Greater Element I  [Easy]
Link: https://leetcode.com/problems/next-greater-element-i/

Question:
    For each element of nums1 (a subset of nums2), find the first greater element to its right in nums2, or -1.

Intuition:
    Scan nums2 keeping a stack of values still waiting for a greater element, in decreasing order. When a bigger value arrives, it is the answer for everything it pops. Store answers in a map for nums1 lookups.

When to use this pattern:
    Next greater/smaller element questions.

Complexity:
    Time O(n + m), space O(n).
"""
from typing import List


def next_greater_element(nums1: List[int], nums2: List[int]) -> List[int]:
    answer = {}
    stack: List[int] = []
    for x in nums2:
        while stack and stack[-1] < x:
            answer[stack.pop()] = x
        stack.append(x)
    return [answer.get(x, -1) for x in nums1]


if __name__ == "__main__":
    assert next_greater_element([4, 1, 2], [1, 3, 4, 2]) == [-1, 3, -1]
    assert next_greater_element([2, 4], [1, 2, 3, 4]) == [3, -1]
    assert next_greater_element([], [1]) == []
    print("monotonic_stack_next_greater_element.py: all tests passed")
