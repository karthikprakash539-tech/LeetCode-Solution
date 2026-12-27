class Solution:
    def prefixesDivBy5(self, nums: list[int]) -> list[bool]:
        res=[]
        n=0
        for i in nums:
            n=(n*2+i)%5
            res.append(n==0)
        return res