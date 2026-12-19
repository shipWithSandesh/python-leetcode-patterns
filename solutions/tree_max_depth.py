"""
Pattern: Trees (DFS recursion)
Problem: LeetCode 104 - Maximum Depth of Binary Tree  [Easy]
Link: https://leetcode.com/problems/maximum-depth-of-binary-tree/

Question:
    Return the number of nodes along the longest root-to-leaf path.

Intuition:
    The depth of a tree is 1 + max(depth(left), depth(right)); an empty tree has depth 0. This post-order recursion is the template for most tree problems.

When to use this pattern:
    Any question answerable by combining results of the left and right subtrees.

Complexity:
    Time  O(n)
    Space O(h) recursion stack
"""
from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left: "Optional[TreeNode]" = None, right: "Optional[TreeNode]" = None):
        self.val = val
        self.left = left
        self.right = right


def max_depth(root: Optional[TreeNode]) -> int:
    if root is None:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))


if __name__ == "__main__":
    assert max_depth(None) == 0
    assert max_depth(TreeNode(1)) == 1
    t = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    assert max_depth(t) == 3
    assert max_depth(TreeNode(1, None, TreeNode(2))) == 2
    print("tree_max_depth.py: all tests passed")
