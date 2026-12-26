class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []

        def dfs(par, op, cl): # branch, n of open, n of closed
            if cl > op:
                return
            if len(par) == 2*n:
                if op == cl: 
                    a = "".join(par)
                    res.append(a) 
                return
            
            par.append('(')
            dfs(par, op + 1, cl)
            par.pop() 

            par.append(')')
            dfs(par, op, cl + 1)
            par.pop() 


        dfs([], 0, 0)
        return res