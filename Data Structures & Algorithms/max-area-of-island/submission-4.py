class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        self.d = defaultdict(int) # map to store areas of islands
        ROWS, COLS = len(grid), len(grid[0])
        i = 0

        def dfs(r, c):
            if r < 0 or c < 0 or r >= ROWS or c >= COLS or grid[r][c] == 0:
                return 
            
            self.d[i] += 1
            grid[r][c] = 0
            
            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)


        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    self.d[i] = 0
                    dfs(r, c)
                    i += 1
        
        return max(self.d.values()) if self.d.values() else 0