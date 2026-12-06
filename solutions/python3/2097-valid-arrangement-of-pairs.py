# 2097. Valid Arrangement of Pairs (Hard)
# https://leetcode.com/problems/valid-arrangement-of-pairs/

from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        graph = defaultdict(list)
        degree = defaultdict(int)  # out - in

        for u, v in pairs:
            graph[u].append(v)
            degree[u] += 1
            degree[v] -= 1

        # Start node: out - in == 1, otherwise any node (Eulerian circuit)
        start = pairs[0][0]
        for node, d in degree.items():
            if d == 1:
                start = node
                break

        res = []
        stack = [start]
        edge_stack = []  # edge used to reach each node on the stack

        while stack:
            node = stack[-1]
            if graph[node]:
                nxt = graph[node].pop()
                stack.append(nxt)
                edge_stack.append((node, nxt))
            else:
                stack.pop()
                if edge_stack:
                    res.append(list(edge_stack.pop()))

        res.reverse()
        return res
