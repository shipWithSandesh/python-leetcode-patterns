"""
Pattern: Math / Binary Exponentiation
Problem: LeetCode 50 - Pow(x, n)  [Medium]
Link: https://leetcode.com/problems/powx-n/

Question:
    Compute x raised to the integer power n (n may be negative).

Intuition:
    Squaring halves the exponent: x^n = (x^(n/2))^2, times x if n is odd. That needs only log n multiplications. For negative n, compute with |n| and invert. Iteratively, walk the bits of n and multiply the result whenever a bit is set.

When to use this pattern:
    Repeated-operation problems (powers, matrix powers, modular exponent) where the exponent is huge.

Complexity:
    Time  O(log n)
    Space O(1)
"""
def my_pow(x: float, n: int) -> float:
    if n < 0:
        x, n = 1 / x, -n
    result = 1.0
    while n:
        if n & 1:
            result *= x
        x *= x
        n >>= 1
    return result


if __name__ == "__main__":
    assert abs(my_pow(2.0, 10) - 1024.0) < 1e-9
    assert abs(my_pow(2.1, 3) - 9.261) < 1e-9
    assert abs(my_pow(2.0, -2) - 0.25) < 1e-9
    assert my_pow(5.0, 0) == 1.0
    assert my_pow(1.0, -2147483648) == 1.0
    print("math_pow_x_n.py: all tests passed")
