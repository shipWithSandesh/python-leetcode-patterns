"""
Pattern: Greedy (BFS-like windows)
Problem: LeetCode 45 - Jump Game II  [Medium]
Link: https://leetcode.com/problems/jump-game-ii/

Question:
    Each nums[i] is the max jump length from i. Return the minimum number of jumps to reach the last index (always reachable).

Intuition:
    Think of it as BFS levels over indices. Track the farthest index reachable with the current number of jumps. When you pass the end of the current window, you must jump again, and the new window ends at the farthest point seen.

When to use this pattern:
    Minimum steps/jumps problems where reachable ranges are contiguous.

Complexity:
    Time  O(n)
    Space O(1)
"""
from typing import List


def jump(nums: List[int]) -> int:
    jumps = cur_end = farthest = 0
    for i in range(len(nums) - 1):
        farthest = max(farthest, i + nums[i])
        if i == cur_end:
            jumps += 1
            cur_end = farthest
    return jumps


if __name__ == "__main__":
    assert jump([2, 3, 1, 1, 4]) == 2
    assert jump([2, 3, 0, 1, 4]) == 2
    assert jump([0]) == 0
    assert jump([1, 1, 1, 1]) == 3
    print("greedy_jump_game_ii.py: all tests passed")
