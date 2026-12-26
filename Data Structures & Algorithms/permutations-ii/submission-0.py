class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        res = [] 
        counts = defaultdict(int)

        for n in nums:
            counts[n] += 1

        def dfs(perm):
            if len(perm) == len(nums):
                res.append(perm[:])
                return 
            
            for n in counts:
                if counts[n] > 0:
                    perm.append(n)
                    counts[n] -= 1
                    dfs(perm)

                    counts[n] += 1
                    perm.pop()
        
        dfs([])
        return res
        