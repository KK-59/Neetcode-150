class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        res = 0
        rec = {}
        s = "balloon"
        for i in range(len(text)):
            if text[i] in s and text[i] in rec:
                rec[text[i]] += 1
            elif text[i] in s:
                rec[text[i]] = 1
        if len(rec) == len(s)-2 and rec["l"] >= 2 and rec["o"] >= 2:
            rec["l"] = int(rec["l"]/2)
            rec["o"] = int(rec["o"]/2)
            return min(rec.values())
        return 0
        

