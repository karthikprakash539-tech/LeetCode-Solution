class Solution:
    def reverseWords(self, s: str) -> str:
        w=s.split()
        c=[]
        for i in w:
            c.append(i[::-1])
        return " ".join(c)