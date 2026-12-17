"""
Pattern: String (grade-school arithmetic)
Problem: LeetCode 43 - Multiply Strings  [Medium]
Link: https://leetcode.com/problems/multiply-strings/

Question:
    Multiply two non-negative integers given as strings, returning a string,
    without converting the whole strings to integers.

Intuition:
    Multiply like on paper. Digit i of num1 times digit j of num2 contributes
    to positions i+j (carry) and i+j+1 (digit) of the result array of length
    m+n. Process from the right, add into the slot, and push the carry left.

When to use this pattern:
    Big-number arithmetic on strings: Add Strings, Add Binary, Plus One.

Complexity:
    Time  O(m * n)
    Space O(m + n)
"""


def multiply(num1: str, num2: str) -> str:
    if num1 == "0" or num2 == "0":
        return "0"
    m, n = len(num1), len(num2)
    res = [0] * (m + n)
    for i in range(m - 1, -1, -1):
        for j in range(n - 1, -1, -1):
            total = int(num1[i]) * int(num2[j]) + res[i + j + 1]
            res[i + j + 1] = total % 10
            res[i + j] += total // 10
    start = 0
    while start < len(res) - 1 and res[start] == 0:
        start += 1
    return "".join(map(str, res[start:]))


if __name__ == "__main__":
    assert multiply("2", "3") == "6"
    assert multiply("123", "456") == "56088"
    assert multiply("0", "9999") == "0"
    assert multiply("999", "999") == str(999 * 999)
    assert multiply("1", "1") == "1"
    print("string_multiply_strings.py: all tests passed")
