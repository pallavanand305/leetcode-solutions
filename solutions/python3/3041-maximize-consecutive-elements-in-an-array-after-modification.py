# 3041. Maximize Consecutive Elements in an Array After Modification (Hard)
# https://leetcode.com/problems/maximize-consecutive-elements-in-an-array-after-modification/

from collections import defaultdict
from typing import List

class Solution:
    def maxSelectedElements(self, nums: List[int]) -> int:
        nums.sort()
        dp = defaultdict(int)
        for x in nums:
            dp[x + 1] = dp[x] + 1   # use x+1 first
            dp[x] = dp[x - 1] + 1   # then use x
        return max(dp.values())
