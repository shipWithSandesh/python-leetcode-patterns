"""
Pattern: Prefix Sum + Hash Map (remainders)
Problem: LeetCode 974 - Subarray Sums Divisible by K  [Medium]
Link: https://leetcode.com/problems/subarray-sums-divisible-by-k/

Question:
    Count the non-empty subarrays whose sum is divisible by k.

Intuition:
    A subarray sum(i+1..j) is divisible by k exactly when the prefix sums at
    i and j have the same remainder mod k. Count how many earlier prefixes
    share each remainder; every match is one valid subarray. Python's % is
    already non-negative, so negatives are handled. Seed remainder 0 with 1
    for subarrays starting at index 0.

When to use this pattern:
    "Count subarrays with a sum property": Subarray Sum Equals K (LC 560),
    Contiguous Array (LC 525), Continuous Subarray Sum (LC 523).

Complexity:
    Time  O(n)
    Space O(k)
"""
from collections import defaultdict
from typing import List


def subarrays_div_by_k(nums: List[int], k: int) -> int:
    counts = defaultdict(int)
    counts[0] = 1
    prefix = 0
    total = 0
    for x in nums:
        prefix = (prefix + x) % k
        total += counts[prefix]
        counts[prefix] += 1
    return total


if __name__ == "__main__":
    assert subarrays_div_by_k([4, 5, 0, -2, -3, 1], 5) == 7
    assert subarrays_div_by_k([5], 9) == 0
    assert subarrays_div_by_k([5], 5) == 1
    assert subarrays_div_by_k([-1, 2, 9], 2) == 2
    print("prefix_sum_divisible_by_k: all tests passed")
