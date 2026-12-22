class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        fre={}
        for i in s:
            fre[i]=fre.get(i,0)+1
        values=sorted(fre.values())
        while len(values)>k:
            values.pop(0)
        return sum(fre.values())-sum(values)