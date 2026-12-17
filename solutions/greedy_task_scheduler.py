"""
Pattern: Greedy (frequency counting)
Problem: LeetCode 621 - Task Scheduler  [Medium]
Link: https://leetcode.com/problems/task-scheduler/

Question:
    Tasks are letters; the same task needs at least n intervals between runs.
    Return the minimum number of intervals (idle allowed) to finish all tasks.

Intuition:
    The most frequent task dictates the schedule: place its runs in frames of
    size n+1. With max frequency f there are f-1 full frames plus a last
    partial frame holding every task that has frequency f (count c). The
    answer is (f-1)*(n+1) + c, but never less than len(tasks) since other
    tasks can fill the idle slots.

When to use this pattern:
    Scheduling with cooldowns, rearranging so equal items are apart.

Complexity:
    Time  O(t)
    Space O(1) (26 letters)
"""
from collections import Counter
from typing import List


def least_interval(tasks: List[str], n: int) -> int:
    counts = Counter(tasks)
    f = max(counts.values())
    c = sum(1 for v in counts.values() if v == f)
    return max(len(tasks), (f - 1) * (n + 1) + c)


if __name__ == "__main__":
    assert least_interval(["A", "A", "A", "B", "B", "B"], 2) == 8
    assert least_interval(["A", "C", "A", "B", "D", "B"], 1) == 6
    assert least_interval(["A", "A", "A", "B", "B", "B"], 0) == 6
    assert least_interval(["A"], 5) == 1
    assert least_interval(list("AAAAAABCDEFG"), 2) == 16
    print("greedy_task_scheduler.py: all tests passed")
