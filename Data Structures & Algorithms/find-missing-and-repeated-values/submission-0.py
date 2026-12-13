class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        res = [-1,-1]
        temp = []
        for i in range(len(grid)):
            for j in range(len(grid[i])): 
                temp.append(grid[i][j])
        rec = {}
        for i in range(1,(len(grid)*len(grid))+1):
            rec[i] = 0
        for i in range(len(temp)): 
            if temp[i] in rec: 
                rec[temp[i]] += 1

        for key in rec:
            if rec[key] >= 2:
                res[0] = key
            if rec[key] == 0:
                res[1] = key

        
        return res
        


