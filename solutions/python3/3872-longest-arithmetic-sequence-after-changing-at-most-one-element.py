# 3872. Longest Arithmetic Sequence After Changing At Most One Element (Medium)
# https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/

class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
        n = len(nums)
        L = [1] * n  # longest arithmetic subarray ending at i
        R = [1] * n  # longest arithmetic subarray starting at i

        for i in range(1, n):
            L[i] = 2
            if i >= 2 and nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                L[i] = L[i-1] + 1

        for i in range(n - 2, -1, -1):
            R[i] = 2
            if i <= n - 3 and nums[i+1] - nums[i] == nums[i+2] - nums[i+1]:
                R[i] = R[i+1] + 1

        # Change one element just outside the best run to extend it by 1
        ans = min(n, max(L) + 1)

        # Change nums[i] to bridge the runs on both sides
        for i in range(1, n - 1):
            diff = nums[i+1] - nums[i-1]
            if diff % 2:
                continue
            d = diff // 2
            left = L[i-1] if i - 1 >= 1 and nums[i-1] - nums[i-2] == d else 1
            right = R[i+1] if i + 1 <= n - 2 and nums[i+2] - nums[i+1] == d else 1
            ans = max(ans, left + 1 + right)

        return ans
