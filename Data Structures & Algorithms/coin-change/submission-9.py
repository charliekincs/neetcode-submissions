class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        if amount == 0:
            return 0

        dp = [-1] * (amount + 1)
        dp[0] = 0
        for i in range(1, amount + 1):
            for coin in coins:
                prev = i - coin
                if prev >= 0 and dp[prev] != -1:
                    dp[i] = min(dp[i], dp[prev] + 1) if dp[i] != -1 else dp[prev] + 1
        
        return dp[amount]
