class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        a=[]
        s=0
        for i in nums:
            s=s+i
            a.append(s)
        return a