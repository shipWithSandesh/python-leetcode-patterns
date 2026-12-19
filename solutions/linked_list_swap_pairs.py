"""
Pattern: Linked List (pointer rewiring)
Problem: LeetCode 24 - Swap Nodes in Pairs  [Medium]
Link: https://leetcode.com/problems/swap-nodes-in-pairs/

Question:
    Swap every two adjacent nodes of a linked list by relinking nodes, not by changing values.

Intuition:
    Use a dummy head and a `prev` pointer. For each pair (a, b): prev -> b -> a -> next, then advance prev to a. The dummy avoids special-casing the head.

When to use this pattern:
    Local rewiring of nodes in fixed-size groups.

Complexity:
    Time  O(n)
    Space O(1)
"""
from typing import List, Optional


class ListNode:
    def __init__(self, val: int = 0, next: "Optional[ListNode]" = None):
        self.val = val
        self.next = next


def swap_pairs(head: Optional[ListNode]) -> Optional[ListNode]:
    dummy = ListNode(0, head)
    prev = dummy
    while prev.next and prev.next.next:
        a, b = prev.next, prev.next.next
        a.next = b.next
        b.next = a
        prev.next = b
        prev = a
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
    assert to_list(swap_pairs(build([1, 2, 3, 4]))) == [2, 1, 4, 3]
    assert to_list(swap_pairs(build([]))) == []
    assert to_list(swap_pairs(build([1]))) == [1]
    assert to_list(swap_pairs(build([1, 2, 3]))) == [2, 1, 3]
    print("linked_list_swap_pairs.py: all tests passed")
