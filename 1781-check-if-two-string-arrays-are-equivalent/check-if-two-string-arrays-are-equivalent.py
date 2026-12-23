class Solution:
    def arrayStringsAreEqual(self, w1: list[str], w2: list[str]) -> bool:
        c=""
        d=""
        for i in w1:
            c+=i
        for i in w2:
            d+=i
        if c==d:
            return True
        else:
            return False