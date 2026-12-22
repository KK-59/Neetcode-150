class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> List[str]:
        res = []
        x = s1.split()
        y = s2.split()
        recx = {}
        recy = {}
        for i in range(len(x)):
            if x[i] in recx:
                recx[x[i]] += 1
            else:
                recx[x[i]] = 1
        for i in range(len(y)):
            if y[i] in recy:
                recy[y[i]] += 1
            else:
                recy[y[i]] = 1
        for key in recx:
            if recx[key] <= 1 and key not in recy:
                res.append(key)
        for key in recy:
            if recy[key] <= 1 and key not in recx:
                res.append(key)
        return res