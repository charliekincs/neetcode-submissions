from functools import cache


class Solution:
    def stoneGame(self, piles: List[int]) -> bool:
        n = len(piles)

        pre = [0]
        for pile in piles:
            pre.append(pre[-1] + pile)

        def window_total(l, r):
            return pre[r + 1] - pre[l]

        @cache
        def dp(l, r):
            if l == r:
                return piles[r]

            take_left = piles[l] + window_total(l + 1, r) - dp(l + 1, r) 
            take_right = piles[r] + window_total(l, r - 1) - dp(l, r - 1)
            return max(take_left, take_right)

        return 2 * dp(0, n - 1) > pre[n]


            


