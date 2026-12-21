class Solution:
    def repeatedCharacter(self, s: str) -> str:
        rec = {}
        for i in range(len(s)):
            if s[i] in rec:
                return s[i]
            else:
                rec[s[i]] = 1



