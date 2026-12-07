class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        s_chars = [0] * 26
        t_chars = [0] * 26
        for ch in s:
            s_chars[ord(ch) - ord('a')] += 1
        for ch in t:
            t_chars[ord(ch) - ord('a')] += 1
        
        return s_chars == t_chars
