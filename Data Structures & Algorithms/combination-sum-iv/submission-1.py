from functools import cache

class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        n = len(nums)

        @cache
        def dp(cur_sum):
            if cur_sum == target:
                return 1
            if cur_sum > target:
                return 0

            return sum(dp(cur_sum + num) for num in nums)

        
        return dp(0)
