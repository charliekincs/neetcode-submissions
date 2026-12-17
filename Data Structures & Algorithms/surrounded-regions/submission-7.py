class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROWS, COLS = len(board), len(board[0])

        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        def dfs(r, c):
            board[r][c] = 'C'
            for dr, dc in directions:
                new_r, new_c = r + dr, c + dc
                if new_r in (-1, ROWS) or new_c in (-1, COLS):
                    continue
                if board[new_r][new_c] != 'O':
                    continue
                dfs(new_r, new_c)

        for i in range(ROWS):
            if board[i][0] == 'O':
                dfs(i, 0)
            if board[i][COLS - 1] == 'O':
                dfs(i, COLS - 1)

        for i in range(COLS):
            if board[0][i] == 'O':
                dfs(0, i)
            if board[ROWS - 1][i] == 'O':
                dfs(ROWS - 1, i)
        
        for i in range(ROWS):
            for j in range(COLS):
                if board[i][j] == 'C':
                    board[i][j] = 'O'
                elif board[i][j] == 'O':
                    board[i][j] = 'X'
            