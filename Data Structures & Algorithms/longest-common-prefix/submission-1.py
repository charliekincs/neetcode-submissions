class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        for i in range(len(strs[0])):
            ch = ''
            for s in strs:
                if i == len(s) or (ch != '' and s[i] != ch):
                    return s[:i]
                end = i
                ch = s[i]
        
        return strs[0]