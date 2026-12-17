"""
Pattern: Bit Manipulation (shift and build)
Problem: LeetCode 190 - Reverse Bits  [Easy]
Link: https://leetcode.com/problems/reverse-bits/

Question:
    Reverse the bits of a 32-bit unsigned integer.

Intuition:
    Repeat 32 times: shift the result left by one, append the lowest bit of
    n (n & 1), then shift n right. The first bit read ends up as the highest.

When to use this pattern:
    Bit-level rearrangement; also Number of 1 Bits, Hamming Distance.

Complexity:
    Time  O(32) = O(1)
    Space O(1)
"""


def reverse_bits(n: int) -> int:
    result = 0
    for _ in range(32):
        result = (result << 1) | (n & 1)
        n >>= 1
    return result


if __name__ == "__main__":
    assert reverse_bits(0b00000010100101000001111010011100) == 0b00111001011110000010100101000000
    assert reverse_bits(0) == 0
    assert reverse_bits(1) == 1 << 31
    assert reverse_bits(0xFFFFFFFF) == 0xFFFFFFFF
    print("bit_manipulation_reverse_bits.py: all tests passed")
