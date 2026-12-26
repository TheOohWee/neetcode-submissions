class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        nums = [i for i in range(1, n + 1)]
        res = []

        def dfs(i, combo):
            if len(combo) == k:
                res.append(combo[:])
                return
            
            if i == len(nums):
                return
        
            combo.append(nums[i])
            dfs(i + 1, combo)
            combo.pop() 
        
            dfs(i + 1, combo)

        dfs(0, [])
        return res