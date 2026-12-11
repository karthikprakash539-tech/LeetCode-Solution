class Solution:
    def reverse(self, x: int) -> int:
        s=-1 if x<0 else 1
        x=abs(x)
        a=0
        while x>0:
            d=x%10
            if a >214748364 or (a==214748364 and d>7):
                return 0
            a=a*10+d
            x=x//10
        
        return a*s