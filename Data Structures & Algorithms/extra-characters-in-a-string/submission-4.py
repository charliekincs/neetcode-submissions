from functools import cache

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class Solution:
    def minExtraChar(self, s: str, dictionary: List[str]) -> int:
        root = TrieNode()
        for word in dictionary:
            cur = root
            for ch in word:
                if ch not in cur.children:
                    cur.children[ch] = TrieNode()
                cur = cur.children[ch]
            cur.is_end = True
        
        N = len(s)
        @cache
        def dp(i):
            if i == N:
                return 0
            cur = root
            res = 1 + dp(i + 1)
            for j in range(i, N):
                if s[j] not in cur.children:
                    return res
                cur = cur.children[s[j]]
                if cur.is_end:
                    res = min(res, dp(j + 1))
            return res
        
        return dp(0)
