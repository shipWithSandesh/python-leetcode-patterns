"""
Pattern: Backtracking
Problem: LeetCode 77 - Combinations  [Medium]
Link: https://leetcode.com/problems/combinations/

Question:
    Return all combinations of k numbers chosen from 1..n.

Intuition:
    Build a combination in increasing order. At each step choose the next
    number from `start..n`, recurse with start = chosen + 1 (so no repeats
    or reorderings), then undo the choice. Prune: if too few numbers remain
    to fill k slots, stop early.

When to use this pattern:
    Enumerating subsets/combinations: Subsets (LC 78), Combination Sum
    (LC 39), Letter Combinations (LC 17).

Complexity:
    Time  O(C(n, k) * k)
    Space O(k) recursion (excluding output)
"""
from typing import List


def combine(n: int, k: int) -> List[List[int]]:
    res: List[List[int]] = []
    path: List[int] = []

    def backtrack(start: int) -> None:
        if len(path) == k:
            res.append(path[:])
            return
        need = k - len(path)
        for x in range(start, n - need + 2):
            path.append(x)
            backtrack(x + 1)
            path.pop()

    backtrack(1)
    return res


if __name__ == "__main__":
    assert combine(4, 2) == [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]
    assert combine(1, 1) == [[1]]
    assert combine(3, 3) == [[1, 2, 3]]
    assert len(combine(6, 3)) == 20
    print("backtracking_combinations: all tests passed")
