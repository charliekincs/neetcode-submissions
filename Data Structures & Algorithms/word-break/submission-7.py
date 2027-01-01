from functools import cache

class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        N = len(s)
        wordDict = set(wordDict)

        @cache
        def dp(i):
            if i == N:
                return True
            
            for j in range(i, N + 1):
                if s[i:j] in wordDict and dp(j):
                    return True
            
            return False
        
        return dp(0)
