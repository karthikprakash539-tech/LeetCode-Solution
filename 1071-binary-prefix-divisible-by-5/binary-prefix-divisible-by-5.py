class Solution:
    def prefixesDivBy5(self, nums: list[int]) -> list[bool]:
        res=[]
        n=0
        for i in nums:
            n=n*2+i
            if n%5==0:
                res.append(True)
            else:
                res.append(False)
        return res