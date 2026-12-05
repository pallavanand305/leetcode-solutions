# 2911. Minimum Changes to Make K Semi-palindromes (Hard)
# https://leetcode.com/problems/minimum-changes-to-make-k-semi-palindromes/

class Solution:
    def minimumChanges(self, s: str, k: int) -> int:
        n = len(s)
        INF = float('inf')

        # proper divisors for each length
        divs = [[] for _ in range(n + 1)]
        for L in range(2, n + 1):
            for d in range(1, L):
                if L % d == 0:
                    divs[L].append(d)

        # cost[i][j]: min changes for s[i..j] to be a semi-palindrome
        cost = [[INF] * n for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                L = j - i + 1
                best = INF
                for d in divs[L]:
                    m = L // d          # size of each group
                    changes = 0
                    for r in range(d):
                        lo, hi = 0, m - 1
                        while lo < hi:
                            if s[i + r + lo * d] != s[i + r + hi * d]:
                                changes += 1
                            lo += 1
                            hi -= 1
                    best = min(best, changes)
                cost[i][j] = best

        # dp[p][j]: first j chars split into p parts
        dp = [[INF] * (n + 1) for _ in range(k + 1)]
        dp[0][0] = 0
        for p in range(1, k + 1):
            for j in range(2 * p, n + 1):       # each part has length >= 2
                for i in range(2 * (p - 1), j - 1):
                    if dp[p - 1][i] < INF and cost[i][j - 1] < INF:
                        dp[p][j] = min(dp[p][j], dp[p - 1][i] + cost[i][j - 1])
        return dp[k][n]
