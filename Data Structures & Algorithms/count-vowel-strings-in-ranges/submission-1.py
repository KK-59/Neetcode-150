class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        res = []
        rec = {} # 0:i inclusive -> number
        vowels = {'a','e','i','o','u'}
        rec[0] = 0 + (words[0][0] in vowels and words[0][-1] in vowels)
        for i in range(1,len(words)):
            rec[i] = rec[i-1]
            if words[i][0] in vowels and words[i][-1] in vowels:
                rec[i] += 1

        for i in range(len(queries)):
            if queries[i][0] - 1 >= 0:
                res.append(abs(rec[queries[i][1]] - rec[queries[i][0] - 1])) 
            else:
                res.append(rec[queries[i][1]])
        return res
            


       