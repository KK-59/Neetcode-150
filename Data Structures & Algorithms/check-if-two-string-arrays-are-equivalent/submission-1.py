class Solution:
    def arrayStringsAreEqual(self, word1: List[str], word2: List[str]) -> bool:
        one = ""
        for i in range(len(word1)):
            for j in range(len(word1[i])):
                one += word1[i][j]
        two = ""
        for i in range(len(word2)):
            for j in range(len(word2[i])):
                two += word2[i][j]
        return one == two
        
