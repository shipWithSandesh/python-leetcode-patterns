"""
Pattern: Sliding Window (fixed size)
Problem: LeetCode 438 - Find All Anagrams in a String  [Medium]
Link: https://leetcode.com/problems/find-all-anagrams-in-a-string/

Question:
    Return all start indices of substrings of s that are anagrams of p.

Intuition:
    An anagram of p has length len(p) and the same letter counts. Slide a window of that length over s, adding the entering char and removing the leaving char from a count table, and compare counts each step. Tracking how many letters currently match makes each step O(1).

When to use this pattern:
    Fixed-length substring questions about character frequencies.

Complexity:
    Time O(n), space O(1) (26 letters).
"""
from collections import Counter
from typing import List


def find_anagrams(s: str, p: str) -> List[int]:
    k = len(p)
    if k > len(s):
        return []
    need = Counter(p)
    window = Counter(s[:k])
    res = [0] if window == need else []
    for i in range(k, len(s)):
        window[s[i]] += 1
        out = s[i - k]
        window[out] -= 1
        if window[out] == 0:
            del window[out]
        if window == need:
            res.append(i - k + 1)
    return res


if __name__ == "__main__":
    assert find_anagrams("cbaebabacd", "abc") == [0, 6]
    assert find_anagrams("abab", "ab") == [0, 1, 2]
    assert find_anagrams("a", "ab") == []
    assert find_anagrams("aa", "a") == [0, 1]
    print("sliding_window_find_anagrams.py: all tests passed")
