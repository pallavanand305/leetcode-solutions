# 3934. Smallest Unique Subarray (Hard)
# https://leetcode.com/problems/smallest-unique-subarray/

from collections import Counter
import random

class Solution:
    def smallestUniqueSubarray(self, nums):
        n = len(nums)
        MOD = (1 << 61) - 1
        B = random.randrange(10**6, MOD - 1)

        pre = [0] * (n + 1)
        pw = [1] * (n + 1)
        for i, x in enumerate(nums):
            pre[i + 1] = (pre[i] * B + x) % MOD
            pw[i + 1] = (pw[i] * B) % MOD

        def has_unique(L):
            cnt = Counter()
            for i in range(n - L + 1):
                h = (pre[i + L] - pre[i] * pw[L]) % MOD
                cnt[h] += 1
            return any(v == 1 for v in cnt.values())

        lo, hi = 1, n
        while lo < hi:
            mid = (lo + hi) // 2
            if has_unique(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
