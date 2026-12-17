"""
Pattern: Design (two stacks, amortized O(1))
Problem: LeetCode 232 - Implement Queue using Stacks  [Easy]
Link: https://leetcode.com/problems/implement-queue-using-stacks/

Question:
    Implement a FIFO queue (push, pop, peek, empty) using only stacks.

Intuition:
    Keep an input stack for pushes and an output stack for pops. When the
    output stack is empty, pour everything from input into output, which
    reverses the order so the oldest element is on top. Each element moves
    at most twice, so operations are amortized O(1).

When to use this pattern:
    Building one structure from another with different ordering guarantees.

Complexity:
    Time  O(1) amortized per operation
    Space O(n)
"""
from typing import List


class MyQueue:
    def __init__(self) -> None:
        self.inp: List[int] = []
        self.out: List[int] = []

    def push(self, x: int) -> None:
        self.inp.append(x)

    def _shift(self) -> None:
        if not self.out:
            while self.inp:
                self.out.append(self.inp.pop())

    def pop(self) -> int:
        self._shift()
        return self.out.pop()

    def peek(self) -> int:
        self._shift()
        return self.out[-1]

    def empty(self) -> bool:
        return not self.inp and not self.out


if __name__ == "__main__":
    q = MyQueue()
    q.push(1)
    q.push(2)
    assert q.peek() == 1
    assert q.pop() == 1
    assert not q.empty()
    q.push(3)
    assert q.pop() == 2
    assert q.pop() == 3
    assert q.empty()
    print("design_queue_using_stacks.py: all tests passed")
