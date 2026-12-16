"""
Pattern: Binary Search (first True)
Problem: LeetCode 278 - First Bad Version  [Easy]
Link: https://leetcode.com/problems/first-bad-version/

Question:
    Versions 1..n; once a version is bad, all later ones are bad. Using the
    API is_bad(v), find the first bad version with the fewest calls.

Intuition:
    The sequence is False...False True...True. Binary search for the
    boundary: if mid is bad, the answer is mid or earlier (hi = mid); else
    it is later (lo = mid + 1). Stop when lo == hi.

When to use this pattern:
    Any monotonic predicate: search insert position (LC 35), first/last
    position (LC 34), Koko bananas (LC 875).

Complexity:
    Time  O(log n)
    Space O(1)
"""
from typing import Callable


def first_bad_version(n: int, is_bad: Callable[[int], bool]) -> int:
    lo, hi = 1, n
    while lo < hi:
        mid = lo + (hi - lo) // 2
        if is_bad(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


if __name__ == "__main__":
    assert first_bad_version(5, lambda v: v >= 4) == 4
    assert first_bad_version(1, lambda v: v >= 1) == 1
    assert first_bad_version(10, lambda v: v >= 1) == 1
    assert first_bad_version(10, lambda v: v >= 10) == 10
    print("binary_search_first_bad_version: all tests passed")
