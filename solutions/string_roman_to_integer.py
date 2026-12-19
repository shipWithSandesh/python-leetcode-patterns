"""
Pattern: String / Hash Map
Problem: LeetCode 13 - Roman to Integer  [Easy]
Link: https://leetcode.com/problems/roman-to-integer/

Question:
    Convert a Roman numeral string to an integer.

Intuition:
    Map each symbol to its value. Scan left to right: if a symbol is smaller than the next one it is subtractive (IV = 4), so subtract it; otherwise add it.

When to use this pattern:
    Parsing with local look-ahead rules.

Complexity:
    Time  O(n)
    Space O(1)
"""
from typing import Dict

VALUES: Dict[str, int] = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def roman_to_int(s: str) -> int:
    total = 0
    for i, ch in enumerate(s):
        v = VALUES[ch]
        if i + 1 < len(s) and v < VALUES[s[i + 1]]:
            total -= v
        else:
            total += v
    return total


if __name__ == "__main__":
    assert roman_to_int("III") == 3
    assert roman_to_int("LVIII") == 58
    assert roman_to_int("MCMXCIV") == 1994
    assert roman_to_int("IV") == 4
    print("string_roman_to_integer.py: all tests passed")
