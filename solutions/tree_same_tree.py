"""
Pattern: Trees (DFS)
Problem: LeetCode 100 - Same Tree  [Easy]
Link: https://leetcode.com/problems/same-tree/

Question:
    Given the roots of two binary trees, check whether they are structurally identical with equal node values.

Intuition:
    Two trees are the same if their roots match and their left and right subtrees are the same. Both-empty is True; exactly one empty or differing values is False.

When to use this pattern:
    Comparing or mirroring tree structures recursively.

Complexity:
    Time O(n), space O(h) recursion depth.
"""
from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left: "Optional[TreeNode]" = None, right: "Optional[TreeNode]" = None):
        self.val = val
        self.left = left
        self.right = right


def is_same_tree(p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
    if p is None and q is None:
        return True
    if p is None or q is None or p.val != q.val:
        return False
    return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)


if __name__ == "__main__":
    a = TreeNode(1, TreeNode(2), TreeNode(3))
    b = TreeNode(1, TreeNode(2), TreeNode(3))
    c = TreeNode(1, TreeNode(2), None)
    d = TreeNode(1, None, TreeNode(2))
    assert is_same_tree(a, b)
    assert not is_same_tree(a, c)
    assert not is_same_tree(c, d)
    assert is_same_tree(None, None)
    print("tree_same_tree.py: all tests passed")
