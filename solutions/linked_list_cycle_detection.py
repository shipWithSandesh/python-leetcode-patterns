"""
Pattern: Linked List (fast/slow pointers)
Problem: LeetCode 141 - Linked List Cycle  [Easy]
Link: https://leetcode.com/problems/linked-list-cycle/

Question:
    Return whether a linked list contains a cycle.

Intuition:
    Move a slow pointer one step and a fast pointer two steps. In a cycle the fast one laps the slow one and they meet; without a cycle fast reaches the end. No extra memory needed.

When to use this pattern:
    Cycle detection or finding the middle of a list.

Complexity:
    Time  O(n)
    Space O(1)
"""
from typing import Optional


class ListNode:
    def __init__(self, val: int = 0, next: "Optional[ListNode]" = None):
        self.val, self.next = val, next


def has_cycle(head: Optional[ListNode]) -> bool:
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


if __name__ == "__main__":
    a, b, c = ListNode(1), ListNode(2), ListNode(3)
    a.next, b.next = b, c
    assert not has_cycle(a)
    c.next = a
    assert has_cycle(a)
    assert not has_cycle(None)
    s = ListNode(1); s.next = s
    assert has_cycle(s)
    print("linked_list_cycle_detection.py: all tests passed")
