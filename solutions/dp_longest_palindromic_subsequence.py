"""
Pattern: Dynamic Programming (interval / 2D)
Problem: LeetCode 516 - Longest Palindromic Subsequence  [Medium]
Link: https://leetcode.com/problems/longest-palindromic-subsequence/

Question:
    Return the length of the longest palindromic subsequence of string s.

Intuition:
    Let dp[i][j] be the answer for s[i..j]. If s[i] == s[j], both ends join
    the palindrome: dp[i][j] = dp[i+1][j-1] + 2. Otherwise drop one end:
    max(dp[i+1][j], dp[i][j-1]). Single characters are 1. Fill i from the
    end so smaller intervals are ready first.

When to use this pattern:
    Problems about subsequences inside a range of one string: palindromic
    substrings (LC 647), min insertions to make palindrome (LC 1312).

Complexity:
    Time  O(n^2)
    Space O(n)  - only the previous row is kept
"""


def longest_palindrome_subseq(s: str) -> int:
    n = len(s)
    if n == 0:
        return 0
    prev = [0] * n          # dp[i+1][*]
    for i in range(n - 1, -1, -1):
        cur = [0] * n
        cur[i] = 1
        for j in range(i + 1, n):
            if s[i] == s[j]:
                cur[j] = prev[j - 1] + 2
            else:
                cur[j] = max(prev[j], cur[j - 1])
        prev = cur
    return prev[n - 1]


if __name__ == "__main__":
    assert longest_palindrome_subseq("bbbab") == 4
    assert longest_palindrome_subseq("cbbd") == 2
    assert longest_palindrome_subseq("a") == 1
    assert longest_palindrome_subseq("abcde") == 1
    assert longest_palindrome_subseq("") == 0
    print("dp_longest_palindromic_subsequence: all tests passed")
