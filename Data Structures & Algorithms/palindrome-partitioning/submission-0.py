class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        
        def dfs(i, pal):
            if i == len(s):
                res.append(pal[:])
                return 

            for j in range(i, len(s)):
                if isvalid(s, i, j):
                    pal.append(s[i:j+1])
                    dfs(j + 1, pal)
                    pal.pop()

        
        def isvalid(s, l, r):
            while l < r:
                if s[l] != s[r]:
                    return False
                else:
                    l, r = l + 1, r - 1
            return True
        
        dfs(0, [])
        return res