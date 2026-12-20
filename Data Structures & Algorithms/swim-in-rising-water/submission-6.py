class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        heap = [(grid[0][0], 0, 0)] # (path max, r, c)
        cost = {(0, 0) : grid[0][0]}

        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        while heap:
            path_max, r, c = heapq.heappop(heap)
            if r == ROWS - 1 and c == COLS - 1:
                return path_max
            for dr, dc in directions:
                new_r, new_c = r + dr, c + dc
                if new_r in (-1, ROWS) or new_c in (-1, COLS):
                    continue
                new_max = max(path_max, grid[new_r][new_c])
                if (new_r, new_c) not in cost or new_max < cost[(new_r, new_c)]:
                    heapq.heappush(heap, (new_max, new_r, new_c))
                    cost[(new_r, new_c)] = new_max
                
