class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        res = []
        work = defaultdict(str)
        if not digits:
            return []

        d = defaultdict(str)
        d['2'] = 'abc'
        d['3'] = 'def'
        d['4'] = 'ghi'
        d['5'] = 'jkl'
        d['6'] = 'mno'
        d['7'] = 'pqrs'
        d['8'] = 'tuv'
        d['9'] = 'wxyz'
 
        def dfs(i, combo):
            if len(combo) == len(digits):
                res.append("".join(combo[:]))
                return 
            
            if i >= len(digits):
                return
            
            a = d[digits[i]]
            for j in range(len(a)):
                combo.append(a[j])
                dfs(i + 1, combo)
                combo.pop()
        
        dfs(0, [])
        return res

