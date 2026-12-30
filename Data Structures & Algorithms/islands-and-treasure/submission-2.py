class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS, COLS = len(grid), len(grid[0])
        d = [[0, 1], [0, -1], [1, 0], [-1, 0]]

        def bfs(r, c):
            q = deque()
            q.append((r, c))

            while q:
                row, col = q.popleft() 
                for dr, dc in d:
                    nr, nc = row + dr, col + dc
                    if 0 <= nr < ROWS and 0 <= nc < COLS:
                         if grid[nr][nc] > grid[row][col] + 1:
                            grid[nr][nc] = grid[row][col] + 1
                            q.append((nr, nc))

        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    bfs(r, c) 