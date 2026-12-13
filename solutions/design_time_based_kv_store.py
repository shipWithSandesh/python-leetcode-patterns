"""
Pattern: Design + Binary Search
Problem: LeetCode 981 - Time Based Key-Value Store  [Medium]
Link: https://leetcode.com/problems/time-based-key-value-store/

Question:
    Implement set(key, value, timestamp) and get(key, timestamp), returning the value with the largest timestamp <= the query (or "").

Intuition:
    Timestamps for a key arrive in increasing order, so each key's list stays sorted. get is a binary search (bisect_right) for the last entry not after the query timestamp.

When to use this pattern:
    Versioned/historical lookups over sorted data.

Complexity:
    set O(1), get O(log n); space O(total entries).
"""
from bisect import bisect_right
from collections import defaultdict
from typing import Dict, List


class TimeMap:
    def __init__(self) -> None:
        self.times: Dict[str, List[int]] = defaultdict(list)
        self.values: Dict[str, List[str]] = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.times[key].append(timestamp)
        self.values[key].append(value)

    def get(self, key: str, timestamp: int) -> str:
        i = bisect_right(self.times[key], timestamp)
        return self.values[key][i - 1] if i else ""


if __name__ == "__main__":
    tm = TimeMap()
    tm.set("foo", "bar", 1)
    assert tm.get("foo", 1) == "bar"
    assert tm.get("foo", 3) == "bar"
    tm.set("foo", "bar2", 4)
    assert tm.get("foo", 4) == "bar2"
    assert tm.get("foo", 5) == "bar2"
    assert tm.get("foo", 0) == ""
    assert tm.get("missing", 1) == ""
    print("design_time_based_kv_store.py: all tests passed")
