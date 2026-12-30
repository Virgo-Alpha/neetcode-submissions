class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        # Bit Manipulation
        res = 0
        for num in nums:
            # We use the XOR operation
            # all numbers that appear twice will cancel each other out
            # the number that appears once will remain
            res = num ^ res
        return res
        