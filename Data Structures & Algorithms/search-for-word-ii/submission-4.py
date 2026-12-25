class TrieNode:
    def __init__(self):
        self.children = {}
        self.end = ''

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        ROWS, COLS = len(board), len(board[0])
        root = TrieNode()
        for word in words:
            cur = root
            for ch in word:
                if ch not in cur.children:
                    cur.children[ch] = TrieNode()
                cur = cur.children[ch]
            cur.end = word
        
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        res = []
        def dfs(r, c, cur, path):
            if (r, c) in path:
                return
            path.add((r, c))
            if cur.end != '':
                res.append(cur.end)
                cur.end = ''
            for dr, dc in directions:
                new_r, new_c = r + dr, c + dc
                if new_r in (-1, ROWS) or new_c in (-1, COLS):
                    continue
                cur_val = board[new_r][new_c]
                if cur_val in cur.children:
                    dfs(new_r, new_c, cur.children[cur_val], path)
                    if cur.children[cur_val].end == '' and len(cur.children[cur_val].children) == 0:
                        del cur.children[cur_val]
            path.remove((r, c))
        
        for i in range(ROWS):
            for j in range(COLS):
                cur = root
                if board[i][j] in cur.children:
                    dfs(i, j, cur.children[board[i][j]], set((i, j)))
        return res
