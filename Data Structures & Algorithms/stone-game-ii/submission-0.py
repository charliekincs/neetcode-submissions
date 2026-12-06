from functools import cache
class Solution:
    def stoneGameII(self, piles: List[int]) -> int:
        N = len(piles)

        pre = [0]
        for pile in piles:
            pre.append(pre[-1] + pile)

        def range_sum(l, r):
            return pre[r + 1] - pre[l]

        @cache
        def dp(i, M):
            if i == N:
                return 0

            return max(range_sum(i, i + j - 1) - dp(i + j, max(j, M)) for j in range(1, 1 + min(2 * M, N - i)))

        diff = dp(0, 1)
        return diff + ((sum(piles) - diff) // 2)