"""
Pattern: Sliding Window (fixed size)
Problem: LeetCode 567 - Permutation in String  [Medium]
Link: https://leetcode.com/problems/permutation-in-string/

Question:
    Return True if s2 contains a permutation of s1 as a substring.

Intuition:
    A permutation of s1 has the same letter counts as s1. Slide a window of length len(s1) over s2, updating counts as one letter enters and one leaves, and compare counts.

When to use this pattern:
    Anagram or permutation matching in a fixed-length window.

Complexity:
    Time O(n * 26) (O(n) with a match counter), space O(1).
"""
from collections import Counter


def check_inclusion(s1: str, s2: str) -> bool:
    k = len(s1)
    if k > len(s2):
        return False
    need = Counter(s1)
    window = Counter(s2[:k])
    if window == need:
        return True
    for i in range(k, len(s2)):
        window[s2[i]] += 1
        out = s2[i - k]
        window[out] -= 1
        if window[out] == 0:
            del window[out]
        if window == need:
            return True
    return False


if __name__ == "__main__":
    assert check_inclusion("ab", "eidbaooo")
    assert not check_inclusion("ab", "eidboaoo")
    assert not check_inclusion("abc", "ab")
    assert check_inclusion("a", "a")
    print("sliding_window_permutation_in_string.py: all tests passed")
