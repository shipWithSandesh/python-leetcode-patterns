"""
Pattern: Greedy
Problem: LeetCode 134 - Gas Station  [Medium]
Link: https://leetcode.com/problems/gas-station/

Question:
    Circular route with gas[i] and cost[i]; return the starting index that completes the loop, or -1.

Intuition:
    If total gas < total cost it is impossible. Otherwise, whenever the running tank goes negative, no start up to here works, so restart from the next station.

When to use this pattern:
    Circular/prefix-balance problems where a failure rules out a whole range of starts.

Complexity:
    Time O(n), Space O(1)
"""
from typing import List


def can_complete_circuit(gas: List[int], cost: List[int]) -> int:
    if sum(gas) < sum(cost):
        return -1
    tank = start = 0
    for i in range(len(gas)):
        tank += gas[i] - cost[i]
        if tank < 0:
            tank = 0
            start = i + 1
    return start


if __name__ == "__main__":
    assert can_complete_circuit([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]) == 3
    assert can_complete_circuit([2, 3, 4], [3, 4, 3]) == -1
    assert can_complete_circuit([5], [4]) == 0
    assert can_complete_circuit([3, 1, 1], [1, 2, 2]) == 0
    print("greedy_gas_station.py: all tests passed")
