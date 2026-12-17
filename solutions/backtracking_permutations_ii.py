"""
Pattern: Backtracking (skip duplicates)
Problem: LeetCode 47 - Permutations II  [Medium]
Link: https://leetcode.com/problems/permutations-ii/

Question:
    Given nums that may contain duplicates, return all unique permutations.

Intuition:
    Sort, then build the permutation position by position with a used[] array.
    To avoid duplicates, skip nums[i] if it equals nums[i-1] and nums[i-1] is
    not currently used: that means a twin was already tried at this level.

When to use this pattern:
    Enumerating arrangements when the input has repeated values.

Complexity:
    Time  O(n * n!)
    Space O(n) recursion (excluding output)
"""
from typing import List


def permute_unique(nums: List[int]) -> List[List[int]]:
    nums = sorted(nums)
    n = len(nums)
    used = [False] * n
    path: List[int] = []
    out: List[List[int]] = []

    def dfs() -> None:
        if len(path) == n:
            out.append(path[:])
            return
        for i in range(n):
            if used[i]:
                continue
            if i > 0 and nums[i] == nums[i - 1] and not used[i - 1]:
                continue
            used[i] = True
            path.append(nums[i])
            dfs()
            path.pop()
            used[i] = False

    dfs()
    return out


if __name__ == "__main__":
    assert sorted(permute_unique([1, 1, 2])) == [[1, 1, 2], [1, 2, 1], [2, 1, 1]]
    assert len(permute_unique([1, 2, 3])) == 6
    assert permute_unique([1]) == [[1]]
    assert permute_unique([2, 2, 2]) == [[2, 2, 2]]
    print("backtracking_permutations_ii.py: all tests passed")
