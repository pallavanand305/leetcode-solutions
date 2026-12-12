# 3732. Maximum Product of Three Elements After One Replacement (Medium)
# https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/

class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        a = sorted(nums)
        n = len(a)
        M = 10**5
        pairs = (a[0] * a[1], a[n-2] * a[n-1], a[0] * a[n-1])
        return max(x * p for p in pairs for x in (M, -M))
