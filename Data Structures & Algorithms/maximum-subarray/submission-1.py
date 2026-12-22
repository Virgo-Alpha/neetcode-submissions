class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # Kadane's algorithm
        if len(nums) == 1: return nums[0]

        largest = nums[0]
        curr_sum = 0
        
        for num in nums:
            # We need to decide whether to keep adding or to start a new sub-array
            # We do this by comparing (curr_sum + num) to num
            curr_sum = max(curr_sum + num, num)

            largest = max(largest, curr_sum)

        return largest
            
