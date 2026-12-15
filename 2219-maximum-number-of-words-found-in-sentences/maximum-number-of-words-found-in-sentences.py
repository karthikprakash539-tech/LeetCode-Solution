class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        c=0
        for i in sentences:
            a=i.split()
            c=max(c,len(a))
        return c