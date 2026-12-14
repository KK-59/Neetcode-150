class Solution:
    def arraySign(self, nums: List[int]) -> int:
        x = 1
        for i in range(len(nums)): 
            if nums[i] == 0:
                return 0
            x *= (nums[i]/abs(nums[i]))
        return int(x)
            