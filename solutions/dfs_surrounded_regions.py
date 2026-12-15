"""
Pattern: DFS (border flood fill)
Problem: LeetCode 130 - Surrounded Regions  [Medium]
Link: https://leetcode.com/problems/surrounded-regions/

Question:
    Flip every 'O' region that is fully surrounded by 'X' into 'X'. Regions touching the border stay.

Intuition:
    Reverse the thinking: flood-fill from border 'O's and mark them safe. Everything else that is 'O' is surrounded and gets flipped.

When to use this pattern:
    Connectivity questions anchored to a boundary: Pacific Atlantic (LC 417), Number of Enclaves.

Complexity:
    Time O(m*n), Space O(m*n) recursion/stack
"""
from typing import List


def solve(board: List[List[str]]) -> None:
    if not board:
        return
    m, n = len(board), len(board[0])
    stack = [(r, c) for r in range(m) for c in range(n)
             if (r in (0, m - 1) or c in (0, n - 1)) and board[r][c] == "O"]
    while stack:
        r, c = stack.pop()
        if 0 <= r < m and 0 <= c < n and board[r][c] == "O":
            board[r][c] = "S"
            stack.extend([(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)])
    for r in range(m):
        for c in range(n):
            board[r][c] = "O" if board[r][c] == "S" else ("X" if board[r][c] == "O" else board[r][c])


if __name__ == "__main__":
    b = [list("XXXX"), list("XOOX"), list("XXOX"), list("XOXX")]
    solve(b)
    assert b == [list("XXXX"), list("XXXX"), list("XXXX"), list("XOXX")]
    b = [["X"]]
    solve(b)
    assert b == [["X"]]
    b = [["O", "O"], ["O", "O"]]
    solve(b)
    assert b == [["O", "O"], ["O", "O"]]
    print("dfs_surrounded_regions.py: all tests passed")
