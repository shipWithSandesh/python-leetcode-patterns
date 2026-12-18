"""
Pattern: Backtracking
Problem: LeetCode 51 - N-Queens  [Hard]
Link: https://leetcode.com/problems/n-queens/

Question:
    Place n queens on an n x n board so none attack each other; return all distinct boards.

Intuition:
    Place one queen per row. Track which columns and which diagonals (row-col and row+col) are used in sets so each check is O(1). Try each column in the row, recurse, then undo the choice.

When to use this pattern:
    Constraint-satisfaction problems: build step by step, prune as soon as a constraint breaks.

Complexity:
    Time  O(n!) in the worst case, heavily pruned
    Space O(n) for recursion and sets, plus output
"""
from typing import List, Set


def solve_n_queens(n: int) -> List[List[str]]:
    res: List[List[str]] = []
    cols: Set[int] = set()
    diag: Set[int] = set()
    anti: Set[int] = set()
    placed: List[int] = []

    def go(r: int) -> None:
        if r == n:
            res.append(["." * c + "Q" + "." * (n - c - 1) for c in placed])
            return
        for c in range(n):
            if c in cols or r - c in diag or r + c in anti:
                continue
            cols.add(c); diag.add(r - c); anti.add(r + c)
            placed.append(c)
            go(r + 1)
            placed.pop()
            cols.remove(c); diag.remove(r - c); anti.remove(r + c)

    go(0)
    return res


if __name__ == "__main__":
    assert solve_n_queens(1) == [["Q"]]
    assert solve_n_queens(2) == []
    assert solve_n_queens(3) == []
    assert sorted(solve_n_queens(4)) == sorted([[".Q..", "...Q", "Q...", "..Q."], ["..Q.", "Q...", "...Q", ".Q.."]])
    assert len(solve_n_queens(6)) == 4
    assert len(solve_n_queens(8)) == 92
    print("backtracking_n_queens.py: all tests passed")
