# 3946. Maximum Number of Items From Sale I (Medium)
# https://leetcode.com/problems/maximum-number-of-items-from-sale-i/

class Solution:
    def maximumSaleItems(self, items: list[list[int]], budget: int) -> int:
        n = len(items)
        pmin = min(p for _, p in items)

        # g[i] = number of j != i with factor_i dividing factor_j
        g = []
        for i in range(n):
            fi = items[i][0]
            cnt = 0
            for j in range(n):
                if j != i and items[j][0] % fi == 0:
                    cnt += 1
            g.append(cnt)

        # 0/1 knapsack: dp[c] = best value with cost <= c
        dp = [0] * (budget + 1)
        for i in range(n):
            p = items[i][1]
            v = 1 + g[i]
            for c in range(budget, p - 1, -1):
                if dp[c - p] + v > dp[c]:
                    dp[c] = dp[c - p] + v

        return max(dp[c] + (budget - c) // pmin for c in range(budget + 1))
