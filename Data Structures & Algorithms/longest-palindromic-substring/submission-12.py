from functools import cache

class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)

        @cache
        def dp(l, r):
            if l == -1 or r == n or l > r:
                return False
            if s[l] == s[r] and r - l <= 2:
                return True
            
            if s[l] == s[r] and dp(l + 1, r - 1):
                return True
            return False

        start = end = 0
        for i in range(n):
            for j in range(i, -1, -1):
                if dp(j, i) and i - j > end - start:
                    start, end = j, i
        return s[start : end + 1]
            

            
            

