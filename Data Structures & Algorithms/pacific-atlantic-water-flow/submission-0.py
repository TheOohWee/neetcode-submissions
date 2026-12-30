class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(heights), len(heights[0])
        d = [[0, 1], [0, -1], [1, 0], [-1, 0]]

        pacific = set()
        atlantic = set()
        result = []

        def dfs(r, c, ocean):
            if r >= ROWS or c >= COLS or r < 0 or c < 0: 
                return 

            ocean.add((r, c))
            for dr, dc in d:
                nr, nc = r + dr, c + dc
                if (0 <= nr < ROWS and 0 <= nc < COLS and (nr, nc) not in ocean and heights[nr][nc] >= heights[r][c]):
                    dfs(nr, nc, ocean)

        for r in range(ROWS):
            for c in range(COLS):
                if r == 0 or c == 0: 
                    pacific.add((r, c))
                if r == ROWS - 1 or c == COLS - 1:
                    atlantic.add((r, c))
        
        for r, c in list(pacific): 
            dfs(r, c, pacific)
        
        for r, c in list(atlantic):
            dfs(r, c, atlantic)

        

        return [[r, c] for r, c in atlantic & pacific]