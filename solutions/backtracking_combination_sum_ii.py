"""
Pattern: Backtracking
Problem: LeetCode 40 - Combination Sum II  [Medium]
Link: https://leetcode.com/problems/combination-sum-ii/

Question:
    Find all unique combinations of candidates (each used at most once, input may have duplicates) summing to target.

Intuition:
    Sort so duplicates are adjacent. Do DFS choosing from index i onward, moving to i+1 after each pick (single use). To avoid duplicate combinations, skip a value at the same depth if it equals the previous one. Stop early when a candidate exceeds the remaining sum.

When to use this pattern:
    Enumerating subsets with constraints and duplicate inputs.

Complexity:
    Time O(2^n), space O(n) recursion.
"""
from typing import List


def combination_sum2(candidates: List[int], target: int) -> List[List[int]]:
    candidates.sort()
    res: List[List[int]] = []
    path: List[int] = []

    def dfs(start: int, remaining: int) -> None:
        if remaining == 0:
            res.append(path[:])
            return
        for i in range(start, len(candidates)):
            if i > start and candidates[i] == candidates[i - 1]:
                continue
            if candidates[i] > remaining:
                break
            path.append(candidates[i])
            dfs(i + 1, remaining - candidates[i])
            path.pop()

    dfs(0, target)
    return res


if __name__ == "__main__":
    out = combination_sum2([10, 1, 2, 7, 6, 1, 5], 8)
    assert sorted(out) == [[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]]
    assert combination_sum2([2, 5, 2, 1, 2], 5) == [[1, 2, 2], [5]]
    assert combination_sum2([2], 1) == []
    assert combination_sum2([1], 1) == [[1]]
    print("backtracking_combination_sum_ii.py: all tests passed")
