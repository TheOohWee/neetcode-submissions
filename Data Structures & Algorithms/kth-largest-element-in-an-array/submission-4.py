class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heapq.heapify(nums) 

        l = len(nums)

        # 4 5 [l = 5 k = 2] so 4, so pop l - k times
        
        while len(nums) > k:
            heapq.heappop(nums) 

        return nums[0]
