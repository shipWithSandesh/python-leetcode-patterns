"""
Pattern: Linked List (hash map clone)
Problem: LeetCode 138 - Copy List with Random Pointer  [Medium]
Link: https://leetcode.com/problems/copy-list-with-random-pointer/

Question:
    Deep-copy a linked list where each node also has a random pointer to any node or null.

Intuition:
    Do two passes with a dictionary old_node -> new_node. Pass 1 creates a copy of every node. Pass 2 wires next and random through the dictionary. (An O(1) space variant interleaves copies into the list, but the map is clearer.)

When to use this pattern:
    Cloning structures with arbitrary cross references (graphs, random pointers).

Complexity:
    Time  O(n)
    Space O(n)
"""
from typing import Dict, Optional


class Node:
    def __init__(self, val: int, next: "Optional[Node]" = None, random: "Optional[Node]" = None):
        self.val = val
        self.next = next
        self.random = random


def copy_random_list(head: Optional[Node]) -> Optional[Node]:
    clone: Dict[Optional[Node], Optional[Node]] = {None: None}
    cur = head
    while cur:
        clone[cur] = Node(cur.val)
        cur = cur.next
    cur = head
    while cur:
        clone[cur].next = clone[cur.next]
        clone[cur].random = clone[cur.random]
        cur = cur.next
    return clone[head]


if __name__ == "__main__":
    assert copy_random_list(None) is None
    a, b, c = Node(1), Node(2), Node(3)
    a.next, b.next = b, c
    a.random, b.random, c.random = c, a, b
    h = copy_random_list(a)
    n1, n2, n3 = h, h.next, h.next.next
    assert [n1.val, n2.val, n3.val] == [1, 2, 3] and n3.next is None
    assert n1.random is n3 and n2.random is n1 and n3.random is n2
    assert n1 is not a and n2 is not b and n3 is not c
    s = Node(5)
    s.random = s
    t = copy_random_list(s)
    assert t is not s and t.random is t
    print("linked_list_copy_random_pointer.py: all tests passed")
