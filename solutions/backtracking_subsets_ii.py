"""
Pattern: Backtracking (skip duplicates)
Problem: LeetCode 90 - Subsets II  [Medium]
Link: https://leetcode.com/problems/subsets-ii/

Question:
    nums may contain duplicates. Return all possible subsets without
    duplicate subsets.

Intuition:
    Sort so equal numbers are adjacent. Backtrack like Subsets (LC 78), but
    inside one loop level skip a number equal to the previous one at that
    level (i > start and nums[i] == nums[i-1]). That way each distinct
    multiset is generated exactly once.

When to use this pattern:
    Enumeration where the input has repeats: Combination Sum II (LC 40),
    Permutations II (LC 47).

Complexity:
    Time  O(n * 2^n)
    Space O(n) recursion (excluding output)
"""
from typing import List


def subsets_with_dup(nums: List[int]) -> List[List[int]]:
    nums = sorted(nums)
    res: List[List[int]] = []
    path: List[int] = []

    def backtrack(start: int) -> None:
        res.append(path[:])
        for i in range(start, len(nums)):
            if i > start and nums[i] == nums[i - 1]:
                continue
            path.append(nums[i])
            backtrack(i + 1)
            path.pop()

    backtrack(0)
    return res


if __name__ == "__main__":
    out = subsets_with_dup([1, 2, 2])
    assert sorted(out) == sorted([[], [1], [1, 2], [1, 2, 2], [2], [2, 2]])
    assert subsets_with_dup([0]) == [[], [0]]
    assert len(subsets_with_dup([4, 4, 4, 1, 4])) == 10
    assert subsets_with_dup([]) == [[]]
    print("backtracking_subsets_ii: all tests passed")
