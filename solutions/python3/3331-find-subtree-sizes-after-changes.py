# 3331. Find Subtree Sizes After Changes (Medium)
# https://leetcode.com/problems/find-subtree-sizes-after-changes/

class Solution:
    def findSubtreeSizes(self, parent: List[int], s: str) -> List[int]:
        n = len(parent)
        children = [[] for _ in range(n)]
        for i in range(1, n):
            children[parent[i]].append(i)

        new_parent = parent[:]
        last = [-1] * 26
        order = []

        # iterative DFS on the original tree, with enter/exit to restore `last`
        stack = [(0, 0, -1)]  # (node, state, saved)
        while stack:
            x, state, saved = stack.pop()
            c = ord(s[x]) - 97
            if state == 0:
                order.append(x)
                if x != 0 and last[c] != -1:
                    new_parent[x] = last[c]
                stack.append((x, 1, last[c]))
                prev = last[c]
                last[c] = x
                for ch in children[x]:
                    stack.append((ch, 0, -1))
            else:
                last[c] = saved

        size = [1] * n
        for x in reversed(order):
            if x != 0:
                size[new_parent[x]] += size[x]
        return size
