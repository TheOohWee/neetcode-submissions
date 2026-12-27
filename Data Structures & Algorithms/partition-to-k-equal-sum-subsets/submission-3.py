class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        s = sum(nums)
        subsets = [0] * k
        nums.sort(reverse = True)

        if s % k != 0:
            return False
        
        a = s / k
        
        def dfs(i):
            if len(nums) == i:
                return True
            
            tried = set()
            
            for j in range(k):
                if subsets[j] not in tried: 
                    if subsets[j] + nums[i] <= a:
                        tried.add(subsets[j])
                        subsets[j] += nums[i]
                        r = dfs(i + 1)
                        if r:
                            return True
                        subsets[j] -= nums[i]
                
            return False
        
        return dfs(0)