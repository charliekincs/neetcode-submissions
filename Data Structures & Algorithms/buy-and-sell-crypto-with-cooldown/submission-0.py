from functools import cache

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)

        @cache
        def dp(i, buy):
            if i >= n:
                return 0

            cooldown = dp(i + 1, buy)
            if buy:
                return max(cooldown, dp(i + 1, not buy) - prices[i])
            else:
                return max(cooldown, dp(i + 2, not buy) + prices[i])

        return dp(0, True)