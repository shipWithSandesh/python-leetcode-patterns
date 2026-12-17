"""
Pattern: In-place Linked List Reversal (sub-list)
Problem: LeetCode 92 - Reverse Linked List II  [Medium]
Link: https://leetcode.com/problems/reverse-linked-list-ii/

Question:
    Reverse the nodes from position left to position right (1-indexed).

Intuition:
    Use a dummy head and walk to the node just before position left. Then
    repeat (right-left) times: take the node after the sub-list's first node
    and move it to the front of the sub-list. One pass, no extra memory.

When to use this pattern:
    Partial reversals: Reverse Nodes in k-Group, Swap Nodes in Pairs.

Complexity:
    Time  O(n)
    Space O(1)
"""
from typing import List, Optional


class ListNode:
    def __init__(self, val: int = 0, next: "Optional[ListNode]" = None):
        self.val = val
        self.next = next


def reverse_between(head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
    dummy = ListNode(0, head)
    prev = dummy
    for _ in range(left - 1):
        prev = prev.next
    cur = prev.next
    for _ in range(right - left):
        nxt = cur.next
        cur.next = nxt.next
        nxt.next = prev.next
        prev.next = nxt
    return dummy.next


def build(vals: List[int]) -> Optional[ListNode]:
    dummy = cur = ListNode()
    for v in vals:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next


def to_list(node: Optional[ListNode]) -> List[int]:
    out = []
    while node:
        out.append(node.val)
        node = node.next
    return out


if __name__ == "__main__":
    assert to_list(reverse_between(build([1, 2, 3, 4, 5]), 2, 4)) == [1, 4, 3, 2, 5]
    assert to_list(reverse_between(build([5]), 1, 1)) == [5]
    assert to_list(reverse_between(build([1, 2, 3]), 1, 3)) == [3, 2, 1]
    assert to_list(reverse_between(build([3, 5]), 1, 2)) == [5, 3]
    print("linked_list_reverse_between.py: all tests passed")
