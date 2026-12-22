class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        if len(nums) == 1: return nums[0]

        largest = float('-inf')
        curr_sum = 0
        
        for num in nums:
            # We need to decide whether to keep adding or to start a new sub-array
            # We do this by comparing curr_sum to largest
            curr_sum = curr_sum + num if (curr_sum + num) > num else num

            largest = max(largest, curr_sum)

        return largest
            
