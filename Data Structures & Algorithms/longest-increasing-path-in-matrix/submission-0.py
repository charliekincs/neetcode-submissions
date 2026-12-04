from functools import cache

class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        m, n = len(matrix), len(matrix[0])

        directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]
        @cache
        def dp(row, col):
            res = 1
            for dr, dc in directions:
                new_row = row + dr
                new_col = col + dc
                if new_row in (-1, m) or new_col in (-1, n):
                    continue
                if matrix[row][col] >= matrix[new_row][new_col]:
                    continue
                
                res = max(res, 1 + dp(new_row, new_col))
            return res
        
        res = 1
        for i in range(m):
            for j in range(n):
                res = max(res, dp(i, j))
        
        return res
            