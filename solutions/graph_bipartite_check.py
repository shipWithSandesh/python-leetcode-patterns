"""
Pattern: Graph (BFS coloring)
Problem: LeetCode 785 - Is Graph Bipartite?  [Medium]
Link: https://leetcode.com/problems/is-graph-bipartite/

Question:
    Given an undirected graph as adjacency lists, decide whether its nodes can be split into two sets with every edge crossing between them.

Intuition:
    Try to 2-colour the graph with BFS: neighbours must get the opposite colour. If a neighbour already has the same colour as the current node, there is an odd cycle and the answer is False. Start from every unvisited node since the graph may be disconnected.

When to use this pattern:
    Odd-cycle detection, two-group partition problems.

Complexity:
    Time O(V + E), space O(V).
"""
from collections import deque
from typing import List


def is_bipartite(graph: List[List[int]]) -> bool:
    color = [-1] * len(graph)
    for start in range(len(graph)):
        if color[start] != -1:
            continue
        color[start] = 0
        q = deque([start])
        while q:
            u = q.popleft()
            for v in graph[u]:
                if color[v] == -1:
                    color[v] = 1 - color[u]
                    q.append(v)
                elif color[v] == color[u]:
                    return False
    return True


if __name__ == "__main__":
    assert not is_bipartite([[1, 2, 3], [0, 2], [0, 1, 3], [0, 2]])
    assert is_bipartite([[1, 3], [0, 2], [1, 3], [0, 2]])
    assert is_bipartite([[], []])
    assert is_bipartite([])
    print("graph_bipartite_check.py: all tests passed")
