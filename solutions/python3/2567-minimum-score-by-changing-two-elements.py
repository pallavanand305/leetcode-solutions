# 2567. Minimum Score by Changing Two Elements (Medium)
# https://leetcode.com/problems/minimum-score-by-changing-two-elements/

class Solution:
    def minimizeSum(self, nums: List[int]) -> int:
        nums.sort()
        return min(
            nums[-3] - nums[0],
            nums[-1] - nums[2],
            nums[-2] - nums[1],
        )
