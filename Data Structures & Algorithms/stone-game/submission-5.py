from functools import cache
class Solution:
    def stoneGame(self, piles: List[int]) -> bool:
        N = len(piles)

        @cache
        def dp(l, r):
            if l == r:
                return piles[l]
            
            return max(piles[l] - dp(l + 1, r), piles[r] - dp(l, r - 1))

        return dp(0, N - 1) > 0
