class Solution:
    def titleToNumber(self, c: str) -> int:
        res=0
        for i in c:
            res=res*26+(ord(i)-ord('A')+1)
        return res