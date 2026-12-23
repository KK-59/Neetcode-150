class Solution:
    def maximumPopulation(self, logs: List[List[int]]) -> int:
        miny = logs[0][0]
        maxy = logs[0][0]
        for i in range(len(logs)):
            if logs[i][0] < miny:
                miny = logs[i][0]
            if logs[i][1] < miny:
                miny = logs[i][1]
            if logs[i][0] > maxy:
                maxy = logs[i][0]
            if logs[i][1] > maxy:
                maxy = logs[i][1]
        res = []
        for i in range((maxy - miny + 1)):
            res.append(0)
        for i in range(len(logs)):
            n = logs[i][0]
            while n < logs[i][1]:
                res[n - miny] += 1
                n += 1
        resmax = 0
        for i in range(len(res)):
            if res[i] > res[resmax]:
                resmax = i
        return resmax + miny
        return 0
