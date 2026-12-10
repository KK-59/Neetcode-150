class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        def backtrack(path): 
            if len(path) == len(nums) and path not in res: 
                res.append(path[:])
            for i in range(len(nums)): 
                if nums[i] not in path:
                    path.append(nums[i])
                    backtrack(path)
                    path.pop()
        backtrack([])
        return res

