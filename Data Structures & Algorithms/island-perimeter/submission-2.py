class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        visited = set()

        def dfs(r, c): 
            if r >= ROWS or c >= COLS or c < 0 or r < 0 or grid[r][c] == 0:
                return 1
            if (r, c) in visited:  
                return 0
            
            visited.add((r, c))
            perim = dfs(r + 1, c)
            perim += dfs(r, c + 1)
            perim += dfs(r - 1, c)
            perim += dfs(r, c - 1)
            return perim

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    return dfs(r, c)
    