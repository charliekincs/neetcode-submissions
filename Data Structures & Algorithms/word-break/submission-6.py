from functools import cache

class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n = len(s)
        
        @cache
        def dp(i):
            if i == n:
                return True
            
            for j in range(i, n):
                if s[i:j + 1] in wordDict and dp(j + 1):
                    return True
            return False
        

        return dp(0)