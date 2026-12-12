"""
Pattern: Greedy (collect every upward move)
Problem: LeetCode 122 - Best Time to Buy and Sell Stock II  [Medium]
Link: https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/

Question:
    Given daily prices, you may buy and sell many times (one share held at a time). Return the maximum profit.

Intuition:
    Any profitable trade can be split into daily steps. Summing every positive day-to-day difference gives the optimum, since each rise is captured independently.

When to use this pattern:
    When local optimal choices (take every gain) compose into the global optimum.

Complexity:
    Time  O(n)
    Space O(1)
"""
from typing import List


def max_profit(prices: List[int]) -> int:
    return sum(max(0, b - a) for a, b in zip(prices, prices[1:]))


if __name__ == "__main__":
    assert max_profit([7, 1, 5, 3, 6, 4]) == 7
    assert max_profit([1, 2, 3, 4, 5]) == 4
    assert max_profit([7, 6, 4, 3, 1]) == 0
    assert max_profit([5]) == 0
    print("greedy_best_time_to_buy_sell_stock_ii.py: all tests passed")
