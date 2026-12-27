class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []

        def dfs(i, contender):
            if len(s) == i:
                res.append(contender[:])
                return 
            
            for j in range(i, len(s)):
                if is_pal(s, i, j):
                    contender.append(s[i : j + 1])
                    dfs(j + 1, contender)
                    contender.pop() 
            
        def is_pal(s, l, r):
            while l < r:
                if s[l] != s[r]:
                    return False
                else:
                    l, r = l + 1, r - 1
            return True

        dfs(0, [])
        return res