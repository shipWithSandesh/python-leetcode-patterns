"""
Pattern: Binary Search on the Answer
Problem: LeetCode 1011 - Capacity To Ship Packages Within D Days  [Medium]
Link: https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/

Question:
    Packages with given weights must be shipped in order. Each day the ship
    carries consecutive packages up to its capacity. Return the least
    capacity that ships everything within `days` days.

Intuition:
    The answer lies between max(weights) (must fit the heaviest package) and
    sum(weights) (ship everything in one day). Feasibility is monotonic: if
    capacity c works, any larger one works. Binary search the smallest
    feasible capacity, checking each candidate with a greedy day count.

When to use this pattern:
    "Minimise the maximum": split array largest sum (LC 410), Koko eating
    bananas (LC 875), minimum days to make bouquets (LC 1482).

Complexity:
    Time  O(n log(sum - max))
    Space O(1)
"""
from typing import List


def ship_within_days(weights: List[int], days: int) -> int:
    def feasible(cap: int) -> bool:
        used, load = 1, 0
        for w in weights:
            if load + w > cap:
                used += 1
                load = 0
            load += w
        return used <= days

    low, high = max(weights), sum(weights)
    while low < high:
        mid = (low + high) // 2
        if feasible(mid):
            high = mid
        else:
            low = mid + 1
    return low


if __name__ == "__main__":
    assert ship_within_days([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5) == 15
    assert ship_within_days([3, 2, 2, 4, 1, 4], 3) == 6
    assert ship_within_days([1, 2, 3, 1, 1], 4) == 3
    assert ship_within_days([5], 1) == 5
    assert ship_within_days([2, 2, 2], 1) == 6
    print("binary_search_ship_packages: all tests passed")
