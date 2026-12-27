class Solution:
    def balancedStringSplit(self, s: str) -> int:
        c=0
        b=0
        for i in s:
            if i=="R":
                b+=1
            else:
                b-=1
            if b==0:
                c+=1
        return c