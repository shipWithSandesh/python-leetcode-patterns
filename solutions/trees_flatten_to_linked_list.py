"""
Pattern: Trees (DFS, reverse preorder)
Problem: LeetCode 114 - Flatten Binary Tree to Linked List  [Medium]
Link: https://leetcode.com/problems/flatten-binary-tree-to-linked-list/

Question:
    Flatten a binary tree in place into a "linked list" (using right
    pointers) in preorder order.

Intuition:
    Visit nodes in reverse preorder (right, left, node) while remembering the
    previously visited node. Point each node's right at that previous node
    and clear left. Doing it backwards means nothing is overwritten early.

When to use this pattern:
    In-place tree restructuring where the order of visits protects pointers.

Complexity:
    Time  O(n)
    Space O(h) recursion
"""
from typing import List, Optional


class TreeNode:
    def __init__(self, val: int = 0, left: "Optional[TreeNode]" = None,
                 right: "Optional[TreeNode]" = None):
        self.val = val
        self.left = left
        self.right = right


def flatten(root: Optional[TreeNode]) -> None:
    prev: Optional[TreeNode] = None

    def dfs(node: Optional[TreeNode]) -> None:
        nonlocal prev
        if not node:
            return
        dfs(node.right)
        dfs(node.left)
        node.right = prev
        node.left = None
        prev = node

    dfs(root)


def chain(root: Optional[TreeNode]) -> List[int]:
    out = []
    while root:
        assert root.left is None
        out.append(root.val)
        root = root.right
    return out


if __name__ == "__main__":
    t = TreeNode(1, TreeNode(2, TreeNode(3), TreeNode(4)), TreeNode(5, None, TreeNode(6)))
    flatten(t)
    assert chain(t) == [1, 2, 3, 4, 5, 6]
    t = None
    flatten(t)
    assert t is None
    t = TreeNode(0)
    flatten(t)
    assert chain(t) == [0]
    t = TreeNode(1, TreeNode(2))
    flatten(t)
    assert chain(t) == [1, 2]
    print("trees_flatten_to_linked_list.py: all tests passed")
