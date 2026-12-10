class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        res = []
        w1 = w2 = 0
        for i in range(len(word1) + len(word2)):
            if i % 2 == 0:
                if w1 < len(word1):
                    res.append(word1[w1])
                    w1 += 1
                else:
                    res.append(word2[w2])
                    w2 += 1
                    
            elif i % 2 == 1:
                if w2 < len(word2):
                    res.append(word2[w2])
                    w2 += 1
                else:
                    res.append(word1[w1])
                    w1 += 1


        return ''.join(res)
