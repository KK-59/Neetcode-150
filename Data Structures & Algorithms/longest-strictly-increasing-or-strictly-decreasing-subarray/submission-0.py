class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        rec = [[1 for _ in range(2)] for _ in range(len(nums))] # (decreasing, increasing)
        for i in range(1,len(nums)):
            if nums[i] < nums[i-1]: 
                rec[i][0] = rec[i-1][0] + 1
            elif nums[i] > nums[i-1]: 
                rec[i][1] = rec[i-1][1] + 1
        
        x = 1
        for i in range(len(rec)):
            if rec[i][0] > x: 
                x = rec[i][0] 
            if rec[i][1] > x: 
                x = rec[i][1] 
        return x

        