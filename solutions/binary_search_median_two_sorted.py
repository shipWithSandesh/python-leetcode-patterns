"""
Pattern: Binary Search (on partition)
Problem: LeetCode 4 - Median of Two Sorted Arrays  [Hard]
Link: https://leetcode.com/problems/median-of-two-sorted-arrays/

Question:
    Given two sorted arrays, return the median of their combined elements in O(log(min(m,n))).

Intuition:
    Binary search how many elements the smaller array contributes to the left half. A partition is correct when each left max is <= the other side's right min.

When to use this pattern:
    Searching for a split point/answer in sorted data where a monotone check exists.

Complexity:
    Time O(log(min(m, n))), Space O(1)
"""
from typing import List


def find_median_sorted_arrays(a: List[int], b: List[int]) -> float:
    if len(a) > len(b):
        a, b = b, a
    m, n = len(a), len(b)
    half = (m + n + 1) // 2
    lo, hi = 0, m
    inf = float("inf")
    while lo <= hi:
        i = (lo + hi) // 2
        j = half - i
        a_l = a[i - 1] if i > 0 else -inf
        a_r = a[i] if i < m else inf
        b_l = b[j - 1] if j > 0 else -inf
        b_r = b[j] if j < n else inf
        if a_l <= b_r and b_l <= a_r:
            if (m + n) % 2:
                return float(max(a_l, b_l))
            return (max(a_l, b_l) + min(a_r, b_r)) / 2
        if a_l > b_r:
            hi = i - 1
        else:
            lo = i + 1
    raise ValueError("inputs must be sorted")


if __name__ == "__main__":
    assert find_median_sorted_arrays([1, 3], [2]) == 2.0
    assert find_median_sorted_arrays([1, 2], [3, 4]) == 2.5
    assert find_median_sorted_arrays([], [1]) == 1.0
    assert find_median_sorted_arrays([0, 0], [0, 0]) == 0.0
    print("binary_search_median_two_sorted.py: all tests passed")
