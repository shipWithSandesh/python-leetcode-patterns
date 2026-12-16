"""
Pattern: Trees (BST property)
Problem: LeetCode 235 - Lowest Common Ancestor of a Binary Search Tree  [Medium]
Link: https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/

Question:
    Given a BST and two nodes p and q, return their lowest common ancestor
    (a node may be its own descendant).

Intuition:
    In a BST, if both values are smaller than the current node, the LCA is in
    the left subtree; if both are larger, in the right. Otherwise the current
    node splits them (or equals one), so it is the LCA. No recursion needed.

When to use this pattern:
    Any query on a BST where ordering lets you discard half the tree:
    search (LC 700), insert (LC 701), validate (LC 98).

Complexity:
    Time  O(h)  - h = tree height
    Space O(1)
"""
from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left: "Optional[TreeNode]" = None,
                 right: "Optional[TreeNode]" = None):
        self.val, self.left, self.right = val, left, right


def lowest_common_ancestor(root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
    node = root
    while node:
        if p.val < node.val and q.val < node.val:
            node = node.left
        elif p.val > node.val and q.val > node.val:
            node = node.right
        else:
            return node
    return root


if __name__ == "__main__":
    n = {v: TreeNode(v) for v in [6, 2, 8, 0, 4, 7, 9, 3, 5]}
    n[6].left, n[6].right = n[2], n[8]
    n[2].left, n[2].right = n[0], n[4]
    n[8].left, n[8].right = n[7], n[9]
    n[4].left, n[4].right = n[3], n[5]
    assert lowest_common_ancestor(n[6], n[2], n[8]) is n[6]
    assert lowest_common_ancestor(n[6], n[2], n[4]) is n[2]
    assert lowest_common_ancestor(n[6], n[3], n[5]) is n[4]
    assert lowest_common_ancestor(n[6], n[7], n[9]) is n[8]
    print("trees_lca_bst: all tests passed")
