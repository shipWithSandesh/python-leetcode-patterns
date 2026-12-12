"""
Pattern: Linked List (digit-by-digit with carry)
Problem: LeetCode 2 - Add Two Numbers  [Medium]
Link: https://leetcode.com/problems/add-two-numbers/

Question:
    Two non-empty lists hold digits of two numbers in reverse order. Return their sum as a list in the same format.

Intuition:
    Walk both lists together like grade-school addition: add the two digits plus the carry, keep digit % 10 and carry digit // 10. A dummy head avoids special-casing the first node, and the loop continues while either list or the carry remains.

When to use this pattern:
    Arithmetic on sequences stored in order of significance, merging two lists node by node.

Complexity:
    Time  O(max(m, n))
    Space O(max(m, n)) for the output
"""
from typing import List, Optional

class ListNode:
    def __init__(self, val: int = 0, next: "Optional[ListNode]" = None):
        self.val, self.next = val, next


def build(xs: List[int]) -> Optional[ListNode]:
    dummy = tail = ListNode()
    for x in xs:
        tail.next = ListNode(x)
        tail = tail.next
    return dummy.next


def to_list(h: Optional[ListNode]) -> List[int]:
    out = []
    while h:
        out.append(h.val)
        h = h.next
    return out


def add_two_numbers(a: Optional[ListNode], b: Optional[ListNode]) -> Optional[ListNode]:
    dummy = tail = ListNode()
    carry = 0
    while a or b or carry:
        total = carry + (a.val if a else 0) + (b.val if b else 0)
        carry, digit = divmod(total, 10)
        tail.next = ListNode(digit)
        tail = tail.next
        a = a.next if a else None
        b = b.next if b else None
    return dummy.next


if __name__ == "__main__":
    assert to_list(add_two_numbers(build([2, 4, 3]), build([5, 6, 4]))) == [7, 0, 8]
    assert to_list(add_two_numbers(build([0]), build([0]))) == [0]
    assert to_list(add_two_numbers(build([9, 9, 9, 9, 9, 9, 9]), build([9, 9, 9, 9]))) == [8, 9, 9, 9, 0, 0, 0, 1]
    print("linked_list_add_two_numbers.py: all tests passed")
