class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        h=0
        for i in t:
            if h<len(s) and s[h]==i:
                h+=1
        return h==len(s)