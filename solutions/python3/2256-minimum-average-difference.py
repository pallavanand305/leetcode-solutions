# 2256. Minimum Average Difference (Medium)
# https://leetcode.com/problems/minimum-average-difference/

class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        n = len(nums)
        total = sum(nums)
        prefix = 0
        best_diff = float('inf')
        best_idx = 0

        for i, x in enumerate(nums):
            prefix += x
            left_avg = prefix // (i + 1)
            right_cnt = n - i - 1
            right_avg = (total - prefix) // right_cnt if right_cnt else 0

            diff = abs(left_avg - right_avg)
            if diff < best_diff:
                best_diff = diff
                best_idx = i

        return best_idx
