"""
Pattern: Trees (mirror recursion)
Problem: LeetCode 101 - Symmetric Tree  [Easy]
Link: https://leetcode.com/problems/symmetric-tree/

Question:
    Check whether a binary tree is a mirror of itself around its center.

Intuition:
    Compare two subtrees at once: they mirror if their values match, the left of one mirrors the right of the other, and vice versa.

When to use this pattern:
    Comparing two trees or two halves of one structure simultaneously.

Complexity:
    Time  O(n)
    Space O(h)
"""
from typing import Optional

class TreeNode:
    def __init__(self, val: int = 0, left: "Optional[TreeNode]" = None, right: "Optional[TreeNode]" = None):
        self.val, self.left, self.right = val, left, right


def is_symmetric(root: Optional[TreeNode]) -> bool:
    def mirror(a: Optional[TreeNode], b: Optional[TreeNode]) -> bool:
        if not a and not b:
            return True
        if not a or not b or a.val != b.val:
            return False
        return mirror(a.left, b.right) and mirror(a.right, b.left)

    return mirror(root, root)


if __name__ == "__main__":
    t = TreeNode(1, TreeNode(2, TreeNode(3), TreeNode(4)), TreeNode(2, TreeNode(4), TreeNode(3)))
    assert is_symmetric(t)
    t = TreeNode(1, TreeNode(2, None, TreeNode(3)), TreeNode(2, None, TreeNode(3)))
    assert not is_symmetric(t)
    assert is_symmetric(None)
    assert is_symmetric(TreeNode(1))
    print("tree_symmetric_tree.py: all tests passed")
