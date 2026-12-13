"""
Pattern: BFS (shortest path in an implicit graph)
Problem: LeetCode 127 - Word Ladder  [Hard]
Link: https://leetcode.com/problems/word-ladder/

Question:
    Return the length of the shortest transformation sequence from beginWord to endWord, changing one letter at a time using words in wordList (0 if impossible).

Intuition:
    Words are nodes; edges connect words differing by one letter. All edges have equal weight, so BFS gives the shortest path. To find neighbours quickly, bucket words by wildcard patterns ("h*t") so words sharing a bucket are neighbours.

When to use this pattern:
    Minimum steps in an unweighted state graph.

Complexity:
    Time O(N * L^2), space O(N * L).
"""
from collections import defaultdict, deque
from typing import List


def ladder_length(begin_word: str, end_word: str, word_list: List[str]) -> int:
    if end_word not in word_list:
        return 0
    buckets = defaultdict(list)
    for w in word_list + [begin_word]:
        for i in range(len(w)):
            buckets[w[:i] + "*" + w[i + 1:]].append(w)
    seen = {begin_word}
    q = deque([(begin_word, 1)])
    while q:
        w, d = q.popleft()
        if w == end_word:
            return d
        for i in range(len(w)):
            key = w[:i] + "*" + w[i + 1:]
            for nxt in buckets[key]:
                if nxt not in seen:
                    seen.add(nxt)
                    q.append((nxt, d + 1))
            buckets[key] = []
    return 0


if __name__ == "__main__":
    assert ladder_length("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"]) == 5
    assert ladder_length("hit", "cog", ["hot", "dot", "dog", "lot", "log"]) == 0
    assert ladder_length("a", "c", ["a", "b", "c"]) == 2
    print("bfs_word_ladder.py: all tests passed")
