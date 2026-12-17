"""
Pattern: Linked List (make a cycle, then cut)
Problem: LeetCode 61 - Rotate List  [Medium]
Link: https://leetcode.com/problems/rotate-list/

Question:
    Rotate a linked list to the right by k places.

Intuition:
    Find the length n and the tail. Connect tail to head to form a ring.
    Rotating right by k = cutting the ring after node (n - k % n) from the
    head; that node becomes the new tail, its next the new head.

When to use this pattern:
    Rotations / re-linking where a temporary cycle simplifies edge cases.

Complexity:
    Time  O(n)
    Space O(1)
"""
from typing import List, Optional


class ListNode:
    def __init__(self, val: int = 0, next: "Optional[ListNode]" = None):
        self.val = val
        self.next = next


def rotate_right(head: Optional[ListNode], k: int) -> Optional[ListNode]:
    if not head or not head.next or k == 0:
        return head
    n, tail = 1, head
    while tail.next:
        tail = tail.next
        n += 1
    k %= n
    if k == 0:
        return head
    tail.next = head
    new_tail = head
    for _ in range(n - k - 1):
        new_tail = new_tail.next
    new_head = new_tail.next
    new_tail.next = None
    return new_head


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
    assert to_list(rotate_right(build([1, 2, 3, 4, 5]), 2)) == [4, 5, 1, 2, 3]
    assert to_list(rotate_right(build([0, 1, 2]), 4)) == [2, 0, 1]
    assert to_list(rotate_right(build([]), 3)) == []
    assert to_list(rotate_right(build([1]), 99)) == [1]
    assert to_list(rotate_right(build([1, 2]), 2)) == [1, 2]
    print("linked_list_rotate_list.py: all tests passed")
