class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        INF = 2147483647

        q = deque()
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 0:
                    q.append((i, j))
        
        dirs = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        dist = 1
        while q:
            for _ in range(len(q)):
                r, c = q.popleft()

                for dr, dc in dirs:
                    new_r = r + dr
                    new_c = c + dc
                    if new_r in (-1, len(grid)) or new_c in (-1, len(grid[0])) or grid[new_r][new_c] == -1 or grid[new_r][new_c] != INF:
                        continue
                    grid[new_r][new_c] = dist
                    q.append((new_r, new_c))
            
            dist += 1
