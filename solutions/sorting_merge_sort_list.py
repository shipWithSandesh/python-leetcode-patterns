"""
Pattern: Divide and Conquer / Merge Sort on Linked List
Problem: LeetCode 148 - Sort List  [Medium]
Link: https://leetcode.com/problems/sort-list/

Question:
    Sort a singly linked list in ascending order in O(n log n) time.

Intuition:
    Merge sort fits linked lists: split at the middle with slow/fast pointers (cutting the list in two), sort each half recursively, then merge the two sorted halves. No random access is needed.

When to use this pattern:
    Sorting linked lists, or any problem that splits in half and merges sorted halves.

Complexity:
    Time  O(n log n)
    Space O(log n) recursion stack
"""
from typing import Optional


class ListNode:
    def __init__(self, val: int = 0, next: "Optional[ListNode]" = None):
        self.val = val
        self.next = next


def _merge(a: Optional[ListNode], b: Optional[ListNode]) -> Optional[ListNode]:
    dummy = tail = ListNode()
    while a and b:
        if a.val <= b.val:
            tail.next, a = a, a.next
        else:
            tail.next, b = b, b.next
        tail = tail.next
    tail.next = a or b
    return dummy.next


def sort_list(head: Optional[ListNode]) -> Optional[ListNode]:
    if not head or not head.next:
        return head
    slow, fast = head, head.next
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
    mid, slow.next = slow.next, None
    return _merge(sort_list(head), sort_list(mid))


def build(vals):
    dummy = cur = ListNode()
    for v in vals:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next


def to_list(node):
    out = []
    while node:
        out.append(node.val)
        node = node.next
    return out


if __name__ == "__main__":
    assert to_list(sort_list(build([4, 2, 1, 3]))) == [1, 2, 3, 4]
    assert to_list(sort_list(build([-1, 5, 3, 4, 0]))) == [-1, 0, 3, 4, 5]
    assert to_list(sort_list(build([]))) == []
    assert to_list(sort_list(build([2, 2, 1, 1]))) == [1, 1, 2, 2]
    print("sorting_merge_sort_list.py: all tests passed")
