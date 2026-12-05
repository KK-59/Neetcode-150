class Solution:
    def maxDifference(self, s: str) -> int:
        rec = {}
        for i in range(len(s)):
            if s[i] in rec: 
                rec[s[i]] += 1
            else:
                rec[s[i]] = 1
        for key in rec:
            if rec[key] % 2 == 0:
                maxe = rec[key]
                even = key
            if rec[key] % 2 == 1:
                maxo = rec[key]
                odd = key
        for key in rec: 
            if rec[key] % 2 == 0 and maxe > rec[key]: 
                maxe = rec[key]
                even = key
            if rec[key] % 2 == 1 and maxo < rec[key]: 
                maxo = rec[key]
                odd = key
        print(even, odd)
        print(maxe, maxo)
        return maxo - maxe