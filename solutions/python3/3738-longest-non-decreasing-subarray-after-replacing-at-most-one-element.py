# 3738. Longest Non-Decreasing Subarray After Replacing at Most One Element (Medium)
# https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/

class Solution:
    def longestSubarray(self, nums):
        n = len(nums)
        if n <= 2:
            return n

        L = [1] * n
        R = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                L[i] = L[i - 1] + 1
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                R[i] = R[i + 1] + 1

        ans = 1
        for i in range(n):
            if i > 0:
                ans = max(ans, L[i - 1] + 1)
            if i < n - 1:
                ans = max(ans, R[i + 1] + 1)
            if 0 < i < n - 1 and nums[i - 1] <= nums[i + 1]:
                ans = max(ans, L[i - 1] + 1 + R[i + 1])
        return ans
