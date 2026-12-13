"""
Pattern: Greedy
Problem: LeetCode 763 - Partition Labels  [Medium]
Link: https://leetcode.com/problems/partition-labels/

Question:
    Split s into as many parts as possible so each letter appears in at most one part. Return the part sizes.

Intuition:
    Record each letter's last index. Scan left to right, extending the current part's end to the furthest last index of any letter seen. When the scan index reaches that end, no letter crosses the boundary, so cut there.

When to use this pattern:
    Interval-like partitioning where the farthest reach decides the cut.

Complexity:
    Time O(n), space O(1) (26 letters).
"""
from typing import List


def partition_labels(s: str) -> List[int]:
    last = {c: i for i, c in enumerate(s)}
    res: List[int] = []
    start = end = 0
    for i, c in enumerate(s):
        end = max(end, last[c])
        if i == end:
            res.append(end - start + 1)
            start = i + 1
    return res


if __name__ == "__main__":
    assert partition_labels("ababcbacadefegdehijhklij") == [9, 7, 8]
    assert partition_labels("eccbbbbdec") == [10]
    assert partition_labels("a") == [1]
    assert partition_labels("abc") == [1, 1, 1]
    print("greedy_partition_labels.py: all tests passed")
