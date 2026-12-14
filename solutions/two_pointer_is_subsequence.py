"""
Pattern: Two Pointers
Problem: LeetCode 392 - Is Subsequence  [Easy]
Link: https://leetcode.com/problems/is-subsequence/

Question:
    Given strings s and t, return True if s is a subsequence of t (characters in order, not necessarily contiguous).

Intuition:
    Walk through t once with a pointer into s. Each time t's character matches s[i], advance i. If i reaches len(s), every character was found in order.

When to use this pattern:
    Checking order-preserving matches between two sequences.

Complexity:
    Time O(len(t)), space O(1).
"""
def is_subsequence(s: str, t: str) -> bool:
    i = 0
    for ch in t:
        if i < len(s) and s[i] == ch:
            i += 1
    return i == len(s)


if __name__ == "__main__":
    assert is_subsequence("abc", "ahbgdc")
    assert not is_subsequence("axc", "ahbgdc")
    assert is_subsequence("", "abc")
    assert not is_subsequence("a", "")
    print("two_pointer_is_subsequence.py: all tests passed")
