from functools import cache

class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # word_set = set(wordDict)

        @cache
        def dp(i):
            if i == len(s):
                return True
            
            return any(dp(j) for j in range(i, len(s) + 1) if s[i:j] in wordDict)
                    
        return dp(0)
            