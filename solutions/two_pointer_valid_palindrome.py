"""
Pattern: Two Pointers
Problem: LeetCode 125 - Valid Palindrome  [Easy]
Link: https://leetcode.com/problems/valid-palindrome/

Question:
    Return True if s reads the same forwards and backwards after lowercasing and keeping only alphanumeric characters.

Intuition:
    Put one pointer at each end, skip non-alphanumeric characters, and compare the lowercase characters. Move inward until they cross. No cleaned copy is needed.

When to use this pattern:
    Symmetry checks on arrays/strings where you can compare from both ends.

Complexity:
    Time O(n), space O(1).
"""


def is_palindrome(s: str) -> bool:
    l, r = 0, len(s) - 1
    while l < r:
        while l < r and not s[l].isalnum():
            l += 1
        while l < r and not s[r].isalnum():
            r -= 1
        if s[l].lower() != s[r].lower():
            return False
        l += 1
        r -= 1
    return True


if __name__ == "__main__":
    assert is_palindrome("A man, a plan, a canal: Panama")
    assert not is_palindrome("race a car")
    assert is_palindrome(" ")
    assert is_palindrome("")
    assert not is_palindrome("0P")
    print("two_pointer_valid_palindrome.py: all tests passed")
