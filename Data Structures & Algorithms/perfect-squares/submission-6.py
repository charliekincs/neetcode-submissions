from functools import cache

class Solution:
    def numSquares(self, n: int) -> int:
        squares = []
        for i in range(1, n + 1):
            product = i * i
            if product > n:
                break
            squares.append(product)

        dp = [0] * (n + 1)
        for i in range(1, n + 1):
            for square in reversed(squares):
                if i - square >= 0:
                    dp[i] = min(dp[i], 1 + dp[i - square]) if dp[i] != 0 else 1 + dp[i - square]
        
        return dp[n]