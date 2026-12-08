from functools import cache
class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        n = len(nums)
        nums.insert(0, 1)
        nums.append(1)

        @cache
        def dp(l, r):
            if l > r:
                return 0
            if l == r:
                return nums[r] * nums[r - 1] * nums[r + 1]
            
            return max(nums[i] * nums[l - 1] * nums[r + 1] + dp(l, i - 1) + dp(i + 1, r) for i in range(l, r + 1))
                

        return dp(1, n)

