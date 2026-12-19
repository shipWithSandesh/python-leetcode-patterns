"""
Pattern: Math (digit manipulation)
Problem: LeetCode 7 - Reverse Integer  [Medium]
Link: https://leetcode.com/problems/reverse-integer/

Question:
    Reverse the digits of a signed 32-bit integer; return 0 if the result overflows.

Intuition:
    Pop digits with divmod and push them onto a result. Work on the absolute value to avoid language-specific negative modulo, then reapply the sign and check the 32-bit range at the end (Python ints do not overflow).

When to use this pattern:
    Digit-by-digit number problems: reverse, palindrome number, sum of digits.

Complexity:
    Time  O(log10 n)
    Space O(1)
"""
def reverse(x: int) -> int:
    sign = -1 if x < 0 else 1
    n, res = abs(x), 0
    while n:
        n, d = divmod(n, 10)
        res = res * 10 + d
    res *= sign
    return res if -(2**31) <= res <= 2**31 - 1 else 0


if __name__ == "__main__":
    assert reverse(123) == 321
    assert reverse(-123) == -321
    assert reverse(120) == 21
    assert reverse(0) == 0
    assert reverse(1534236469) == 0
    print("math_reverse_integer.py: all tests passed")
