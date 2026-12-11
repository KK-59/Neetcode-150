class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        rec = {}
        for i in range(len(nums)):
            if nums[i] in rec: 
                rec[nums[i]] += 1
            else:
                rec[nums[i]] = 1
        res = []
        for key in rec: 
            if rec[key] == 2:
                res.append(key)
        for i in range(1,len(nums)+1):
            if i not in rec: 
                res.append(i)
        return res
