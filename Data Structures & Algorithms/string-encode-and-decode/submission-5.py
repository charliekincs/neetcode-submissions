class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        for st in strs:
            res.append(str(len(st)) + '#' + st)
        return ''.join(res)

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            j = s.find('#', i)
            length = int(s[i:j])
            start_idx = j + 1
            substr = s[start_idx : start_idx + length]
            res.append(substr)
            i = j + length + 1
        return res

