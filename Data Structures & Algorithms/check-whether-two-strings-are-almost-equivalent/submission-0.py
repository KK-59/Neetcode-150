class Solution:
    def checkAlmostEquivalent(self, word1: str, word2: str) -> bool:
        rec1 = {}
        rec2 = {}
        for i in range(len(word1)):
            if word1[i] in rec1:
                rec1[word1[i]] += 1
            else:
                rec1[word1[i]] = 1
            if word1[i] not in rec2: 
                rec2[word1[i]] = 0
        for i in range(len(word2)):
            if word2[i] in rec2:
                rec2[word2[i]] += 1
            else:
                rec2[word2[i]] = 1
            if word2[i] not in rec1: 
                rec1[word2[i]] = 0
        
        for key in rec1:
            if abs(rec1[key] - rec2[key]) > 3:
                return False
        return True
        

                
