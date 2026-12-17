"""
Pattern: String (simulate row assignment)
Problem: LeetCode 6 - Zigzag Conversion  [Medium]
Link: https://leetcode.com/problems/zigzag-conversion/

Question:
    Write s in a zigzag pattern on numRows rows, then read it row by row.

Intuition:
    Walk through s, dropping each character in the current row. The row index
    bounces: it goes down to the last row, then up to row 0, and so on. Keep
    a direction flag that flips at the top and bottom rows.

When to use this pattern:
    Index-bouncing / simulation problems on strings where the position
    follows a periodic rule.

Complexity:
    Time  O(n)
    Space O(n)
"""


def convert(s: str, numRows: int) -> str:
    if numRows == 1 or numRows >= len(s):
        return s
    rows = [[] for _ in range(numRows)]
    r, step = 0, 1
    for ch in s:
        rows[r].append(ch)
        if r == 0:
            step = 1
        elif r == numRows - 1:
            step = -1
        r += step
    return "".join("".join(row) for row in rows)


if __name__ == "__main__":
    assert convert("PAYPALISHIRING", 3) == "PAHNAPLSIIGYIR"
    assert convert("PAYPALISHIRING", 4) == "PINALSIGYAHRPI"
    assert convert("A", 1) == "A"
    assert convert("AB", 1) == "AB"
    assert convert("ABC", 5) == "ABC"
    print("string_zigzag_conversion.py: all tests passed")
