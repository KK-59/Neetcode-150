class Solution:
    def applyOperations(self, nums: List[int]) -> List[int]:
        res = []
        count = 0
        for i in range(1,len(nums)):
            if nums[i-1] == nums[i]:
                nums[i-1] *= 2
                nums[i] = 0
        
        for i in range(len(nums)):
            if nums[i] == 0:
                count += 1
            else:
                res.append(nums[i])
        for i in range(count):
            res.append(0)
        return res