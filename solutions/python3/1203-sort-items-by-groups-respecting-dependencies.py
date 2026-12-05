# 1203. Sort Items by Groups Respecting Dependencies (Hard)
# https://leetcode.com/problems/sort-items-by-groups-respecting-dependencies/

from collections import defaultdict, deque
from typing import List

class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        # Assign unique groups to group-less items
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        item_graph = defaultdict(list)
        group_graph = defaultdict(list)
        item_indeg = [0] * n
        group_indeg = [0] * m

        for i in range(n):
            for b in beforeItems[i]:
                item_graph[b].append(i)
                item_indeg[i] += 1
                if group[b] != group[i]:
                    group_graph[group[b]].append(group[i])
                    group_indeg[group[i]] += 1

        def topo(nodes, graph, indeg):
            q = deque(v for v in nodes if indeg[v] == 0)
            order = []
            while q:
                u = q.popleft()
                order.append(u)
                for v in graph[u]:
                    indeg[v] -= 1
                    if indeg[v] == 0:
                        q.append(v)
            return order if len(order) == len(nodes) else []

        item_order = topo(range(n), item_graph, item_indeg)
        group_order = topo(range(m), group_graph, group_indeg)
        if not item_order or not group_order:
            return []

        buckets = defaultdict(list)
        for it in item_order:
            buckets[group[it]].append(it)

        res = []
        for g in group_order:
            res.extend(buckets[g])
        return res
