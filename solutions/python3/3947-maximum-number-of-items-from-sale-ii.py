# 3947. Maximum Number of Items From Sale II (Medium)
# https://leetcode.com/problems/maximum-number-of-items-from-sale-ii/

from typing import List

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        cnt = [0] * (n + 1)
        for f, _ in items:
            cnt[f] += 1

        # M[f] = number of items whose factor is a multiple of f
        M = [0] * (n + 1)
        for f in range(1, n + 1):
            s = 0
            for m in range(f, n + 1, f):
                s += cnt[m]
            M[f] = s

        pmin = min(p for _, p in items)
        order = sorted(range(n), key=lambda i: items[i][1])

        rem = budget
        total = 0
        for i in order:
            f, p = items[i]
            if p >= 2 * pmin:
                break
            c = M[f] - 1
            if c <= 0:
                continue
            x = min(c, rem // p)
            if x:
                rem -= x * p
                total += 2 * x

        total += rem // pmin
        return total
