class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        self.p = 0
        ROWS, COLS = len(grid), len(grid[0])


        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    self.p += 4
                    if r + 1 < ROWS and grid[r + 1][c] == 1:
                        self.p -= 1
                    if r - 1 >= 0 and grid[r - 1][c] == 1:
                        self.p -= 1
                    if c + 1 < COLS and grid[r][c + 1] == 1:
                        self.p -= 1
                    if c - 1 >= 0 and grid[r][c - 1] == 1:
                        self.p -= 1
                
        return self.p