"""
Pattern: Matrix (hash sets per row, column, box)
Problem: LeetCode 36 - Valid Sudoku  [Medium]
Link: https://leetcode.com/problems/valid-sudoku/

Question:
    Check a partially filled 9x9 board: no repeated digit in any row, column or 3x3 box ('.' is empty).

Intuition:
    One pass with three families of sets. The box index for (r, c) is (r // 3, c // 3). A digit already in its row, column or box set makes the board invalid.

When to use this pattern:
    Grid validation with uniqueness constraints.

Complexity:
    Time  O(81) = O(1)
    Space O(81) = O(1)
"""
from typing import List


def is_valid_sudoku(board: List[List[str]]) -> bool:
    rows = [set() for _ in range(9)]
    cols = [set() for _ in range(9)]
    boxes = [set() for _ in range(9)]
    for r in range(9):
        for c in range(9):
            d = board[r][c]
            if d == ".":
                continue
            b = (r // 3) * 3 + c // 3
            if d in rows[r] or d in cols[c] or d in boxes[b]:
                return False
            rows[r].add(d)
            cols[c].add(d)
            boxes[b].add(d)
    return True


if __name__ == "__main__":
    empty = [["."] * 9 for _ in range(9)]
    assert is_valid_sudoku(empty)
    b = [row[:] for row in empty]; b[0][0] = "5"; b[0][8] = "5"
    assert not is_valid_sudoku(b)
    b = [row[:] for row in empty]; b[0][0] = "5"; b[8][0] = "5"
    assert not is_valid_sudoku(b)
    b = [row[:] for row in empty]; b[0][0] = "5"; b[2][2] = "5"
    assert not is_valid_sudoku(b)
    b = [row[:] for row in empty]; b[0][0] = "5"; b[3][3] = "5"
    assert is_valid_sudoku(b)
    print("matrix_valid_sudoku.py: all tests passed")
