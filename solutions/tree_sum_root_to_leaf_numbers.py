"""
Pattern: Trees (DFS with state)
Problem: LeetCode 129 - Sum Root to Leaf Numbers  [Medium]
Link: https://leetcode.com/problems/sum-root-to-leaf-numbers/

Question:
    Each root-to-leaf path of digits forms a number; return the sum of all such numbers.

Intuition:
    Carry the number built so far down the recursion: cur = cur*10 + node.val. At a leaf return cur; otherwise return the sum from both children.

When to use this pattern:
    Top-down DFS where the path so far affects the answer at the leaves.

Complexity:
    Time  O(n)
    Space O(h)
"""
from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left: "Optional[TreeNode]" = None, right: "Optional[TreeNode]" = None):
        self.val = val
        self.left = left
        self.right = right


def sum_numbers(root: Optional[TreeNode]) -> int:
    def dfs(node: Optional[TreeNode], cur: int) -> int:
        if node is None:
            return 0
        cur = cur * 10 + node.val
        if node.left is None and node.right is None:
            return cur
        return dfs(node.left, cur) + dfs(node.right, cur)

    return dfs(root, 0)


if __name__ == "__main__":
    assert sum_numbers(TreeNode(1, TreeNode(2), TreeNode(3))) == 25
    t = TreeNode(4, TreeNode(9, TreeNode(5), TreeNode(1)), TreeNode(0))
    assert sum_numbers(t) == 1026
    assert sum_numbers(None) == 0
    assert sum_numbers(TreeNode(7)) == 7
    print("tree_sum_root_to_leaf_numbers.py: all tests passed")
