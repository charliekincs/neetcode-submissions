from functools import cache

class Solution:
    def integerBreak(self, n: int) -> int:

        @cache
        def dp(target):
            if target < 2:
                return 0
            if target == 2:
                return 1
            
            best = 0
            for i in range(1, target // 2 + 1):
                best = max(best, max(i, dp(i)) * max(target - i, dp(target - i)))

            return best

        return dp(n)
