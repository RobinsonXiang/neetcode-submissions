class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        dicts, dictt = {}, {}

        for i in range(len(s)):
            dicts[s[i]] = 1 + dicts.get(s[i], 0)
            dictt[t[i]] = 1 + dictt.get(t[i], 0)
        
        for j in s:
            if dicts[j] != dictt.get(j):
                return False

        return True