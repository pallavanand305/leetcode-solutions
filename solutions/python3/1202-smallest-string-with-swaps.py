# 1202. Smallest String With Swaps (Medium)
# https://leetcode.com/problems/smallest-string-with-swaps/

from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        n = len(s)
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]  # path compression
                x = parent[x]
            return x

        for a, b in pairs:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb

        groups = defaultdict(list)
        for i in range(n):
            groups[find(i)].append(i)

        res = [''] * n
        for indices in groups.values():
            chars = sorted(s[i] for i in indices)
            for idx, ch in zip(indices, chars):  # indices already ascending
                res[idx] = ch

        return ''.join(res)
