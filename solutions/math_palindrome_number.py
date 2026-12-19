"""
Pattern: Math (digit manipulation)
Problem: LeetCode 9 - Palindrome Number  [Easy]
Link: https://leetcode.com/problems/palindrome-number/

Question:
    Return whether an integer reads the same forwards and backwards, without converting to a string.

Intuition:
    Negative numbers and numbers ending in 0 (except 0) can never be palindromes. Reverse only the second half of the digits; when the reversed half is >= the remaining first half we are at the middle. Compare the halves (dropping the middle digit for odd lengths).

When to use this pattern:
    Checking symmetry of digits while avoiding extra space or overflow.

Complexity:
    Time  O(log10 n)
    Space O(1)
"""
def is_palindrome(x: int) -> bool:
    if x < 0 or (x % 10 == 0 and x != 0):
        return False
    half = 0
    while x > half:
        x, d = divmod(x, 10)
        half = half * 10 + d
    return x == half or x == half // 10


if __name__ == "__main__":
    assert is_palindrome(121)
    assert not is_palindrome(-121)
    assert not is_palindrome(10)
    assert is_palindrome(0)
    assert is_palindrome(1221)
    assert not is_palindrome(123)
    print("math_palindrome_number.py: all tests passed")
