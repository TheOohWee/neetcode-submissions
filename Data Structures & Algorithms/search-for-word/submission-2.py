class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        self.result = False
        taken = set()
        
        def dfs(i, j, k): 
            # 1. base case
            if self.result:
                return
            if i < 0 or i > len(board) - 1 or j < 0 or j > len(board[0]) - 1:  
                return
            if word[k] != board[i][j]:
                return
            if (i, j) in taken:
                return
            if k == len(word) - 1:
                self.result = True
                return
            
            
            # 2. choices

            taken.add((i, j))

            dfs(i + 1, j, k + 1)
            dfs(i, j + 1, k + 1)
            dfs(i - 1, j, k + 1)
            dfs(i, j - 1, k + 1)

            taken.remove((i, j))

        for i in range(len(board)):
            for j in range(len(board[0])):
                dfs(i, j, 0)
        
        return self.result
        
