class Solution:
    def frequencySort(self, s: str) -> str:
        rec = {}
        for i in range(len(s)):
            if s[i] in rec:
                rec[s[i]] += 1
            else:
                rec[s[i]] = 1

        record = []
        for char in rec:
            record.append((char, rec[char]))

        record = sorted(record, key=lambda pair: pair[1], reverse = True)
        res = ""
        for i in range(len(record)):
            res += (record[i][0] * record[i][1])
        return res

