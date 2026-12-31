from functools import cache
class Solution:
    def stoneGameII(self, piles: List[int]) -> int:
        N = len(piles)
        prefix = [0]
        for p in piles:
            prefix.append(prefix[-1] + p)

        def range_sum(l, r):
            return prefix[r + 1] - prefix[l]

        @cache
        def dp(i, M):
            if i >= N:
                return 0
            
            return max(range_sum(i, i + x) - dp(i + x + 1, max(M, x + 1)) for x in range(min(2 * M, N - i)))
        
        return (prefix[-1] + dp(0, 1)) // 2