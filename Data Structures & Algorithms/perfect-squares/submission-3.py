from functools import cache

class Solution:
    def numSquares(self, n: int) -> int:
        squares = []
        for i in range(1, n + 1):
            product = i * i
            if product > n:
                break
            squares.append(product)

        @cache
        def dp(target):
            if target == 0:
                return 1
            return min(1 + dp(target - square) for square in reversed(squares) if target - square >= 0)
            
        return dp(n) - 1
        