from functools import cache

class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        n = len(stones)
        tot = sum(stones)
        half = tot // 2

        @cache
        def dp(i, cur_sum):
            if cur_sum > half:
                return float('-inf')
            if i == n:
                return cur_sum

            return max(dp(i + 1, cur_sum + stones[i]), dp(i + 1, cur_sum))

        neg = dp(0, 0)
        return (tot - neg) - neg
