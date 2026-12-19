"""
Pattern: String / Greedy
Problem: LeetCode 12 - Integer to Roman  [Medium]
Link: https://leetcode.com/problems/integer-to-roman/

Question:
    Convert an integer in [1, 3999] to a Roman numeral.

Intuition:
    Greedy over a table of values sorted descending, including the subtractive pairs (900, 400, 90, 40, 9, 4). Repeatedly take the largest value that fits.

When to use this pattern:
    Greedy conversion where the denominations form a canonical system.

Complexity:
    Time  O(1) (bounded input)
    Space O(1)
"""
TABLE = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"),
         (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]


def int_to_roman(num: int) -> str:
    out = []
    for value, sym in TABLE:
        count, num = divmod(num, value)
        out.append(sym * count)
    return "".join(out)


if __name__ == "__main__":
    assert int_to_roman(3749) == "MMMDCCXLIX"
    assert int_to_roman(58) == "LVIII"
    assert int_to_roman(1994) == "MCMXCIV"
    assert int_to_roman(1) == "I"
    assert int_to_roman(3999) == "MMMCMXCIX"
    print("string_integer_to_roman.py: all tests passed")
