"""
Pattern: Trees (Preorder Serialization)
Problem: LeetCode 297 - Serialize and Deserialize Binary Tree  [Hard]
Link: https://leetcode.com/problems/serialize-and-deserialize-binary-tree/

Question:
    Design an algorithm to turn a binary tree into a string and back.

Intuition:
    Preorder traversal with an explicit marker for null children uniquely identifies a tree. To decode, consume tokens in the same order: read a value, then recursively build left and right subtrees.

When to use this pattern:
    Persisting/transmitting trees; any problem needing a canonical tree encoding.

Complexity:
    Time O(n), space O(n).
"""
from typing import Optional, List


class TreeNode:
    def __init__(self, val: int = 0, left: "Optional[TreeNode]" = None, right: "Optional[TreeNode]" = None):
        self.val = val
        self.left = left
        self.right = right


class Codec:
    def serialize(self, root: Optional[TreeNode]) -> str:
        out: List[str] = []

        def dfs(n: Optional[TreeNode]) -> None:
            if not n:
                out.append("#")
                return
            out.append(str(n.val))
            dfs(n.left)
            dfs(n.right)

        dfs(root)
        return ",".join(out)

    def deserialize(self, data: str) -> Optional[TreeNode]:
        tokens = iter(data.split(","))

        def build() -> Optional[TreeNode]:
            t = next(tokens)
            if t == "#":
                return None
            node = TreeNode(int(t))
            node.left = build()
            node.right = build()
            return node

        return build()


def same(a: Optional[TreeNode], b: Optional[TreeNode]) -> bool:
    if not a or not b:
        return a is b
    return a.val == b.val and same(a.left, b.left) and same(a.right, b.right)


if __name__ == "__main__":
    c = Codec()
    t = TreeNode(1, TreeNode(2), TreeNode(3, TreeNode(4), TreeNode(5)))
    assert same(c.deserialize(c.serialize(t)), t)
    assert c.serialize(None) == "#"
    assert c.deserialize("#") is None
    neg = TreeNode(-1, None, TreeNode(-2))
    assert same(c.deserialize(c.serialize(neg)), neg)
    print("tree_serialize_deserialize.py: all tests passed")
