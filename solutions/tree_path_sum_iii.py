"""
Pattern: Trees + Prefix Sum
Problem: LeetCode 437 - Path Sum III  [Medium]
Link: https://leetcode.com/problems/path-sum-iii/

Question:
    Count downward paths (not necessarily starting at root or ending at a leaf) whose values sum to targetSum.

Intuition:
    Same trick as Subarray Sum Equals K, applied on root-to-node paths. Keep a hash map of prefix sums seen on the current path. At a node with running sum S, the number of paths ending here is count[S - target]. Undo the count when backtracking.

When to use this pattern:
    Path sums in trees/arrays without fixed endpoints.

Complexity:
    Time O(n), space O(h).
"""
from collections import defaultdict
from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left: "Optional[TreeNode]" = None, right: "Optional[TreeNode]" = None):
        self.val = val
        self.left = left
        self.right = right


def path_sum(root: Optional[TreeNode], target_sum: int) -> int:
    seen = defaultdict(int)
    seen[0] = 1

    def dfs(n: Optional[TreeNode], cur: int) -> int:
        if not n:
            return 0
        cur += n.val
        total = seen[cur - target_sum]
        seen[cur] += 1
        total += dfs(n.left, cur) + dfs(n.right, cur)
        seen[cur] -= 1
        return total

    return dfs(root, 0)


if __name__ == "__main__":
    t = TreeNode(10, TreeNode(5, TreeNode(3, TreeNode(3), TreeNode(-2)), TreeNode(2, None, TreeNode(1))),
                 TreeNode(-3, None, TreeNode(11)))
    assert path_sum(t, 8) == 3
    assert path_sum(None, 0) == 0
    assert path_sum(TreeNode(1), 1) == 1
    assert path_sum(TreeNode(1, TreeNode(-1)), 0) == 1
    print("tree_path_sum_iii.py: all tests passed")
