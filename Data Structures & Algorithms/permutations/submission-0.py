class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []

        def dfs(i, subset):
            if len(subset) == len(nums):
                res.append(subset[:])
                return 
            
            if i >= len(nums):
                return

            for j in range(len(nums)):
                if nums[j] not in subset:
                    subset.append(nums[j])
                    dfs(i + 1, subset)
                    subset.pop()

                dfs(i + 1, subset)

        dfs(0, []) 
        return res     
