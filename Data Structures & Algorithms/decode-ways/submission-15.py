from functools import cache
class Solution:
    def numDecodings(self, s: str) -> int:

        @cache
        def dp(i):
            if i == 0:
                return 1
            if i == 1:
                return 1 if s[0] != '0' else 0
            
            res = 0
            if 10 <= int(s[i - 2 : i]) <= 26:
                res += dp(i - 2)
            if s[i - 1] != '0':
                res += dp(i - 1)
            return res
        
        return dp(len(s))
