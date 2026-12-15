"""
Pattern: String
Problem: LeetCode 14 - Longest Common Prefix  [Easy]
Link: https://leetcode.com/problems/longest-common-prefix/

Question:
    Return the longest common prefix of an array of strings, or '' if none.

Intuition:
    The prefix cannot be longer than the shortest string. Compare column by column and stop at the first mismatch (sorting min/max strings also works).

When to use this pattern:
    Comparing many strings character by character; tries solve the repeated-query version.

Complexity:
    Time O(total characters), Space O(1)
"""
from typing import List


def longest_common_prefix(strs: List[str]) -> str:
    if not strs:
        return ""
    lo, hi = min(strs), max(strs)
    i = 0
    while i < len(lo) and lo[i] == hi[i]:
        i += 1
    return lo[:i]


if __name__ == "__main__":
    assert longest_common_prefix(["flower", "flow", "flight"]) == "fl"
    assert longest_common_prefix(["dog", "racecar", "car"]) == ""
    assert longest_common_prefix(["a"]) == "a"
    assert longest_common_prefix(["", "b"]) == ""
    assert longest_common_prefix(["abc", "abc"]) == "abc"
    print("string_longest_common_prefix.py: all tests passed")
