from functools import cache
class Solution:
    def stoneGameIII(self, stoneValue: List[int]) -> str:
        N = len(stoneValue)
        prefix = [0]
        for s in stoneValue:
            prefix.append(prefix[-1] + s)
        
        def range_sum(l, r):
            return prefix[r + 1] - prefix[l]
        
        @cache
        def dp(i):
            if i >= len(stoneValue):
                return 0
            
            return max(range_sum(i, i + x) - dp(i + x + 1) for x in range(min(3, N - i)))
        

        alice_diff = dp(0)
        if alice_diff > 0:
            return 'Alice'
        elif alice_diff < 0:
            return 'Bob'
        else:
            return 'Tie'
