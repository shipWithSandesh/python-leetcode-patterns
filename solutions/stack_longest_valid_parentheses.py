"""
Pattern: Stack (index stack)
Problem: LeetCode 32 - Longest Valid Parentheses  [Hard]
Link: https://leetcode.com/problems/longest-valid-parentheses/

Question:
    Given a string of '(' and ')', return the length of the longest valid (well-formed) substring.

Intuition:
    Keep a stack of indices, seeded with -1 as a base. On '(' push its index. On ')' pop; if the stack empties, push this index as the new base, otherwise the valid length is i - stack[-1].

When to use this pattern:
    Matching brackets where you also need lengths or positions of matched spans.

Complexity:
    Time  O(n)
    Space O(n)
"""
def longest_valid_parentheses(s: str) -> int:
    stack = [-1]
    best = 0
    for i, ch in enumerate(s):
        if ch == "(":
            stack.append(i)
        else:
            stack.pop()
            if not stack:
                stack.append(i)
            else:
                best = max(best, i - stack[-1])
    return best


if __name__ == "__main__":
    assert longest_valid_parentheses("(()") == 2
    assert longest_valid_parentheses(")()())") == 4
    assert longest_valid_parentheses("") == 0
    assert longest_valid_parentheses("()(())") == 6
    print("stack_longest_valid_parentheses.py: all tests passed")
