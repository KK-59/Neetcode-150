class Solution:
    def maximumProduct(self, nums: List[int]) -> int:
        nums = sorted(nums)
        small = nums[0] * nums[1]
        big = nums[-1] * nums[-2]
        small *= nums[-1]
        big *= nums[-3]
        return max(small, big)