class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        r = 0
        w = 0
        b = len(nums)-1

        while w <= b:
            # print((r,w,b), nums)
            if w == r and nums[w] != 2:
                w += 1
                continue
            if nums[w] == 1:
                w += 1
                continue
            if nums[w] == 0 and nums[r] == 1:
                temp = nums[w]
                nums[w] = nums[r]
                nums[r] = temp
                w += 1
                r += 1
                continue
            elif nums[w] == 0 and nums[r] == 2:
                temp = nums[w]
                nums[w] = nums[r]
                nums[r] = temp
                r += 1
                continue
            elif nums[w] == 0 and nums[r] == 0:
                r += 1
                continue
            if nums[w] == 2 and nums[b] == 1:
                temp = nums[w]
                nums[w] = nums[b]
                nums[b] = temp
                w += 1
                b -= 1
                continue
            elif nums[w] == 2 and nums[b] == 0:
                temp = nums[w]
                nums[w] = nums[b]
                nums[b] = temp
                b -= 1
                continue
            elif nums[w] == 2 and nums[b] == 2:
                b -= 1
                continue
            
            





