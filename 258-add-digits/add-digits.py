class Solution:
    def addDigits(self, num: int) -> int:
        while num>=10:
            c=0
            while num>0:
                d=num%10
                c+=d
                num//=10
            num=c
        return num