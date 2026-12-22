class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        tot = sum(stones)

        target = tot // 2
        dp = [False] * (target + 1)
        dp[0] = True
        for stone in stones:
            for i in range(target, -1, -1):
                if i - stone >= 0 and dp[i - stone]:
                    dp[i] = True
        
        highest = next((i for i in range(len(dp) - 1, -1, -1) if dp[i]), -1)
        return abs((tot - highest) - highest)
