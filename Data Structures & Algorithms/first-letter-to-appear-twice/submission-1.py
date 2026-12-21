class Solution:
    def repeatedCharacter(self, s: str) -> str:
        rec = set()
        for i in range(len(s)):
            if s[i] in rec:
                return s[i]
            else:
                rec.add(s[i])



