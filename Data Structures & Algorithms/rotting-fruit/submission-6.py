class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        q = deque()

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 2:
                    q.append((i, j))
            
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        minutes = 0
        while q:
            for _ in range(len(q)):
                r, c = q.popleft()

                for dr, dc in directions:
                    new_r = r + dr
                    new_c = c + dc
                    if new_r in (-1, len(grid)) or new_c in (-1, len(grid[0])) or grid[new_r][new_c] != 1:
                        continue
                    grid[new_r][new_c] = 2
                    q.append((new_r, new_c))
            if q:
                minutes += 1

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    return -1
        return minutes
