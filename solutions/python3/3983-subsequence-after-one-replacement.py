# 3983. Subsequence After One Replacement (Medium)
# https://leetcode.com/problems/subsequence-after-one-replacement/

class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        INF = float('inf')

        # L[i]: chars of t consumed matching s[:i] from the left
        L = [INF] * (n + 1)
        L[0] = 0
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break
            j += 1
            L[i + 1] = j

        if L[n] != INF:          # already a subsequence
            return True

        # R[i]: latest start in t so that s[i:] is a subsequence of t[R[i]:]
        R = [-INF] * (n + 2)
        R[n] = m
        p = m
        for i in range(n - 1, -1, -1):
            p -= 1
            while p >= 0 and t[p] != s[i]:
                p -= 1
            if p < 0:
                break
            R[i] = p

        for i in range(n):
            if L[i] != INF and R[i + 1] != -INF and L[i] < R[i + 1]:
                return True
        return False
