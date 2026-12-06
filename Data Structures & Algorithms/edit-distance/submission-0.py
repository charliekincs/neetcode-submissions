from functools import cache

class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m, n = len(word1), len(word2)

        @cache
        def dp(i, j):
            if i == m:
                return n - j
            if j == n:
                return m - i
            
            res = float('inf')
            if word1[i] == word2[j]:
                res = min(res, dp(i + 1, j + 1))
            else:
                res = min(res, 1 + dp(i + 1, j + 1))
                res = min(res, 1 + dp(i + 1, j))
                res = min(res, 1 + dp(i, j + 1))
                
            return res


        return dp(0, 0)