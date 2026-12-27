class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        res = []
        board = [['.' for _ in range(n)] for _ in range(n)]

        def dfs(c):
            if c == n:
                res.append([''.join(row) for row in board])
                return 
            
            for r in range(n):
                if is_safe(r, c):
                    board[r][c] = 'Q'
                    dfs(c + 1)
                    board[r][c] = '.'
    
        def is_safe(r, c):
            # check row
            if 'Q' in board[r]:
                return False

            # check column
            for i in range(n):
                if 'Q' in board[i][c]:
                    return False

            # check diagonals
            i, j = r, c
            while i < n and j < n:
                if board[i][j] == 'Q':
                    return False
                else:
                    i, j = i + 1, j - 1

            i, j = r, c
            while i >= 0 and j >= 0:
                if board[i][j] == 'Q':
                    return False
                else:
                    i, j = i - 1, j - 1
            
            return True

        dfs(0)
        return res