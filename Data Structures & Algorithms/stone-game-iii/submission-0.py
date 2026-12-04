from functools import cache

class Solution:
    def stoneGameIII(self, stoneValue: List[int]) -> str:
        n = len(stoneValue)
        pre = [0]
        for stone in stoneValue:
            pre.append(stone + pre[-1])
        
        def range_sum(l, r):
            return pre[r + 1] - pre[l] if r < n else pre[n] - pre[l]

        @cache
        def dp(i):
            if i == n:
                return 0
            
            return max(range_sum(i, i + j - 1) - dp(i + j) for j in range(1, min(3, n - i) + 1))
        
        difference = dp(0)
        if difference > 0:
            return 'Alice'
        elif difference < 0:
            return 'Bob'
        else:
            return 'Tie'


            