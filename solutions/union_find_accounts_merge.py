"""
Pattern: Union Find
Problem: LeetCode 721 - Accounts Merge  [Medium]
Link: https://leetcode.com/problems/accounts-merge/

Question:
    Each account is [name, email...]. Accounts sharing any email belong to one person; merge them, emails sorted.

Intuition:
    Union accounts that share an email (map email -> first account index seen). Then group emails by root and sort.

When to use this pattern:
    Grouping items linked by shared keys: Redundant Connection (LC 684), Number of Provinces (LC 547).

Complexity:
    Time O(N log N) for N emails, Space O(N)
"""
from collections import defaultdict
from typing import List


def accounts_merge(accounts: List[List[str]]) -> List[List[str]]:
    parent = list(range(len(accounts)))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    owner = {}
    for i, acc in enumerate(accounts):
        for email in acc[1:]:
            if email in owner:
                parent[find(i)] = find(owner[email])
            else:
                owner[email] = i
    groups = defaultdict(set)
    for email, i in owner.items():
        groups[find(i)].add(email)
    return [[accounts[r][0]] + sorted(es) for r, es in groups.items()]


if __name__ == "__main__":
    r = accounts_merge([["John", "a@m.com", "b@m.com"], ["John", "c@m.com"],
                        ["John", "a@m.com", "d@m.com"], ["Mary", "e@m.com"]])
    assert sorted(r) == sorted([["John", "a@m.com", "b@m.com", "d@m.com"],
                                ["John", "c@m.com"], ["Mary", "e@m.com"]])
    assert accounts_merge([["A", "x@m.com"]]) == [["A", "x@m.com"]]
    r = accounts_merge([["A", "x"], ["A", "y"], ["A", "x", "y"]])
    assert r == [["A", "x", "y"]]
    print("union_find_accounts_merge.py: all tests passed")
