"""
Pattern: Dynamic Programming (2D, string matching)
Problem: LeetCode 44 - Wildcard Matching  [Hard]
Link: https://leetcode.com/problems/wildcard-matching/

Question:
    Match string s against pattern p where '?' matches any one char and '*' matches any sequence (including empty).

Intuition:
    dp[i][j] = does s[:i] match p[:j]. For '*': it matches empty (dp[i][j-1]) or consumes one more char (dp[i-1][j]). For '?' or an equal char: dp[i-1][j-1]. A leading run of '*' matches the empty string.

When to use this pattern:
    Two-sequence matching where each state depends on neighbouring prefixes.

Complexity:
    Time  O(m*n)
    Space O(m*n)
"""
def is_match(s: str, p: str) -> bool:
    m, n = len(s), len(p)
    dp = [[False] * (n + 1) for _ in range(m + 1)]
    dp[0][0] = True
    for j in range(1, n + 1):
        if p[j - 1] == "*":
            dp[0][j] = dp[0][j - 1]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if p[j - 1] == "*":
                dp[i][j] = dp[i][j - 1] or dp[i - 1][j]
            elif p[j - 1] == "?" or p[j - 1] == s[i - 1]:
                dp[i][j] = dp[i - 1][j - 1]
    return dp[m][n]


if __name__ == "__main__":
    assert not is_match("aa", "a")
    assert is_match("aa", "*")
    assert not is_match("cb", "?a")
    assert is_match("adceb", "*a*b")
    assert is_match("", "***")
    assert not is_match("acdcb", "a*c?b")
    print("dp_wildcard_matching.py: all tests passed")
