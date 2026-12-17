
class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        def dfs(r, c, visit):
            if (r, c) in visit:
                return
            visit.add((r, c))      
            for dr, dc in directions:
                new_r = r + dr
                new_c = c + dc
                if new_r in (-1, len(heights)) or new_c in (-1, len(heights[0])):
                    continue
                if heights[new_r][new_c] < heights[r][c]:
                    continue
                dfs(new_r, new_c, visit)
        
        pac, atl = set(), set()
        for i in range(len(heights[0])):
            dfs(0, i, pac)
            dfs(len(heights) - 1, i, atl)

        for i in range(len(heights)):
            dfs(i, 0, pac)
            dfs(i, len(heights[0]) - 1, atl)
        
        return [list(cell) for cell in pac & atl]
        