from functools import cache


class Solution:
    def numTrees(self, n: int) -> int:

        @cache
        def dp(i):
            if i == 0:
                return 1
            if i == 1:
                return 1
            if i == 2:
                return 2
            
            total = 0
            for r in range(1, i + 1):
                total += dp(r - 1) * dp(i - r)
            return total
        return dp(n)
