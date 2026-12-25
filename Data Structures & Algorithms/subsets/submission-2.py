class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []

        def dfs(i, subset):
            if len(nums) == i:
                res.append(subset[:])
                return 

            subset.append(nums[i])
            dfs(i + 1, subset)
            subset.pop()

            dfs(i + 1, subset)

        dfs(0, [])
        return res