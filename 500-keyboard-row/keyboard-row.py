class Solution:
    def findWords(self, words: list[str]) -> list[str]:
        r1=set("qwertyuiop")
        r2=set("asdfghjkl")
        r3=set("zxcvbnm")
        res=[]
        for i in words:
            w=set(i.lower())
            if w<=r1 or w<=r2 or w<=r3:
                res.append(i)
        return res